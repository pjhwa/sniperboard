"""
Yahoo Finance WebSocket을 통해 Blue Ocean ATS overnight 가격을 실시간 수신.

세션: 8 PM ~ 4 AM ET (일~목). PricingData의 7번(market_hours)이 4일 때만 overnight.
6번은 quote_type(8=주식, 20=ETF)이라 세션 구분에 쓰면 안 된다.
WebSocket: wss://streamer.finance.yahoo.com/  (base64 Protobuf)
"""

import asyncio
import base64
import json
import logging
import struct
from datetime import datetime, timedelta, timezone
from typing import Dict, List, Optional
from zoneinfo import ZoneInfo

logger = logging.getLogger(__name__)

WS_URL = "wss://streamer.finance.yahoo.com/"
RECONNECT_DELAY = 5  # seconds
SILENCE_LIMIT = 900  # 이 시간(초) 동안 아무 신호가 없으면 다시 연결
MARKET_HOURS_OVERNIGHT = 4
_ET = ZoneInfo("America/New_York")

# in-memory cache: symbol -> {price, change_pct, updated_at}
_cache: Dict[str, dict] = {}


def _session_start(now: datetime) -> Optional[datetime]:
    """지금이 overnight 세션(일~목 20:00 ~ 다음 날 04:00 ET) 안이면 시작 시각, 아니면 None."""
    et = now.astimezone(_ET)
    if et.hour >= 20:
        day = et.date()
    elif et.hour < 4:
        day = et.date() - timedelta(days=1)
    else:
        return None
    if day.weekday() in (4, 5):  # 금, 토 저녁에는 열리지 않음
        return None
    return datetime(day.year, day.month, day.day, 20, tzinfo=_ET)


def get_overnight_price(symbol: str, now: Optional[datetime] = None) -> Optional[dict]:
    """이번 overnight 세션에 받은 가격. 세션이 아니거나 이번 세션에 받은 것이 없으면 None."""
    item = _cache.get(symbol.upper())
    start = _session_start(now or datetime.now(timezone.utc))
    if not item or not start or datetime.fromisoformat(item["updated_at"]) < start:
        return None
    return item


def _handle_message(message, now: Optional[datetime] = None) -> None:
    """메시지 하나를 읽어 overnight 가격이면 캐시에 둔다."""
    fields = _parse_protobuf(base64.b64decode(message))
    symbol, price = fields.get(1, ""), fields.get(2, 0.0)
    if symbol and price and fields.get(7, 0) == MARKET_HOURS_OVERNIGHT:
        _cache[symbol.upper()] = {
            "price": round(float(price), 4),
            "change_pct": round(float(fields.get(8, 0.0)), 3),
            "updated_at": (now or datetime.now(timezone.utc)).isoformat(),
        }


def _parse_protobuf(data: bytes) -> dict:
    """Yahoo Finance 스트리머 Protobuf 메시지를 필드 딕셔너리로 파싱."""
    fields: dict = {}
    i = 0
    while i < len(data):
        try:
            b = data[i]
            field_num = b >> 3
            wire_type = b & 0x7
            i += 1
            if wire_type == 0:  # varint
                val = 0
                shift = 0
                while i < len(data):
                    b2 = data[i]; i += 1
                    val |= (b2 & 0x7F) << shift
                    shift += 7
                    if not (b2 & 0x80):
                        break
                fields[field_num] = val
            elif wire_type == 2:  # length-delimited (string)
                # length 필드도 varint 인코딩 (protobuf 스펙)
                length = 0
                shift = 0
                while i < len(data):
                    b2 = data[i]; i += 1
                    length |= (b2 & 0x7F) << shift
                    shift += 7
                    if not (b2 & 0x80):
                        break
                if i + length > len(data):
                    break
                val = data[i:i + length]; i += length
                try:
                    fields[field_num] = val.decode("utf-8")
                except Exception:
                    fields[field_num] = val.hex()
            elif wire_type == 5:  # 32-bit float
                if i + 4 > len(data):
                    break
                fields[field_num] = struct.unpack_from("<f", data, i)[0]
                i += 4
            else:
                break
        except Exception:
            break
    return fields


async def _run_websocket(symbols: List[str]) -> None:
    """WebSocket 연결 유지 루프. 끊기면 RECONNECT_DELAY 후 재연결."""
    try:
        import websockets
    except ImportError:
        logger.error("websockets 패키지 없음 — overnight 서비스 비활성화")
        return

    while True:
        try:
            async with websockets.connect(WS_URL) as ws:
                await ws.send(json.dumps({"subscribe": symbols}))
                logger.info(f"overnight WebSocket 연결됨, 구독: {symbols}")
                while True:
                    message = await asyncio.wait_for(ws.recv(), SILENCE_LIMIT)
                    try:
                        _handle_message(message)
                    except Exception as e:
                        logger.debug(f"overnight msg parse error: {e}")
        except asyncio.TimeoutError:
            logger.info(f"overnight 신호가 {SILENCE_LIMIT}초 동안 없어 다시 연결")
        except Exception as e:
            logger.warning(f"overnight WebSocket 끊김: {e} — {RECONNECT_DELAY}초 후 재연결")
        await asyncio.sleep(RECONNECT_DELAY)


def start_overnight_service(symbols: List[str]) -> None:
    """FastAPI lifespan에서 호출 — 전용 데몬 스레드에서 WebSocket 실행.

    uvicorn 이벤트루프는 동기 yfinance 호출로 수 초씩 블로킹되므로,
    asyncio.create_task()로 등록하면 WebSocket 핸드셰이크가 타임아웃된다.
    별도 스레드에서 asyncio.run()으로 독립 이벤트루프를 생성해 실행한다.
    """
    import threading

    def _thread_main():
        asyncio.run(_run_websocket(symbols))

    t = threading.Thread(target=_thread_main, daemon=True, name="overnight-ws")
    t.start()
    logger.info("overnight 서비스 시작됨 (전용 스레드)")
