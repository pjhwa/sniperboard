"""Overnight 가격: 7번(market_hours)이 4인 것만, 이번 세션에 받은 것만 쓴다."""
import base64
import struct
import sys
from datetime import datetime, timezone
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent))

from services import overnight_service as o

NIGHT = datetime(2026, 12, 29, 4, 15, tzinfo=timezone.utc)  # 월 23:15 ET


def msg(symbol="TSLA", price=386.28, quote_type=8, hours=4, pct=0.117):
    f = lambda n, v: bytes([n << 3 | 5]) + struct.pack("<f", v)
    s = symbol.encode()
    return base64.b64encode(b"\x0a" + bytes([len(s)]) + s + f(2, price) + bytes([0x30, quote_type, 0x38, hours]) + f(8, pct) + f(12, 0.45))


@pytest.fixture(autouse=True)
def empty():
    o._cache.clear()
    yield
    o._cache.clear()


def test_keeps_overnight_stock_and_etf():
    o._handle_message(msg(), NIGHT)
    o._handle_message(msg("SPY", 600.0, 20), NIGHT)
    assert o.get_overnight_price("tsla", NIGHT)["price"] == pytest.approx(386.28)
    assert o.get_overnight_price("TSLA", NIGHT)["change_pct"] == pytest.approx(0.117)
    assert o.get_overnight_price("SPY", NIGHT)["price"] == 600.0


@pytest.mark.parametrize("hours", [0, 1, 2, 3])
def test_ignores_other_sessions(hours):
    o._handle_message(msg(hours=hours), NIGHT)
    assert o._cache == {}


def test_old_session_price_is_not_served():
    o._handle_message(msg(), NIGHT)
    at = lambda d, h: datetime(2026, 12, d, h, 0, tzinfo=timezone.utc)
    assert o.get_overnight_price("TSLA", at(29, 8))          # 03:00 ET, 같은 세션
    assert o.get_overnight_price("TSLA", at(29, 9)) is None  # 04:00 ET, 끝남
    assert o.get_overnight_price("TSLA", at(30, 2)) is None  # 다음 세션, 새 가격 없음


@pytest.mark.parametrize("day,hour,is_open", [(27, 0, False), (28, 0, False), (28, 1, True), (26, 2, False), (25, 2, True)])
def test_weekend(day, hour, is_open):
    assert (o._session_start(datetime(2026, 12, day, hour, 30, tzinfo=timezone.utc)) is not None) is is_open


@pytest.mark.parametrize("state", ["POSTPOST", "PREPRE", "CLOSED"])
def test_endpoint_serves_overnight_for_every_closed_label(state):
    """야후는 주간거래 시간에 POSTPOST, PREPRE, CLOSED 가운데 하나를 보낸다."""
    from unittest.mock import MagicMock, patch
    from api.endpoints import _fetch_prepost_data

    ticker = MagicMock(info={"marketState": state, "regularMarketPrice": 385.83, "postMarketPrice": 385.19})
    with patch("api.endpoints.yf.Ticker", return_value=ticker):
        with patch("api.endpoints.get_overnight_price", return_value={"price": 386.28, "change_pct": 0.1}):
            r = _fetch_prepost_data("TSLA")
        with patch("api.endpoints.get_overnight_price", return_value=None):
            empty = _fetch_prepost_data("TSLA")
    assert (r["market_state"], r["overnight_price"], r["regular_close"]) == ("OVERNIGHT", 386.28, 385.83)
    assert (empty["market_state"], empty["overnight_price"]) == ("CLOSED", None)
