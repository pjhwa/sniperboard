> English docs: [README.md](./README.md)

# SniperBoard

**미국 주식 정밀 신호 대시보드**
*Livermore · O'Neil · Minervini 전략 기반 스윙 트레이딩 대시보드*

[![Next.js](https://img.shields.io/badge/Next.js-16.2-black?logo=next.js&logoColor=white)](https://nextjs.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-latest-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)](https://python.org/)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white)](https://docs.docker.com/compose/)

---

## 개요

SniperBoard는 미국 주식 스윙 트레이딩을 위한 웹 기반 매매 신호 대시보드입니다.

- **백엔드**: FastAPI + yfinance + pandas — 기술 지표·매매 신호 실시간 계산
- **프론트엔드**: Next.js 16 + lightweight-charts — 인터랙티브 차트 및 12개 전문 보드
- **AI 파이프라인**: Grok/Hermes 모델이 기술 지표 + 소셜 심리를 결합해 시장 내러티브 생성 (외부 cron)
- **신호 철학**: VCP·Sniper·Pullback (O'Neil/Livermore) + Stage 2 (Minervini) + Conviction 종합 점수 + Risk Regime + Distribution Day
- **언어 지원**: Topbar의 EN/KO 토글 버튼 — UI 레이블·용어 30개·신호 설명·매크로 심볼명·AI 생성 텍스트 즉시 전환. AI 데이터는 이중 언어 `_en`/`_ko` 필드(schema v2.0) 사용. v1.x 데이터는 자동 폴백 처리.

Plaid DS 기반 다크/라이트 테마 전환 지원. ⌘K 커맨드 팔레트는 블룸버그식 GO 명령(`TSLA`, `TSLA S2`, `TSLA RR`, `WATCH`, `REGIME`, `INSIDER TSLA`)을 받습니다. 빈 `?`는 단축키 도움말, `?용어`는 기존 용어 검색입니다. 데스크톱 Trade / Research / Macro 워크스페이스가 저장됩니다. 일봉·분봉 차트에 RSI/MACD/BB/ATR/VWAP 토글과 추세선·피보·수평선 드로잉이 있습니다. DeepDive는 내부자·공매도·RS 멀티기간·이상옵션 오버레이, Macro는 미국 CPI/FOMC/NFP 캘린더·섹터 사분면·교차자산 상관을 보여 줍니다. 가격 돌파·거래량 급증·Stage2≥5·RS≥70 규칙은 기존 알림 벨로 전달됩니다. 하단 상태 줄은 연결·데이터 나이·Model Health를 표시합니다. 새 오버레이는 Conviction에 들어가지 않습니다.

---

## 빠른 시작

### 요구사항

- Docker & Docker Compose v2

### 실행

```bash
git clone <repo-url>
cd sniperboard

# 1. 환경변수 파일 생성 (최초 1회)
cp .env.example .env

# 2. 빌드 및 실행
docker compose up --build -d
```

| 서비스 | URL |
|--------|-----|
| 대시보드 | http://localhost:4000 |
| API 문서 | http://localhost:5001/docs |

> 첫 로딩 시 yfinance 데이터 다운로드로 30초~2분 소요될 수 있습니다.

---

## 모바일 지원

iOS Safari / Android Chrome 에서 동작하는 모바일 반응형 UI를 제공합니다.

### 접속 방법

같은 Wi-Fi에 연결된 스마트폰에서:

1. Mac의 로컬 IP 확인:
   ```bash
   ifconfig | grep "inet " | grep -v 127.0.0.1
   ```
2. 개발 서버를 네트워크에 바인딩:
   ```bash
   cd frontend && npx next dev -H 0.0.0.0 -p 3000
   ```
3. 스마트폰 브라우저에서: `http://<Mac-IP>:3000`

### 모바일 UI 구성

브레이크포인트 `max-width: 767px` 기준으로 자동 전환됩니다.

| 데스크톱 | 모바일 |
|----------|--------|
| 좌측 Rail 네비게이션 | 하단 탭바 5탭 + "더보기" 시트 (브리핑/시장/워치/심리/분석 + 더보기) |
| 상단 MarketStrip | 숨김 |
| 상단바 (검색·종목버튼·Regime) | 슬림 헤더 (로고·보드명·테마 토글만) |
| 다열 그리드 카드 배치 | 단일 컬럼 세로 스택 |

### 모바일 최적화 보드 4개

| Overview | DeepDive | Macro | Sentiment |
|:---:|:---:|:---:|:---:|
| <img src="assets/images/mobile-overview.jpg" width="200"/> | <img src="assets/images/mobile-deepdive.jpg" width="200"/> | <img src="assets/images/mobile-macro.jpg" width="200"/> | <img src="assets/images/mobile-sentiment.jpg" width="200"/> |
| 시장 | 종합분석 | 매크로 | 심리 |

**Overview (시장)** — Big→Detail 순서
- Risk Regime → Market Breadth → VIX → Sector Momentum → 진입 레이더 → Conviction 리더보드 → AI Insight(접기/펼치기) → 세부 지표

**DeepDive (종합분석)**
- 종목 선택바(가로 스크롤) → 일봉 차트(300px) → R:R 진입 계획 → Stage 2 체크리스트 → 세력 참여도 → AI Brief(접기/펼치기) → 소셜·실적

**Macro (매크로)**
- 종합 판정 배너 → 6개 그룹 카드(1열) → Sector Rotation → 상세 해석(접기/펼치기)

**Sentiment (심리)**
- Market Sentiment → Symbol Sentiment → Top News(접기/펼치기) → 데이터 안내

### 아이폰 홈바 대응

`viewport-fit=cover` + `env(safe-area-inset-bottom)` 적용으로 하단 탭바가 홈 인디케이터와 겹치지 않습니다.

---

## 환경변수 설정

### 1. `.env` — 프론트엔드 빌드 변수

```bash
cp .env.example .env
```

프론트엔드는 **상대 URL** (`/api/*`)을 사용하며, Next.js가 백엔드로 프록시합니다. IP가 번들에 포함되지 않으므로 VPN 환경에서도 정상 동작합니다.

| 변수 | 위치 | 기본값 | 설명 |
|------|------|--------|------|
| `BACKEND_URL` | `docker-compose.yml` 빌드 인자 + 환경 변수 | `http://localhost:5001` | Next.js API 프록시 rewrites에 사용되는 백엔드 URL. **빌드 시 평가** → 변경 시 재빌드 필요. |

> **Docker Compose**: `BACKEND_URL=http://backend:8000`이 빌드 인자와 런타임 환경 변수로 자동 주입됩니다.
> **로컬 개발 (Docker 없이)**: `npm run dev` 전에 `BACKEND_URL=http://localhost:8000`을 셸에서 설정하세요.

### 2. `docker-compose.yml` — 백엔드 환경변수

| 변수 | 필수 | 설명 |
|------|------|------|
| `SENTIMENT_DATA_URL` | 선택 | 소셜 심리 데이터 JSON GitHub raw URL. 미설정 시 Sentiment 보드 비활성화. |
| `SENTIMENT_DATA_HISTORY_BASE` | 선택 | 심리 히스토리 파일 base URL (파일명 제외). |
| `BRIEF_DATA_URL` | 선택 | AI Daily Brief JSON GitHub raw URL. 미설정 시 AI Snapshot이 Regime 텍스트로 대체. |
| `EARNINGS_DATA_URL` | 선택 | Earnings Intelligence JSON GitHub raw URL. 미설정 시 Earnings 카드 숨김. |
| `SENTIMENT_DATA_TOKEN` | 선택 | GitHub PAT. 데이터 리포가 private일 때만 필요. |

> **선택 변수 미설정 시**: 오류 없이 실행됩니다. 기본 매매 신호(Intraday·Daily·Watchlist·Macro·Regime)는 환경변수 없이도 정상 동작합니다.

---

## 화면 구성 — 12 보드

좌측 **Rail** 아이콘을 클릭해 보드를 전환합니다 (모바일: 하단 탭바). 상단 검색창 또는 **⌘K** 커맨드 팔레트로 종목·보드를 빠르게 전환할 수 있습니다.

각 보드에는 **3단계 도움말 시스템**이 통합되어 있습니다:
- **ⓘ 팝오버**: 카드 제목·지표 이름 옆에 위치. 클릭하면 해당 지표의 쉬운 설명을 팝오버로 확인. 뷰포트 경계를 자동 감지해 화면 밖으로 벗어나지 않습니다.
- **? 가이드 버튼**: MarketStrip 우측 끝 고정. 클릭하면 현재 보드의 슬라이드오버 패널이 열리며 "이 화면은 / 핵심 지표 읽는 법 / 지금 이렇게 쓰세요" 3섹션 가이드 제공.
- **⌘K 용어 검색**: 팔레트 입력창에 `?` 입력 시 용어 검색 모드 전환. `? vix`, `? stage2` 등으로 30개 용어 검색.

---

### Overview — 시장 한눈에 보기

![Overview](assets/images/screenshot-overview.png)

시장 전체 상황을 한 화면에서 파악하는 메인 보드. 11개 카드로 구성됩니다.

| 카드 | 내용 |
|------|------|
| **AI Market Snapshot** | Grok AI가 생성한 시장 내러티브 (tone · key_themes · watch_points) + 워치리스트 전 종목 AI 분석 (Setup Quality A+~D · Action Bias · 한 줄 요약). briefData 없을 때는 Regime 텍스트로 자동 대체. ⏱ 데이터 신선도 배지. |
| **Earnings Calendar** | 워치리스트 30일 이내 실적 발표 일정. 리스크 등급(high/med/low) + 임박/진입권/관망 티어. 각 행에서 해당 종목 [Perplexity Finance 실적](https://www.perplexity.ai/finance) 페이지로 이동. ⏱ 신선도 배지. |
| **Risk Regime** | 매크로 환경 0~100점 종합 (5요소: Trend · Breadth · Credit · Volatility · Momentum + 원시 수치). RadialGauge 시각화. |
| **Distribution Days** | SPY·QQQ 기관 분배일 카운트 (O'Neil, 25거래일 기준). OK / WARNING / DANGER 등급. |
| **Market Breadth** | SPY·RSP·MAGS·IWM 5일 수익률 비교. Mag7 주도 협소 랠리 자동 경고. |
| **Volatility · VIX** | ^VIX + ^VIX9D 레벨 + RSI 게이지 바. VIX 백워데이션(단기>장기) 자동 감지. |
| **Credit Stress** | HYG·JNK·LQD·IEF 가격·5일 변화율. 신용 위험 선행 지표. |
| **진입 레이더** | 워치리스트 6종목의 Entry 가격까지 거리(%) 오름차순. ≤5%는 강조 표시. 이미 돌파했으면 "돌파" 배지. |
| **Conviction 리더보드** | 워치리스트 6종목 Conviction Score 내림차순 가로 막대 차트 + ConvictionBadge 색상 등급. |
| **Sector Momentum** | SMH·XLE·XLY·XHB·ITA 5일 수익률 순위 + EMA21 위/아래 상태. |
| **Watchlist Top 3** | Stage 2 점수 상위 3종목 미리보기. |

---

### Deep Dive — 종합 종목 분석

![Deep Dive](assets/images/screenshot-deepdive.png)

한 종목에 대한 모든 관점을 하나의 흐름으로 배치한 종합 분석 보드. 보드 상단에서 종목을 직접 전환할 수 있습니다.

**Row 1 — 상황 인식 바 (전체 너비)**

종목 선택 버튼 | 현재가 · RSI · EMA21 + 인트라데이 스파크라인 | Stage2 점수 · Conviction 배지 · 월봉 단계 · 시장구조 · 활성 신호 배지를 한 줄로 표시. PRE/POST 마켓 가격·변화율 실시간 표시 (정규장 외 시간대).

- **심볼 정보 줄** — 시가총액·52W High/Low·섹터 + **Perplexity Finance** 시세 페이지 딥링크 (`/finance/{종목}`, 새 탭, 데이터 수집 없음).

**Row 2 — 기술 심층 (60% : 40%)**
- **Daily Chart**: 1년 일봉 캔들 + EMA8/21/50/200 + 가우시안 채널(보라) + Entry·Stop 라인
- **Stage 2 체크리스트**: 7항목 2컬럼 + 월봉 EMA10 배너 + RS Score · 52주이격 · 조정폭 · EMA200기울기 KPI 4개

**Row 3 — 세력참여도 분석 (60%) + R:R 진입 계획 (40%)**
- **세력참여도 분석**: 최근 60거래일 등락 히트맵(3행×20열) + 상승/하락 거래량 비율 + 거래량 추세 + 집중일 감지 + 세력 점수(0~100) + 10일 누적 매집/분산 그리드
- **R:R 진입 계획**: 셋업 상태 배지(준비/관망/무효·회피) + Entry까지 거리% + 시스템 피벗 Entry/Stop/Target(20일 고점×1.005, 공식 불변) + 빨강1:녹색3 바 + 포지션(Ready일 때만 강조). Entry에서 멀리 떨어지거나 Stage2가 약하면 수치를 흐리게 하고 깊은 조정 안내. 보조 **「즉시 시장가 진입 시」** ATR 예시는 참고용(시스템 신호 아님).

**Row 4 — 심리 · AI · 실적 (3등분, 동일 높이)**
- **소셜 심리**: composite_score ScoreBar(−2~+2) + 전일 델타 + 핵심 이유 + 주요 뉴스 + 심리 추이 차트 토글 (7일/30일)
- **AI 분석 Brief**: Setup Quality(A+~D) + Action Bias 배지 + 분석문 + 기회/리스크 블록
- **실적 발표**: 임박 시 발표일·D-Day·EPS·Beat율 표시; 없으면 최근 실적 결과(EPS 서프라이즈·AI 반응) 자동 표시. 하단에서 Perplexity `/finance/{종목}/earnings` (트랜스크립트·beat/miss·하이라이트)로 이동.

**Row 5 — 매크로 맥락 (60% : 40%)**
- **Risk Regime**: RadialGauge(0~100) + 레짐 설명 + 5요소 바(Trend/Breadth/Credit/Volatility/Momentum)
- **시장 전체 심리**: composite_score ScoreBar + 핵심 이유 + 주요 뉴스

---

### Intraday — 실시간 신호 (30초 자동 갱신)

![Intraday](assets/images/screenshot-intraday.png)

- 1분/5분/15분/1시간봉 캔들차트 (EMA21 황색 · EMA50 인디고 오버레이)
- 6개 매매 신호 마커 차트 위 오버레이 (▲ 매수 / ▼ 경고)
- **Active Signals 패널**: 활성 신호별 진입 조건 가이드 (가격·RSI·EMA 기준). 각 신호명 옆 ⓘ 팝오버로 상세 조건 확인 가능.
- **RSI(14) 게이지 바**: 과매수/과매도 영역 표시
- **R:R 계산기**: ATR 기반 자동 진입·손절·목표가 + 포지션 크기 (계좌 크기·리스크 % 설정)

---

### Daily — Stage 2 + 가우시안 채널

![Daily](assets/images/screenshot-daily.png)

- 252봉(1년) 일봉 차트 (EMA8·21·50·200 + 가우시안 채널 + Entry/Stop 라인)
- **Minervini Stage 2 체크리스트** 7항목: 이평선 정배열 / EMA200 상승 / 52주 고점 근접 / 저점 반등 / 얕은 조정 / RS Score / 거래량 수축. 0~7점 채점.
- **월봉 추세 배지**: 일봉 데이터를 월봉으로 리샘플링해 10개월 EMA 기준 단계 판별 (상승확인 · 약화 · 중립 · 하락)
- **시장 구조 감지**: HH·HL·LH·LL 패턴 (UPTREND / DOWNTREND / DISTRIBUTION / ACCUMULATION)
- **RSI 다이버전스**: 상승·하락 다이버전스 자동 감지 (최근 40봉 스윙 포인트 비교)
- **베어 플래그 패턴** 감지
- **가우시안 채널 상태**: 돌파 · 리테스트 · 이탈 구분 (look-ahead bias 없는 인과 커널)
- **Conviction 배지**: Stage2 + Sentiment + Regime 3요소 가중 종합 점수 (0~100)
- **R:R 패널**: 셋업 상태(준비/관망/무효) + Entry 거리 + 피벗 Entry/Stop/Target + 포지션(Ready일 때) + 즉시 진입 참고 수치. 카드 ⓘ 버튼으로 R:R 개념 팝오버 설명 제공.

---

### Watchlist — Stage 2 정렬 테이블

![Watchlist](assets/images/screenshot-watchlist.png)

- TIER1 (TSM · NVDA · META · TSLA · PLTR · MU · CRWD · AMZN · MSFT · AAPL · GOOGL · SPCX) + TIER2 (RKLB · CEG · VST · ALAB · OKLO · APP · ANET · NVO · QBTS · SOFI) Stage 2 점수 내림차순 정렬
- 컬럼: 가격 · Stage 2(7점 만점) · RS Score · 52주 고점 이격 · 진입가 · 손절가 · 목표가 · 체크 인디케이터 · 월봉 단계 · **Conviction** 배지
- 행 클릭 → 해당 종목으로 전환 후 Daily 보드 이동
- **RS Score 순위 바**: 6종목 상대강도 가로 막대 정렬 (≥70 녹 / 50~70 청록 / <50 적)
- **RS 백분위 + 베타**: 각 행에 `rs_score_percentile`(RS Score 옆 P{n} — 워치리스트 내 상대순위)과 `beta_63d`(SPY 대비 롤링 베타)를 별도 컬럼으로 표시
- **Stage 2 체크 히트맵**: 7종목 × 7조건 매트릭스 (충족=녹 칸)
- **Risk / Reward**: Entry 중심 좌(risk 적)·우(reward 녹) 대칭 바 + 1:N 비율

---

### Macro — 섹터 로테이션 + 글로벌 지표

![Macro](assets/images/screenshot-macro.png)

- **AI 종합 판정 배너**: RISK-ON / MIXED / RISK-OFF 신호등 + AI 해석 텍스트 (Grok이 생성, 30분 캐시). 배너 클릭으로 상세 해석 펼치기.
- **섹터 로테이션 바**: ITA · XLE · SMH · XLY · XHB 1일 수익률 정렬 (상대 강도 한눈에 파악)
- **6그룹 카드** (각 카드마다 🟢🟡🔴 신호등 · ↗↘ 방향 + ⓘ 팝오버):
  - **변동성**: VIX · VIX9D · VVIX (공포 게이지 — 14 이하 안정 / 20 경계 / 30 이상 공포)
  - **시장 폭**: SPY · RSP · MAGS · IWM (RSP가 SPY보다 약하면 대형주 편중 경고)
  - **신용 스트레스**: HYG · JNK · LQD · IEF (HYG 강세 = Risk-On, 약세 = 공포)
  - **달러·금리**: DXY · TNX · TLT (달러 강세·금리 상승은 주식에 역풍)
  - **원자재**: CL=F(유가) · GLD(금) (원유=경기 선행, 금=안전자산 선호)
  - **섹터 ETF**: SMH · XLE · XLY · XHB · ITA (돈이 몰리는 섹터 파악)
- 21개 심볼 가격 · 1D 변화율 · 시장 구조 표시 · ⏱ AI 신선도 배지

---

### Sentiment — 소셜 심리 분석

![Sentiment](assets/images/screenshot-sentiment.png)

- **시장 전체 심리 게이지**: 극도공포 ~ 도취 5단계 + composite_score 수치 (−2 ~ +2 범위). ⓘ 팝오버로 복합점수 계산 방식 설명.
- **종목별 심리 카드**: 감정 점수 · ScoreBar 시각화 · 트렌드 · 멘션량 · 봇 의심도 · 핵심 이유 · Setup Quality(A+~D) 배지
- **심리 추이 차트**: 카드 클릭 시 펼쳐지는 7일/30일 토글 차트 — 주가 라인(좌축) + composite_score 오버레이(우측 −2~+2)
- **주요 뉴스**: 시장 전체 및 종목별 상위 뉴스 헤드라인·요약·출처 표시
- **소셜 심리 데이터 이해 카드** (하단 상설): 데이터 수집 방식 · 복합점수 범위 시각화 · 역발상 전략 원리 · 올바른 활용법 · 주의사항 5섹션으로 구성
- 소셜 데이터는 외부 cron(Mac Mini)이 하루 2회(05:30/22:30 KST) 수집·갱신
- 아직 수집되지 않은 종목(예: SPCX 등 신규 IPO)은 다음 수집 전까지 **"심리 데이터 수집 예정"** 플레이스홀더 카드 표시

---

### Backtest — 과거 신호 성과 검증

Stage2 신호를 2019년부터 현재까지 시뮬레이션. 과적합 방지 설계.

| 설계 원칙 | 구현 내용 |
|-----------|-----------|
| **look-ahead bias 없음** | T-1 신호 → T일 체결 (당일 즉시 체결 금지). TDD로 검증. |
| **생존 편향 공개** | 현재 워치리스트 기준 — 대시보드에 명시. |
| **표본 내/외 분리** | IS: ~2023(훈련) / OOS: 2024~(실제 검증). OOS > IS = 과적합 없음. |
| **몬테카를로 검증** | 10,000 부트스트랩 리샘플링 → 양수 기대값 확률 99.8% |
| **슬리피지 포함** | 0.05% 포함. 수수료 0% (미국 브로커 기준). |
| **위험조정수익률** | Sharpe / Sortino 비율 (API 응답의 `sharpe_ratio`/`sortino_ratio`). 항상 시장에 있다는 가정 대신 관측된 캘린더 스팬 기준으로 연환산. |

**최적 설정** (RS≥70 + SPY>EMA200 필터): 145거래 · 승률 38.6% · 기대값 +0.460R · OOS +0.511R

**AMZN 구조적 한계**: 모든 파라미터 조합에서 승률 21% — Stage2 피벗 돌파가 AMZN의 박스권 가격 구조와 구조적으로 불일치. 종목별 테이블에 명시.

---

### Signal Tracker — 라이브 vs. 백테스트 검증

신호 도구 중 SniperBoard를 차별화하는 핵심 화면.

| 섹션 | 내용 |
|------|------|
| **모델 헬스 배너** | ON_TRACK / WATCH / UNDERPERFORMING — +0.460R 백테스트 기준값 대비. 신뢰도: LOW(<30거래) → MEDIUM → HIGH(80+). |
| **KPI 비교** | 라이브 승률/기대값/손익비 vs. 백테스트 값. 차이값 강조. |
| **누적 R 곡선** | 라이브 자산곡선 + 백테스트 기준선(회색 점선) 동일 차트 동일 R 스케일 오버레이. |
| **현재 파이프라인** | PENDING(진입 대기) + ACTIVE(보유 중) 신호. 진입가/손절가/목표가 + R:R 표시. |
| **레짐별 성과** | RISK_ON / MIXED / RISK_OFF별 기대값 — 신호가 언제 작동하는지 파악. |
| **신호 이력 테이블** | 모든 로깅된 신호와 결과. WIN / LOSS / TIMEOUT / CANCELLED 필터. |

자동 로깅: `/watchlist`가 갱신될 때마다 Stage2 ≥ 5 신호가 자동 기록됩니다. 수동 입력 불필요.

---

## 핵심 기능

### 매매 신호 시스템

#### 6개 단기 신호 (Intraday)

| 신호 | 핵심 조건 | 행동 |
|------|-----------|------|
| **Sniper** | EMA21 0.4% 이내 + RSI 38~58 + 거래량 전봉 대비 1.4배 | 진입 |
| **VCP** | 30봉 신고가 + 거래량 2배 + ATR 8봉 연속 수축 | 돌파 진입 |
| **Pullback** | 15봉 고점 대비 4.5~9% 조정 + EMA 지지 + MACD 3봉 반등 | 눌림 진입 |
| **StrongTrend** | 가격>EMA21>EMA50 + EMA 기울기 +0.15% + RSI 52~78 | 홀딩 |
| **Overbought** | RSI≥76 + EMA21 이격 +3.2% + 5봉 중 4양봉 | 분할 익절 |
| **Downtrend** | 가격<EMA21 + 음의 기울기 + 거래량 급증 + 8봉 신저가 | 접근 금지 |

#### Stage 2 체크리스트 (Minervini, 일봉)

| 항목 | 기준 |
|------|------|
| Price > EMA21 > EMA50 > EMA200 | 이평선 정배열 |
| EMA200 상승 중 | 20일 기울기 양수 |
| 52주 고점 −25% 이내 | 52주 고점 근접 |
| 52주 저점 +30% 이상 | 저점 대비 충분한 반등 |
| 최근 조정 15% 이내 | 20일 고점 대비 얕은 조정 |
| RS Score ≥ 50 | 63일 수익률 SPY 대비 우위 (조정가 기반) |
| 거래량 수축 | 5일 평균 < 20일 평균 |

**점수**: 6~7점 진입 고려 / 4~5점 관망 / 3점 이하 회피

#### Conviction Composite Score

Stage 2 점수(40%) + 소셜 심리(30%) + Risk Regime(30%)을 가중 평균한 0~100점 종합 신뢰도 점수. ConvictionBadge로 전 보드에서 통일 표시:
- **65+ (bull)**: 강한 진입 신호
- **50~64 (teal)**: 진입 고려
- **35~49 (warn)**: 관망
- **35 미만 (bear)**: 회피

#### Risk Regime

5요소(Trend·Breadth·Credit·Volatility·Momentum) 각 0~20점, 합산 0~100점:

| 등급 | 점수 | 의미 |
|------|------|------|
| RISK_ON | 80~100 | 추세 추종 전략 유효 |
| CONSTRUCTIVE | 60~79 | 선별적 진입 가능 |
| MIXED | 40~59 | 포지션 사이즈 축소 |
| DEFENSIVE | 20~39 | 현금 비중 확대 |
| RISK_OFF | 0~19 | 신규 매수 자제 |

#### R:R 계산기 / 진입 계획 상태

**시스템 계획 (피벗 공식 불변):**
```
진입가 = 20일 고가 최대 × 1.005   (피벗 돌파 기준)
손절가 = 진입가 − 2 × ATR(14)
목표가 = 진입가 + 3 × (진입가 − 손절가)   → R:R = 1:3
매수 수량 = (계좌 × 리스크%) ÷ (진입가 − 손절가)   # UI는 Setup Ready일 때만 수량 강조
```

**셋업 상태** (`frontend/lib/entryPlan.ts`, DeepDive·Daily 공유):

| 상태 | 의미 |
|------|------|
| **셋업 준비** | Stage2 ≥ 5 이고 Entry ~5% 이내(또는 상회) — 돌파 시 계획 유효 |
| **관망** | 중간 거리 또는 Stage2 부분 충족 — 대기 |
| **셋업 무효 · 회피** | Entry 대비 멀리(>15%) 또는 Stage2 약함 — 매수 신호 아님 |

**Entry까지 거리** = `(진입가 − 현재가) / 현재가 × 100`.  
**즉시 시장가 진입** (보조) = 현재가 + 2×ATR 손절 + 1:3 목표 — 참고용, 시스템 피벗 계획을 대체하지 않음.

### AI 파이프라인

Mac Mini cron이 하루 2회 외부 데이터를 생성해 GitHub에 푸시하며, 백엔드가 이를 30~60분 캐시로 서빙합니다.

```
05:30/22:30 KST: collect_sentiment.py → GitHub latest.json (소셜 심리, TIER1 개별+TIER2 배치)
06:00/22:00 KST: collect_brief.py
    ├─ SniperBoard API (/regime, /daily, /watchlist)
    ├─ 소셜 심리 데이터
    └─ Grok/Hermes → 시장 내러티브 + 종목별 Brief → GitHub brief/latest.json
06:15/22:15 KST: collect_macro_insight.py → GitHub macro/latest.json
06:30 KST (1회/일): collect_earnings.py → GitHub earnings/latest.json
06:45 KST (1회/일): collect_morning_briefing.py → GitHub briefing/latest.json
```

각 응답에 `meta: {fetched_at, age_minutes, source}` 포함 — UI에서 ⏱ 신선도 배지로 표시.

헬스 모니터(`market-sentiment-data/monitor/health_check.py`)가 2시간마다 cron 실행되며, 데이터 오래됨·Docker 중단·API 무응답 등 이상 감지 시 macOS 알림을 전송합니다.

---

## API 엔드포인트

베이스 URL: `http://localhost:5001/api`

| 경로 | 설명 |
|------|------|
| `GET /ohlcv?symbol=&tf=` | 단기 OHLCV + 6신호 불리언 배열 + EMA21/50/RSI/ATR |
| `GET /latest-signal?symbol=&tf=` | 최신 캔들 신호 요약 |
| `GET /daily?symbol=` | 252봉 일봉 + Stage2 전체 분석 (조정가 기반 장기 지표) |
| `GET /macro` | 24개 매크로 심볼 가격·변화율·지표 |
| `GET /watchlist` | 워치리스트 Stage2 점수 내림차순 + Conviction Score |
| `GET /regime` | Risk Regime 5요소 종합 점수 |
| `GET /distribution-days` | SPY·QQQ Distribution Day 카운트 |
| `GET /prepost?symbol=` | 프리/애프터마켓·주간거래 가격·변화율·market_state (주간거래는 이번 세션에 받은 가격만) |
| `GET /sentiment` | 소셜 심리 데이터 + `meta` |
| `GET /sentiment/history?symbol=&days=` | N일치 심리 포인트 배열 (days: 1~30, 5분 TTL) |
| `GET /brief` | AI Daily Brief + `meta` |
| `GET /earnings` | Earnings Intelligence + `meta` |
| `GET /backtest/result` | 캐시된 백테스트 결과 JSON (없으면 404) |
| `POST /backtest/run` | 백테스트 즉시 실행. 파라미터: `rs_threshold`, `use_spy_filter`, `threshold` |
| `POST /backtest/sweep` | 8개 파라미터 조합 일괄 실험 |
| `GET /signal-log` | 라이브 신호 로그 (자동 기록). 파라미터: `symbol`, `limit` |
| `GET /signal-log/stats` | 라이브 성과 통계 vs. 백테스트 기준값. 모델 헬스 + 레짐별 분해 포함. |
| `POST /signal-log/refresh` | PENDING/ACTIVE 신호 결과를 최신 가격으로 갱신 (백그라운드) |

전체 응답 스키마: `backend/api/schemas.py` 참고

---

## MCP 서버

SniperBoard는 모든 `/api/*` 엔드포인트(40개)를 도구로 노출하는 stdio
[MCP](https://modelcontextprotocol.io) 서버(`mcp_server/`)를 제공합니다.
Claude Desktop, Claude Code, 그리고 향후 MCP를 지원하게 될 Grok 같은
클라이언트가 SniperBoard를 직접 조회·조작할 수 있습니다 — 워치리스트/
시그널/매크로/센티먼트/브리핑 전체 스캔은 물론, 백테스트 실행이나 시그널
로그 갱신 같은 상태 변경 액션도 포함됩니다. 실행 중인 백엔드로 위임하는
얇은 HTTP 패스스루이며, MCP 서버 자체에는 비즈니스 로직이 없습니다. 설치와
클라이언트 등록 방법은 `mcp_server/README.md`를 참고하세요.

---

## 기술 스택

### Frontend

| 기술 | 버전 | 용도 |
|------|------|------|
| Next.js | 16.2 | React 프레임워크 (App Router) |
| React | 19.2 | UI |
| TypeScript | 5.x | 타입 안전성 |
| Tailwind CSS | 4.x | 스타일링 |
| lightweight-charts | 4.2 | 캔들스틱 차트 |
| TanStack Query | 5.x | 서버 상태 관리·캐싱·폴링 |
| Zustand | 5.x | 클라이언트 전역 상태 (localStorage 영속) |

### Backend

| 기술 | 용도 |
|------|------|
| FastAPI | REST API 서버 |
| pandas / numpy | 신호·지표·패턴 계산 |
| yfinance | OHLCV 데이터 수집 (15분 지연, 무료) |
| uvicorn | ASGI 서버 |
| pytest | 테스트 |

---

## 로컬 개발

```bash
# 백엔드 (port 8000)
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000

# 프론트엔드 (port 3000)
cd frontend
npm install
BACKEND_URL=http://localhost:8000 npm run dev
```

---

## 주의사항

- yfinance는 개발·테스트용 무료 API입니다 (15분 지연 데이터). 운영 환경에서는 유료 데이터 소스 권장.
- 스플릿 종목(예: NVDA)의 52주 고저·RS Score·EMA200 기울기 등 장기 지표는 조정가(adj_close) 기반으로 계산되어 정확도를 보장합니다. 단기 신호·가우시안 채널은 원가(raw) 기준 그대로입니다.
- 매매 신호와 분석은 **참고용**입니다. 투자 손실에 대한 책임은 사용자 본인에게 있습니다.
- Risk Regime · Distribution Day는 **후행 지표**입니다 — 매매 신호가 아닌 시장 환경 진단입니다.
- 미국 주식 시장 운영 시간(ET 09:30~16:00) 외에는 단기 데이터가 갱신되지 않습니다.
- CORS는 현재 개발용으로 모든 origin을 허용합니다 (`allow_origins=["*"]`).

---

## 라이선스

MIT © pjhwa
