> 한국어 문서: [README.ko.md](./README.ko.md)

# SniperBoard

**Precision Signal Dashboard for US Equities**
*Swing trading dashboard based on Livermore · O'Neil · Minervini methodologies*

[![Next.js](https://img.shields.io/badge/Next.js-16.2-black?logo=next.js&logoColor=white)](https://nextjs.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-latest-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)](https://python.org/)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white)](https://docs.docker.com/compose/)

---

## Overview

SniperBoard is a web-based trading signal dashboard for US equity swing trading.

- **Backend**: FastAPI + yfinance + pandas — real-time calculation of technical indicators and trade signals
- **Frontend**: Next.js 16 + lightweight-charts — interactive charts and 12 specialized boards
- **AI Pipeline**: Grok/Hermes models combine technical indicators + social sentiment to generate market narratives (external cron job)
- **Signal Philosophy**: VCP · Sniper · Pullback (O'Neil/Livermore) + Stage 2 (Minervini) + Conviction composite score + Risk Regime + Distribution Days
- **Language Support**: EN/KO toggle in the Topbar — all UI labels, glossary (30 terms), signal descriptions, macro symbol names, and AI-generated text switch instantly. AI data uses bilingual `_en`/`_ko` fields (schema v2.0); v1.x data falls back gracefully.

Plaid DS-based dark/light theme. ⌘K command palette accepts Bloomberg-style GO commands (`TSLA`, `TSLA S2`, `TSLA RR`, `WATCH`, `REGIME`, `INSIDER TSLA`). Empty `?` opens keyboard shortcuts; `?term` is glossary search (30 terms). Desktop Trade / Research / Macro workspaces persist. Daily/intraday charts expose RSI/MACD/BB/ATR/VWAP toggles plus trendline / Fibonacci / horizontal-line drawings. DeepDive shows reference-only insider, short-float, RS-horizon, and unusual-options overlays; Macro adds US CPI/FOMC/NFP calendar, sector quadrants, and cross-asset correlation. Overlay alerts (price cross, volume spike, Stage2≥5, RS≥70) land in the existing bell. Status strip shows connection, data age, and Model Health. None of the new overlays feed Conviction.

---

## Why SniperBoard — Competitive Advantages

Most signal dashboards show signals but never prove they work. SniperBoard is built on a different principle: **show everything, prove everything**.

| Advantage | SniperBoard | Typical Competitors |
|-----------|-------------|---------------------|
| **Signal accountability** | Every Stage2 signal auto-logged. Every outcome tracked (WIN/LOSS/TIMEOUT). No cherry-picking. | Curated highlights only |
| **Backtest → Live validation loop** | Historical backtest (+0.460R expectancy, 99.8% MC confidence) compared against real-time live performance on the **Signal Tracker** board | Backtest results (if any) never updated with live outcomes |
| **Model Health indicator** | Real-time ON_TRACK / WATCH / UNDERPERFORMING status based on live trades vs. backtest baseline | Not provided |
| **Regime-aware signal quality** | Live performance broken down by market regime (RISK_ON / MIXED / RISK_OFF) — shows *when* signals work | Not provided |
| **Statistical confidence** | Monte Carlo bootstrap (10,000 simulations) proves edge is real, not luck (prob. of positive expectancy: 99.8%) | Not provided |
| **Transparent methodology** | Every limitation disclosed: survivorship bias, slippage, IS/OOS split, no look-ahead — in the UI | Rarely disclosed |
| **Conviction composite score** | Stage2 (40%) + Social Sentiment (30%) + Risk Regime (30%) = single actionable score per symbol | Single-factor only |
| **Bilingual (EN/KO)** | Full UI, AI narratives, glossary (30 terms) all switch instantly | English-only |
| **AI market narratives** | Grok/Hermes generates bilingual daily briefs, earnings intelligence, and macro interpretation from actual signal + sentiment data | Generic AI summaries |
| **Automated journaling** | Signals auto-logged when watchlist refreshes — no manual entry | Manual input required |
| **Actionable alerts (C4)** | Topbar bell: earnings D-day/D-1, open Stage2 signals, model health, briefing integrity | Passive-only or none |
| **Auditable AI sources (P2+)** | Geopolitical `source_hint` and social top_news resolve to search/profile links (never fake article IDs) | Opaque AI prose |

### Insight Lab — Historical Proof Across AI & Social Layers

Rail icon **Insight / 통찰**. Uses accumulated `market-sentiment-data` history (sentiment · brief · macro · briefing) joined with prices:

| MVP | What it answers |
|-----|-----------------|
| **1 Divergence → Forward return** | Do social bullish/bearish divergence labels lead price over 3/5/10 trading days? Includes `none` control contrast. |
| **2 AI action hit-rate** | Do brief `action_bias` / morning briefing `action` (buy/avoid) historically align with 5d direction? |
| **3 Theme persistence** | Which narrative themes recur, max consecutive days, optional SPY same-day co-move (observational). |
| **4 Macro × mood** | Macro judgment transitions vs market composite; pre_open→post_close same-day mood shift. |

Every table shows **n**, **confidence**, and **honest_gap** when sample is thin. Integrity panel flags data-load / count bugs. **Not trading advice.**

**Mobile:** Accessible via the BottomTabs "More" sheet — tap **More → Insight (통찰)** to open the board. Hero KPI summary (edge Δ, buy/avoid hit-rate, macro judgment, pre→post Δ, integrity badge) shown first. Tables switch to card layout on narrow screens; all tables have horizontal scroll. Desktop 2-column layout unchanged.

### Signal Tracker — The Key Differentiator

The **Signal Tracker** board (`🎯` in the Rail) implements a perpetual hypothesis test:

```
Hypothesis: "Stage2 ≥ 5 signals produce +0.460R expectancy (RS≥70 + SPY filter)"

Test: Every signal auto-logged → outcome resolved → live stats vs. baseline
Result: Model Health = ON_TRACK / WATCH / UNDERPERFORMING
```

As trades accumulate (30+ = MEDIUM confidence, 80+ = HIGH confidence), the live equity curve is overlaid against the backtest baseline on the same chart. Regime breakdown shows which market conditions amplify or suppress signal edge.

No other retail-facing tool for this methodology space offers this level of real-time accountability.

---

## Quick Start

### Requirements

- Docker & Docker Compose v2

### Run

```bash
git clone <repo-url>
cd sniperboard

# 1. Create environment file (first time only)
cp .env.example .env

# 2. Build and start
docker compose up --build -d
```

| Service | URL |
|---------|-----|
| Dashboard | http://localhost:4000 |
| API Docs | http://localhost:5001/docs |

> First load may take 30 seconds to 2 minutes while yfinance downloads data.

---

## Mobile Support

Fully responsive mobile UI for iOS Safari and Android Chrome.

### Access

From a smartphone on the same Wi-Fi network:

1. Find your Mac's local IP:
   ```bash
   ifconfig | grep "inet " | grep -v 127.0.0.1
   ```
2. Bind the dev server to the network:
   ```bash
   cd frontend && npx next dev -H 0.0.0.0 -p 3000
   ```
3. Open `http://<Mac-IP>:3000` on your phone's browser.

### Mobile vs Desktop Layout

Breakpoint: `max-width: 767px`

| Desktop | Mobile |
|---------|--------|
| Left Rail navigation | Bottom tab bar (5 tabs + "More" sheet: Briefing / Market / Watch / Sentiment / Analysis + More) |
| MarketStrip across top | Hidden |
| Full topbar (search · symbols · Regime) | Slim header (logo · board name · theme toggle) |
| Multi-column grid layout | Single-column vertical stack |

The **More** sheet (bottom-right tab) gives access to: Insight (통찰) · Track (트래킹) · Macro (매크로) · Backtest (백테스트).

### Mobile-Optimized Boards (5)

| Overview | DeepDive | Macro | Sentiment | Insight |
|:---:|:---:|:---:|:---:|:---:|
| <img src="assets/images/mobile-overview.jpg" width="200"/> | <img src="assets/images/mobile-deepdive.jpg" width="200"/> | <img src="assets/images/mobile-macro.jpg" width="200"/> | <img src="assets/images/mobile-sentiment.jpg" width="200"/> | — |

**Overview** — Big→Detail order: Risk Regime → Market Breadth → VIX → Sector Momentum → Entry Radar → Conviction Leaderboard → AI Insight (collapsible) → detail cards

**DeepDive** — Symbol selector (horizontal scroll) → Daily chart (300px) → R:R Entry Plan → Stage 2 Checklist → Institutional Activity → AI Brief (collapsible) → Social & Earnings

**Macro** — Overall judgment banner → 6 group cards (1 column) → Sector Rotation → detailed interpretation (collapsible)

**Sentiment** — Market Sentiment → Symbol Sentiment → Top News (collapsible) → Data guide

**Insight Lab** — Controls (44px touch targets) → Integrity badge → Disclaimer (collapsible) → Hero KPI (6-cell 2-col grid: edge Δ / integrity / buy hit / avoid hit / macro / pre→post) → MVP-1 card list (each divergence type as a card) → MVP-2..4 tables with horizontal scroll

### iPhone Home Bar

`viewport-fit=cover` + `env(safe-area-inset-bottom)` applied so the bottom tab bar doesn't overlap the home indicator.

---

## Environment Variables

### 1. `.env` — Frontend build variables

```bash
cp .env.example .env
```

The frontend uses **relative API URLs** (`/api/*`) proxied by Next.js — no IP is baked into the client bundle. This means the app works correctly even when accessed via VPN or when the server IP changes.

| Variable | Where set | Default | Description |
|----------|-----------|---------|-------------|
| `BACKEND_URL` | `docker-compose.yml` build arg + environment | `http://localhost:5001` | Backend URL used by Next.js API proxy rewrites. Must be passed as a **build arg** (Next.js 16 evaluates `rewrites()` at build time). |

> **Docker Compose**: `BACKEND_URL=http://backend:8000` is automatically injected as both a build arg and runtime env — no manual configuration needed.
> **Local dev (no Docker)**: Set `BACKEND_URL=http://localhost:8000` in your shell before running `npm run dev`.

### 2. `docker-compose.yml` — Backend env vars

| Variable | Required | Description |
|----------|----------|-------------|
| `SENTIMENT_DATA_URL` | Optional | Social sentiment JSON GitHub raw URL. Sentiment board disabled if not set. |
| `SENTIMENT_DATA_HISTORY_BASE` | Optional | Sentiment history file base URL (without filename). |
| `BRIEF_DATA_URL` | Optional | AI Daily Brief JSON GitHub raw URL. AI Snapshot falls back to Regime text if not set. |
| `EARNINGS_DATA_URL` | Optional | Earnings Intelligence JSON GitHub raw URL. Earnings card hidden if not set. |
| `SENTIMENT_DATA_TOKEN` | Optional | GitHub PAT. Only required when the data repo is private. |

> **If optional vars are not set**: runs without errors. Core signals (Intraday · Daily · Watchlist · Macro · Regime) work without any env vars.

---

## Boards — 12 Views

Click **Rail** icons on the left to switch boards (mobile: bottom tab bar). Use the search bar or **⌘K** to quickly jump to any symbol or board.

Each board has a **3-tier help system**:
- **ⓘ Popover**: next to card titles and indicator names. Click for an easy explanation in a popover. Auto-detects viewport edges to prevent overflow.
- **? Guide button**: pinned to the right end of MarketStrip. Opens a slide-over panel with 3 sections: "What this board shows / How to read key indicators / How to use it now."
- **⌘K Glossary search**: type `?` in the palette input to enter glossary mode. Search `? vix`, `? stage2`, etc. across 30 terms.

---

### Overview — Market at a Glance

![Overview](assets/images/screenshot-overview.png)

The main board showing the full market picture in one view. 11 cards.

| Card | Content |
|------|---------|
| **AI Market Snapshot** | Grok AI-generated market narrative (tone · key_themes · watch_points) + per-symbol AI analysis (Setup Quality A+~D · Action Bias · one-line summary). Falls back to Regime text when briefData is unavailable. ⏱ Freshness badge. |
| **Earnings Calendar** | Upcoming earnings within 30 days. **Absolute `earnings_date` (YYYY-MM-DD) only** in the UI — no "D-n" / "N일 후" / "tomorrow". `days_until` is recomputed live (US/Eastern) for sort/tier only; AI free text is scrubbed to absolute dates on serve. Risk tier (high/med/low) + imminent/approaching/watching. Each row links out to that symbol's public [Perplexity Finance earnings](https://www.perplexity.ai/finance) page. ⏱ Freshness badge. |
| **Risk Regime** | Macro environment score 0~100 (5 factors: Trend · Breadth · Credit · Volatility · Momentum + raw values). RadialGauge visualization. |
| **Distribution Days** | SPY·QQQ institutional selling day count (O'Neil, 25 trading days). OK / WARNING / DANGER levels. |
| **Market Breadth** | SPY · RSP · MAGS · IWM 5-day return comparison. Auto-warns on narrow Mag7-led rallies. |
| **Volatility · VIX** | ^VIX + ^VIX9D levels + RSI gauge bar. Auto-detects VIX backwardation (short-term > long-term). |
| **Credit Stress** | HYG · JNK · LQD · IEF price and 5-day change rate. Leading credit risk indicator. |
| **Entry Radar** | Distance to Entry price (%) for 6 watchlist symbols, ascending order. ≤5% highlighted. "Breakout" badge if already above entry. |
| **Conviction Leaderboard** | Conviction Score horizontal bar chart for 6 watchlist symbols in descending order + ConvictionBadge color grades. |
| **Sector Momentum** | SMH · XLE · XLY · XHB · ITA 5-day return ranking + EMA21 above/below status. |
| **Watchlist Top 3** | Preview of top 3 symbols by Stage 2 score. |

---

### Deep Dive — Full Stock Analysis

![Deep Dive](assets/images/screenshot-deepdive.png)

All perspectives on one symbol in a single continuous flow. Switch the symbol directly at the top of the board.

**Row 1 — Situation Bar (full width)**

Symbol selector buttons | Current price · RSI · EMA21 + intraday sparkline | Stage2 score · Conviction badge · Monthly phase · Market structure · Active signal badges in one line. PRE/POST market price and change % in real time (outside regular hours).

- **Symbol Info Strip** — 선택 종목의 시가총액·52W High/Low·섹터 + **Perplexity Finance** quote page deep link (`/finance/{SYM}`, new tab, no data fetch).

**Row 2 — Technical Deep Dive (60% : 40%)**
- **Daily Chart**: 1-year daily candles + EMA8/21/50/200 + Gaussian Channel (purple) + Entry·Stop lines
- **Stage 2 Checklist**: 7 items in 2 columns + Monthly EMA10 banner + RS Score · 52w deviation · pullback depth · EMA200 slope — 4 KPIs

**Row 3 — Institutional Activity (60%) + R:R Entry Plan (40%)**
- **Institutional Activity**: 60-day up/down heatmap (3 rows × 20 columns) + up/down volume ratio + volume trend + concentrated day detection + institutional score (0~100) + 10-day accumulation/distribution grid
- **R:R Entry Plan**: **Setup status** badge (Ready / Watch / Invalid·Avoid) + **distance to pivot Entry (%)** + primary pivot Entry/Stop/Target (20d high × 1.005 — formulas unchanged) + red-1:green-3 bar + position size (emphasized only when Ready). When price is far below Entry or Stage2 is weak, levels are subdued with deep-drawdown copy. Secondary **“if market entry now”** ATR illustration is reference-only (not a system signal).

**Row 4 — Sentiment · AI · Earnings (3 equal columns)**
- **Social Sentiment**: composite_score ScoreBar (−2~+2) + prior-day delta + key reason + top news + sentiment trend chart toggle (7d/30d)
- **AI Analysis Brief**: Setup Quality (A+~D) + Action Bias badge + analysis text + opportunity/risk blocks
- **Earnings**: Shows absolute upcoming date (YYYY-MM-DD) · EPS · Beat rate when imminent; otherwise shows recent EPS surprise and AI reaction. Footer opens Perplexity `/finance/{SYM}/earnings` (transcripts · beat/miss · highlights).

**Row 5 — Macro Context (60% : 40%)**
- **Risk Regime**: RadialGauge (0~100) + regime description + 5-factor bar (Trend/Breadth/Credit/Volatility/Momentum)
- **Market-wide Sentiment**: composite_score ScoreBar + key reason + top news

---

### Intraday — Live Signals (30-second auto-refresh)

![Intraday](assets/images/screenshot-intraday.png)

- 1m/5m/15m/1h candle chart (EMA21 yellow · EMA50 indigo overlay)
- 6 signal markers overlaid on the chart (▲ buy / ▼ warning)
- **Active Signals panel**: entry condition guide per active signal (price · RSI · EMA criteria). ⓘ popover next to each signal name for detailed conditions.
- **RSI(14) gauge bar**: overbought/oversold zones visualized
- **R:R Calculator**: ATR-based auto entry/stop/target + position size (configure account size and risk %)

---

### Daily — Stage 2 + Gaussian Channel

![Daily](assets/images/screenshot-daily.png)

- 252-candle (1-year) daily chart (EMA8·21·50·200 + Gaussian Channel + Entry/Stop lines). **Requires 20+ trading days of history** — returns HTTP 404 for recent IPO stocks; the chart is hidden and a status message is shown instead.
- **Minervini Stage 2 Checklist** (7 items): EMA alignment / EMA200 rising / Near 52w high / Above 52w low / Shallow pullback / RS Score / Volume contracting. Scored 0~7.
- **Monthly Phase badge**: Daily data resampled to monthly candles, evaluated against 10-month EMA (Confirmed Uptrend · Weakening · Neutral · Downtrend)
- **Market Structure detection**: HH·HL·LH·LL patterns (UPTREND / DOWNTREND / DISTRIBUTION / ACCUMULATION)
- **RSI Divergence**: Auto-detects bullish/bearish divergence (comparing last 40-candle swing points)
- **Bear Flag pattern** detection
- **Gaussian Channel state**: Breakout · Retest · Below (causal kernel, no look-ahead bias)
- **Conviction badge**: Weighted composite of Stage2 + Sentiment + Regime (0~100)
- **R:R Panel**: Setup status (Ready / Watch / Invalid) + distance to Entry + pivot Entry/Stop/Target + position size (Ready only) + optional market-now reference levels. Card ⓘ button provides a R:R concept popover.

---

### Watchlist — Stage 2 Sorted Table

![Watchlist](assets/images/screenshot-watchlist.png)

- TIER1 (TSM · NVDA · META · TSLA · PLTR · MU · CRWD · AMZN · MSFT · AAPL · GOOGL · SPCX) + TIER2 (RKLB · CEG · VST · ALAB · OKLO · APP · ANET · NVO · QBTS · SOFI) sorted descending by Stage 2 score
- Columns: Price · Stage 2 (out of 7) · RS Score · 52w high deviation · Entry · Stop · Target · Check indicators · Monthly phase · **Conviction** badge
- Row click → switches to that symbol and navigates to Daily board
- **RS Score ranking bar**: Symbol relative strength horizontal bar (≥70 green / 50-70 teal / <50 red)
- **RS percentile + Beta**: each row also shows `rs_score_percentile` (P{n} next to RS Score — cross-sectional rank against the rest of the watchlist) and `beta_63d` (rolling beta vs SPY) in a dedicated column
- **Stage 2 check heatmap**: 7 symbols × 7 conditions matrix (met = green cell)
- **Risk / Reward**: Left (risk, red) · Right (reward, green) symmetric bar centered on Entry + 1:N ratio

---

### Macro — Sector Rotation + Global Indicators

![Macro](assets/images/screenshot-macro.png)

- **AI Overall Judgment banner**: RISK-ON / MIXED / RISK-OFF traffic light + AI interpretation text (Grok-generated, 30-min cache). Click banner to expand detailed interpretation.
- **Sector Rotation bar**: ITA · XLE · SMH · XLY · XHB 1-day returns ranked (relative strength at a glance)
- **6 Group cards** (each with 🟢🟡🔴 signal · ↗↘ direction + ⓘ popover):
  - **Volatility**: VIX · VIX9D · VVIX (fear gauge — <14 calm / 20 caution / >30 fear)
  - **Breadth**: SPY · RSP · MAGS · IWM (RSP weaker than SPY = large-cap concentration warning)
  - **Credit Stress**: HYG · JNK · LQD · IEF (HYG strong = Risk-On, weak = fear)
  - **Rates & Dollar**: DXY · TNX · TLT (strong dollar + rising rates = equity headwind)
  - **Commodities**: CL=F (crude oil) · GLD (gold) (crude = economic leading indicator, gold = safe-haven demand)
  - **USD/KRW (KRW=X)**: displayed in MarketStrip as `USD/KRW` with comma-thousands format (e.g. `1,380`). KRW=X yfinance ticker returns Korean Won per 1 USD.
  - **Sector ETFs**: SMH · XLE · XLY · XHB · ITA (track where money is flowing)
- 24 symbols: price · 1D change · market structure · ⏱ AI freshness badge

---

### Backtest — Historical Signal Validation

Simulates Stage2 signals from 2019 to present with strict anti-overfitting design.

| Design Principle | Implementation |
|-----------------|----------------|
| **No look-ahead bias** | T-1 signal → T-day entry (never same-day fill). Verified by TDD test. |
| **Survivorship bias disclosed** | Current watchlist only — disclosed in methodology banner |
| **In-sample / Out-of-sample split** | IS: ~2023 (training) / OOS: 2024~ (real validation). OOS > IS = no overfitting |
| **Monte Carlo** | 10,000 bootstrap resamples → probability of positive expectancy = 99.8% |
| **Slippage** | 0.05% included. Commission 0% (US broker standard). |
| **Risk-adjusted return** | Sharpe / Sortino ratios (`sharpe_ratio`/`sortino_ratio` in the API response), annualized by observed calendar span rather than an always-in-market assumption |

**Best configuration** (RS≥70 + SPY>EMA200 filter): 145 trades · Win rate 38.6% · Expectancy +0.460R · OOS +0.511R

**AMZN structural note**: 21% win rate across all parameter combinations — Stage2 pivot breakout is incompatible with AMZN's range-bound price structure. Clearly flagged in the per-symbol table.

---

### Alerts Bell (C4) — Earnings · Signals · Health

Topbar **bell** aggregates live, non-invented alerts:

| Type | Source | Severity |
|------|--------|----------|
| Earnings (absolute date) | Serve-time calendar; titles show `YYYY-MM-DD` | critical (same day) → high (next day) → medium/low by horizon |
| Open signals | `signal_log` PENDING / ACTIVE | high (ACTIVE) / medium (PENDING) |
| Model health | Track `UNDERPERFORMING` / `WATCH` | high / medium |
| Briefing integrity | Morning briefing `integrity_passed=false` | medium |

Click opens the relevant board (Deep Dive / Track / Briefing). Dismiss is local (Zustand persist). **No push vendor** — in-dashboard only. API: `GET /api/alerts`.

### AI source citations (P2+)

- Morning Briefing global issues: free-text `source_hint` → `source_urls` (outlet search + Google News, or direct URL / X profile). Notes disclose search-vs-permalink honesty.
- Sentiment / Deep Dive top news: `@handle` → `https://x.com/handle`; outlet names → search deep-links.
- Shared UI: `SourceCite` component. **Never invents article permalinks.**

### Signal Tracker — Live vs. Backtest Validation

The accountability board that makes SniperBoard unique among signal tools.

| Section | Content |
|---------|---------|
| **Scan methodology (C1)** | Stage2 threshold (≥5/7), closed sample **n**, entry window (5 bars), timeout (60 bars), US regular-session scan window (ET 09:30–16:00 ≈ KST 22:30–05:00, every 30m). Explicit note: no/new signals is methodology, not silent failure. |
| **Live vs Backtest table (C2)** | Side-by-side n / expectancy_r / win_rate / profit_factor / OOS expectancy with Δ. Honest gap when live n&lt;30 (LOW confidence). Baseline prefers cached `backtest_result.json` aggregate. |
| **Model Health banner** | ON_TRACK / WATCH / UNDERPERFORMING vs. +0.460R (or cache) baseline. Confidence: LOW (&lt;30 trades) → MEDIUM → HIGH (80+). |
| **KPI comparison** | Live win rate / expectancy / profit factor vs. backtest values. Delta highlighted. |
| **Cumulative R curve** | Live equity curve overlaid on backtest baseline (grey dashed). Same chart, same R scale. |
| **Current Pipeline** | PENDING signals (waiting for entry price) and ACTIVE trades (currently held). Entry/Stop/Target + R:R displayed. |
| **Regime breakdown** | Expectancy grouped by RISK_ON / MIXED / RISK_OFF — shows when the model works. |
| **Signal history table** | All logged signals with outcomes. Filter by WIN / LOSS / TIMEOUT / CANCELLED. |

Auto-logging: every time `/watchlist` refreshes, Stage2 ≥ 5 signals are automatically recorded. No manual input. Empty closed-log → null expectancy (not fabricated).

---

### Market Cap Board — TOP 15 by Market Cap

- **시총 TOP 15 (Market Cap Board)** — CAP20 대형주 풀에서 시가총액 기준 상위 15개 종목 실시간 랭킹. 스파크라인(30일 가격 추이) + 전일 대비 순위변동(↑/↓/NEW/—) + 52W 위치 막대 + 트렌드 방향 표시. Rail에서 Trophy 아이콘으로 접근.

---

### Sentiment — Social Sentiment Analysis

![Sentiment](assets/images/screenshot-sentiment.png)

- **Market-wide Sentiment gauge**: 5 levels from extreme fear to euphoric + composite_score (−2 ~ +2). ⓘ popover explains the composite score calculation.
- **Per-symbol sentiment cards**: sentiment score · ScoreBar visualization · trend · mention volume · bot suspicion · key reason · Setup Quality (A+~D) badge
- **Sentiment trend chart**: expands on card click with 7d/30d toggle — stock price line (left axis) + composite_score overlay (right axis, −2~+2)
- **Top News**: market-wide and per-symbol top news headline · summary · source
- **Social Sentiment explainer card** (always visible at bottom): 5 sections — data collection method · composite score range visualization · contrarian strategy principle · correct usage · caveats
- Social data is collected twice daily (05:30/22:30 KST) by an external cron job on Mac Mini
- Symbols not yet collected (e.g. new IPOs like SPCX) show a **"Sentiment data pending"** placeholder card until the next collection run includes them

---

## Core Features

### Signal System

#### 6 Intraday Signals

| Signal | Key Conditions | Action |
|--------|---------------|--------|
| **Sniper** | EMA21 within 0.4% + RSI 38~58 + volume 1.4x prior candle | Entry |
| **VCP** | 30-candle high breakout + 2x volume + ATR contracting 8 candles | Breakout entry |
| **Pullback** | 4.5~9% correction from 15-candle high + EMA support + MACD 3-candle rebound | Pullback entry |
| **StrongTrend** | Price>EMA21>EMA50 + EMA slope +0.15% + RSI 52~78 | Hold |
| **Overbought** | RSI≥76 + EMA21 deviation +3.2% + 4 of 5 candles bullish | Partial exit |
| **Downtrend** | Price<EMA21 + negative slope + volume surge + 8-candle low | Avoid |

#### Stage 2 Checklist (Minervini, Daily)

| Item | Threshold |
|------|-----------|
| Price > EMA21 > EMA50 > EMA200 | EMA alignment |
| EMA200 Rising | 20-day slope positive |
| Within 25% of 52w High | Near 52-week high |
| 30%+ Above 52w Low | Sufficient rebound from low |
| Recent Correction < 15% | Shallow pullback from 20-day high |
| RS Score ≥ 50 | 63-day return outperforming SPY (adjusted prices) |
| Volume Contracting | 5-day avg < 20-day avg |

**Scoring**: 6~7 = consider entry / 4~5 = watch / ≤3 = avoid

#### Conviction Composite Score

Weighted average of Stage 2 score (40%) + Social Sentiment (30%) + Risk Regime (30%), scaled 0~100. Displayed via ConvictionBadge across all boards:
- **65+ (bull)**: Strong entry signal
- **50~64 (teal)**: Consider entry
- **35~49 (warn)**: Watch
- **< 35 (bear)**: Avoid

#### Risk Regime

5 factors (Trend · Breadth · Credit · Volatility · Momentum), each scored 0~20, summed 0~100:

| Grade | Score | Meaning |
|-------|-------|---------|
| RISK_ON | 80~100 | Trend-following strategies effective |
| CONSTRUCTIVE | 60~79 | Selective entry possible |
| MIXED | 40~59 | Reduce position size |
| DEFENSIVE | 20~39 | Increase cash allocation |
| RISK_OFF | 0~19 | Avoid new buys |

#### R:R Calculator / Entry Plan status

**System plan (unchanged pivot math):**
```
Entry   = 20-day high × 1.005          (pivot breakout basis)
Stop    = Entry − 2 × ATR(14)
Target  = Entry + 3 × (Entry − Stop)   → R:R = 1:3
Qty     = (Account × Risk%) ÷ (Entry − Stop)   # UI shows size only when Setup Ready
```

**Setup status** (client helper `frontend/lib/entryPlan.ts`, shared by DeepDive + Daily):

| Status | Meaning |
|--------|---------|
| **Setup Ready** | Stage2 ≥ 5 and price within ~5% of Entry (or already above) — pivot plan actionable on breakout |
| **Watch** | Mid-distance or partial Stage2 — wait, not an active buy cue |
| **Invalid · Avoid** | Far below Entry (>15% of Entry) and/or weak Stage2 — not a buy signal; levels informational |

**Distance to Entry** = `(Entry − price) / price × 100` (positive = still below Entry).  
**Market entry now** (secondary, dashed box) uses current price ± 2×ATR / 1:3 — labeled reference-only, never replaces the system pivot plan.

### AI Pipeline

Mac Mini cron generates external data twice daily, pushes to GitHub, and the backend serves it with a 30–60 minute cache.

```
05:30/22:30 KST: collect_sentiment.py → GitHub latest.json (social sentiment, TIER1 individual + TIER2 batch)
06:00/22:00 KST: collect_brief.py
    ├─ SniperBoard API (/regime, /daily, /watchlist)
    ├─ Social sentiment data
    └─ Grok/Hermes → market narrative + per-symbol Brief → GitHub brief/latest.json
06:15/22:15 KST: collect_macro_insight.py → GitHub macro/latest.json
06:30 KST (once/day): collect_earnings.py → GitHub earnings/latest.json
06:45 KST (once/day): collect_morning_briefing.py (Stage-1: mechanical RSS evidence + hermes web → 1–3 issues; Stage-2: table-bound brief; B2 integrity) → GitHub briefing/latest.json
```

A health monitor (`market-sentiment-data/monitor/health_check.py`) runs every 2 hours via cron and sends a macOS native notification if any issue is detected (data staleness, Docker container down, API unresponsive, etc.).

Each response includes `meta: {fetched_at, age_minutes, source}` — displayed as ⏱ freshness badges in the UI.

**Earnings / briefing consistency:** Collectors may freeze relative phrases ("3일 후", "in 2 days") into AI text. SniperBoard recomputes `days_until` from absolute `earnings_date` in **US/Eastern** on every `/api/earnings` and `/api/morning-briefing` serve **for sort/tier only**, rewrites free text to **absolute YYYY-MM-DD** (never re-emits relative day copy), and for morning email drops free-text earnings alerts when the structured calendar is present (plus cross-section dedupe of restated bullets).

**Thin history (SPCX etc.):** Watchlist returns `data_status=insufficient_history` with bar counts instead of a fake Stage2 0/7. Overview Entry Radar, Watchlist table/cards, DeepDive, and Daily boards show a clear "limited data / Stage2 pending" state.

**Reliability P1 (2026-07-15):** `/api/daily` returns **404** (not 500) when history is too short for Stage2/EMA200 (e.g. recent IPO like SPCX). Watchlist stubs thin names with price-only rows. Serve-time mood coherence: `optimistic`/`euphoric` auto-downgraded when the same analysis reports ≤−3% session move. Signal outcome refresh runs on backend startup; `backend/data` is volume-mounted for persistent `signal_log.db`.

**Phase A reliability defenses (2026-07-15):**
- **A1** `scripts/deploy_verify_backend.sh` + `.github/workflows/backend-image.yml` — rebuild/verify backend image so code≠screen cannot silently return.
- **A2** Brief waits for same-slot sentiment (`load_sentiment_for_slot`); consumer annotates `slot_mismatch`.
- **A3** sentiment/brief/earnings/morning-briefing serve **last-good** on fetch failure with `meta.stale` / `from_cache`.
- **A4** Health monitor `SNIPERBOARD_SIGNAL_DB` defaults to compose volume path.
- **A5** Shared `frontend/app/earningsFormat.ts` for absolute date + D-n on Overview/Daily. (DeepDive renders `earnings_date` directly, not yet wired to this helper.)

**Phase B interpretation quality (2026-07-15):**
- **B1/B2** Mechanical briefing integrity (`briefing_verify`) on serve + MSD `verify_briefing` / `phase_b_integrity`: B1 relative day, mood vs drop, price binding; **B2** false-catalyst (headline must not pin a ticker move to a global theme that marks the ticker `unaffected` when post-market/earnings evidence exists), theme-recurrence/staleness vs history, day-window fitness for morning-brief framing.
- **B2** Global issue cards: confidence tier + clickable `source_urls` / URL-shaped `source_hint`.
- **B3** Earnings `estimate_as_of` / `estimate_provider` (null-safe UI).
- **B4** `GET /api/divergence` + Sentiment board list (not used in Conviction).
- **B5** Morning email Digest mode: `EMAIL_DIGEST=1` or `render_html(..., digest=True)`.

---

## API Endpoints

Base URL: `http://localhost:4000/api` (via Next.js proxy) or `http://localhost:5001/api` (direct to backend)

| Path | Description |
|------|-------------|
| `GET /ohlcv?symbol=&tf=` | Intraday OHLCV + 6 signal boolean arrays + EMA21/50/RSI/ATR |
| `GET /latest-signal?symbol=&tf=` | Latest candle signal summary |
| `GET /daily?symbol=` | 252-candle daily data + full Stage2 analysis (adjusted-price based for long-term indicators) |
| `GET /macro` | 24 macro symbol prices · change rates · indicators |
| `GET /watchlist` | Watchlist Stage2 scores descending + Conviction Score |
| `GET /regime` | Risk Regime 5-factor composite score |
| `GET /distribution-days` | SPY·QQQ Distribution Day count |
| `GET /prepost?symbol=` | Pre/after-market and overnight price · change % · market_state (overnight only from the current session) |
| `GET /sentiment` | Social sentiment data + `meta` |
| `GET /sentiment/history?symbol=&days=` | N-day sentiment points array (days: 1~30, 5-min TTL) |
| `GET /brief` | AI Daily Brief + `meta` |
| `GET /earnings` | Earnings Intelligence + `meta` |
| `GET /backtest/result` | Cached backtest results (config + aggregate + IS/OOS + Monte Carlo + per-symbol) |
| `POST /backtest/run` | Run backtest (sync, ~1min). Params: `rs_threshold`, `use_spy_filter`, `threshold` |
| `POST /backtest/sweep` | Run 8 parameter combinations and compare results |
| `GET /signal-log` | Live signal log (auto-logged from watchlist). Params: `symbol`, `limit` |
| `GET /signal-log/stats` | Live performance stats vs. backtest baseline. Includes model health + regime breakdown |
| `POST /signal-log/refresh` | Resolve PENDING/ACTIVE signals against latest prices (background task) |

Full response schemas: see `backend/api/schemas.py`

---

## MCP Server

SniperBoard ships a stdio [MCP](https://modelcontextprotocol.io) server
(`mcp_server/`) that exposes all 40 `/api/*` endpoints as tools, so
MCP-capable clients — Claude Desktop, Claude Code, and future clients like
Grok once they support MCP — can query and operate SniperBoard directly:
full watchlist/signal/macro/sentiment/briefing scans, plus mutating actions
like running a backtest or refreshing the signal log. It's a thin HTTP
passthrough to the running backend — no business logic lives in the MCP
server itself. See `mcp_server/README.md` for setup and client
registration.

---

## Tech Stack

### Frontend

| Technology | Version | Purpose |
|-----------|---------|---------|
| Next.js | 16.2 | React framework (App Router) |
| React | 19.2 | UI |
| TypeScript | 5.x | Type safety |
| Tailwind CSS | 4.x | Styling |
| lightweight-charts | 4.2 | Candlestick charts |
| TanStack Query | 5.x | Server state management · caching · polling |
| Zustand | 5.x | Client global state (localStorage persistence) |

### Backend

| Technology | Purpose |
|-----------|---------|
| FastAPI | REST API server |
| pandas / numpy | Signal · indicator · pattern calculation |
| yfinance | OHLCV data (15-min delayed, free) |
| uvicorn | ASGI server |
| pytest | Testing |

---

## Local Development

```bash
# Backend (port 8000)
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000

# Frontend (port 3000)
cd frontend
npm install
BACKEND_URL=http://localhost:8000 npm run dev
```

---

## Notes

- yfinance is a free API intended for development and testing (15-minute delayed data). For production, a paid data source is recommended.
- For split-adjusted symbols (e.g., NVDA), long-term indicators (52w high/low, RS Score, EMA200 slope) are calculated using adjusted prices (adj_close) for accuracy. Short-term signals and the Gaussian Channel use raw prices as-is.
- Trading signals and analysis are for **reference only**. Users are solely responsible for any investment losses.
- Risk Regime and Distribution Days are **lagging indicators** — they diagnose market conditions, not generate buy/sell signals.
- Intraday data is not updated outside US market hours (ET 09:30~16:00).
- CORS currently allows all origins for development (`allow_origins=["*"]`).

---

## License

MIT © pjhwa
