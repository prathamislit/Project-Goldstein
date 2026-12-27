# Project Goldstein

### Geopolitical Risk Measurement Research

**Statement of purpose:** Goldstein's sole research purpose is to establish
evidence of measurement validity and economic association for its regional
geopolitical risk measure. See [PURPOSE.md](PURPOSE.md) for the validation
standard. Forecasting experiments are diagnostic, not the research objective.

Project Goldstein converts geopolitical event flow into a daily market-calibrated risk score: the **Geopolitical Risk Premium Score (GRPS)**.

GRPS is a 0–100 score across 12 strategic regions. It measures geopolitical volatility pressure, not market direction.

---

## What it does

Most geopolitical risk tools produce qualitative assessments: country ratings, analyst commentary, or narrative indexes.

Project Goldstein takes a different approach.

It combines geopolitical event data, market proxy behavior, realized volatility, and VIX regime context into one daily score per region.

The core idea is simple:

Geopolitical risk usually does not predict price direction. It affects uncertainty, hedging demand, and volatility.

GRPS is built to measure that variance pressure.

---

## How GRPS works

The production score has three components. Weights were fitted for a 21-day ETF volatility objective, not independent geopolitical measurement:

* **Instability Index — 0%**
  Percentile rank of regional Goldstein hostility over a trailing window. Currently recorded but contributes zero to GRPS.

* **Volatility Premium — 56.6212%**
  Realized volatility of the linked ETF proxy, scaled by a lagged geopolitical-market gate.

* **VIX Component — 43.3788%**
  VIX z-score adjustment, suppressed when broad macro fear is disconnected from regional event flow.

GRPS outputs three regimes:

| Regime   | Score Range |
| -------- | ----------: |
| STABLE   |        0–33 |
| ELEVATED |       33–66 |
| CRITICAL |      66–100 |

This is a provisional market-weighted research score. It does not currently demonstrate regional geopolitical threat detection. Thresholds remain provisional after the weight change. It does not predict direction.

---

## December 2026 fitted-weight update

The constrained 21-day fit yielded **0% instability, 56.6212% realized-volatility premium, 43.3788% VIX**. Training used 12 regions, GDELT 2.0 and linked ETF/VIX histories through December 24, 2026. The first 252 trading days per region were excluded. Expanding 504-day training windows preceded 126-day held-out tests, with a 21-day embargo. Weights were optimized against future ETF realized volatility.

The fitted model's 21-day held-out MAE was 0.0960. Historical 40/40/20 scored 0.0996. Past realized volatility alone scored **0.0797**; lower is better. The fitted score therefore did not beat that simple baseline. A post-fit association regression estimated **−0.0095** annualized volatility per one standard deviation of fitted score (95% interval −0.0129 to −0.0061), adjusting for past ETF volatility, VIX, region, and year. Reusing a related ETF outcome does not provide independent validation.

**What this proves:** the optimizer preferred market components under its selected loss. It does not prove geopolitical threat measurement, causality, or positive volatility association. The new zero event weight makes independent measurement checks especially important. Blinded event labels and country GPR comparisons remain unavailable in this run. Archived daily scores were recalculated locally through September 17, 2026; the production dashboard is not current beyond that date until a fresh pipeline run. See `validate_grps_fitted.py` and `outputs/validation_fitted_weights_2026_12_27/REPORT.md` locally.

## Validation Status

Earlier GARCH-X coefficient claims have been removed.

The prior gamma estimates were based on an invalid model specification and should not be treated as validated results.

Current validation includes exploratory market-response diagnostics:

* threshold-crossing event studies
* forward realized-volatility response
* Spearman information coefficient
* region-level significance testing
* warm-up exclusion
* QC-gated backfills

The full 12-region framework is implemented. Verify output freshness before
describing a dashboard instance as live.

Validation remains ongoing across regions and horizons.
Measurement validity and economic association require additional independent
checks described in [PURPOSE.md](PURPOSE.md). Forecast improvement alone cannot
establish either claim.

---

## Active Regions

| Region                | ETF Proxy | Rationale                        |
| --------------------- | --------: | -------------------------------- |
| Middle East           |       XLE | Energy-sector exposure           |
| Eastern Europe        |       XME | Metals and mining shock channel  |
| Taiwan Strait         |      SOXX | Semiconductor supply-chain risk  |
| Strait of Hormuz      |       USO | Oil chokepoint exposure          |
| South China Sea       |       EWH | Hong Kong equity-market proxy    |
| Korean Peninsula      |       EWJ | Japan-market escalation proxy    |
| Panama Canal          |       IYT | Transport and shipping exposure  |
| Red Sea / Suez        |       IYT | Logistics and rerouting exposure |
| India-Pakistan        |      INDA | India equity-market risk proxy   |
| Sahel / West Africa   |       GDX | Gold and resource exposure       |
| Venezuela / Caribbean |       ILF | Latin America risk proxy         |
| Russia / Arctic       |       XOP | Oil and gas exposure             |

---

## Architecture

```text
preflight.py            → environment and dependency checks
gdelt_fetcher.py        → GDELT BigQuery event extraction
market_data.py          → ETF, benchmark, and VIX prices
preprocessor.py         → merged datasets and rolling features
scorer.py               → GRPS score computation
garch_model.py          → realized-volatility premium component
acled_fetcher.py        → optional ACLED ground-truth anchor
data_quality.py         → QC checks and data assertions
backtest.py             → threshold-crossing validation
generate_insights.py    → HTML intelligence brief
merge_reports.py        → combined report dashboard
Dashboard.py            → local Plotly Dash dashboard
config.py               → region definitions and parameters
Run_All_regions.sh      → full 12-region pipeline runner
```

---

## Setup

```bash
git clone https://github.com/prathamislit/Project-Goldstein
cd Project-Goldstein

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
cp .env.example .env
```

Fill in:

```bash
GCP_PROJECT_ID=
GOOGLE_APPLICATION_CREDENTIALS=
GOLDSTEIN_USERS=reader:use-a-unique-long-random-access-key
GOLDSTEIN_SECRET=use-at-least-32-random-characters
```

The dashboard deliberately refuses to start without both dashboard access
settings. Set `GOLDSTEIN_COOKIE_SECURE=false` only for localhost HTTP
development; public deployment requires HTTPS and `GOLDSTEIN_COOKIE_SECURE=true`.

Requirements:

* Python 3.11+
* Google Cloud project
* BigQuery API enabled
* service-account JSON key

Optional ACLED integration:

```bash
ACLED_API_KEY=
ACLED_EMAIL=
```

---

## Running

Run preflight:

```bash
python3 preflight.py
```

Run full backfill:

```bash
bash Run_All_regions.sh
```

Run incremental update:

```bash
bash Run_All_regions.sh --incremental
```

Run dashboard:

```bash
python3 Dashboard.py
```

Open:

```text
http://localhost:8050
```

## Fit and monitor GRPS weights

The separate weight lab archives GDELT 1.0 from 1979, then downloads
GDELT 2.0 history from February 19, 2015,
fetches ETF/VIX prices, excludes 252 warm-up trading days per region, then
fits nonnegative weights summing to one. It tests future realized volatility
at 1, 5, 10, and 21 trading days. Expanding 504-day training windows use
126-day held-out tests, with an embargo equal to each target horizon.
Comparisons include the historical 40/40/20 baseline and past realized volatility.
Calendar-block bootstrap simulations estimate uncertainty in MAE improvement.
The fitted 21-day weights were adopted in production on December 27, 2026.

```bash
venv/bin/python download_gdelt_history.py --version 2
venv/bin/python train_goldstein_weights.py --execute
# Open http://127.0.0.1:8051 during the run.
```

For a separate unbilled Sandbox project with existing user ADC credentials:

```bash
venv/bin/python train_goldstein_weights.py --execute --project goldstein-sandbox --max-billed-gib 30
```

The downloader checks its estimated scan and verifies that Cloud Billing is
disabled before submitting a query. A billing-enabled or unverifiable project
stops before execution. The default cap is 10 GiB per query; raise it only
after inspecting the dry-run estimate. Sandbox monthly quotas are enforced by
Google, but this script cannot read remaining monthly quota.

Recalculate from existing downloads with `--offline`. Use `--dashboard-only`
to inspect saved progress. Use `--skip-v1` to skip the separate 1979–2015
archive; it is not joined to the 2.0 training dataset. Results
and dashboard snapshots are in `outputs/weight_training/`.

Reassess the held-out predictions without network access:

```bash
venv/bin/python monte_carlo_goldstein.py --draws 10000
```

This resamples 21-day calendar blocks, preserving shared regional shocks.
It compares learned weights with the historical 40/40/20 baseline and past realized volatility.
The HTML chart and JSON summary are saved beside the predictions.

Compare the original three weights with past-volatility replacement:

```bash
venv/bin/python compare_weight_methods.py
```

This reads the saved features without downloading data. Its separate
`outputs/weight_experiments/` directory contains eight interactive reports.
Each horizon and model shows walk-forward errors, block-bootstrap refits,
leave-one-region/year-out results, circular-shift permutation tests, optimizer
starts, and a Sobol loss surface. The replacement is today's 21-day realized
volatility percentile within its trailing 252 trading days. Both models use
identical held-out dates and regions.

## Docker

The Docker services separate data refresh from dashboard serving:

```bash
docker compose build
docker compose up -d dashboard
docker compose run --rm pipeline
```

The dashboard binds to `127.0.0.1:8050` only. Use a TLS reverse proxy before
exposing it publicly. The container build requires the proprietary
`scorer.py` and `garch_model.py` files in the build context; a public clone
containing only the stub files cannot run the private scoring engine.

## Privacy, data use, and policy pages

The authenticated dashboard includes dedicated routes for:

* `/privacy` — privacy, data use, source handling, security, and retention
* `/terms` — terms of use, research limitations, and conflicts
* `/policies` — the complete versioned research-policy baseline, including
  methodology, licensing, backtests, corrections, and public-release gaps

The current private build processes configured public GDELT event records,
Yahoo Finance market observations retrieved through `yfinance`, local score
files, and operational logs. Optional ACLED data is used only when separately
configured. It does not request brokerage accounts, email, contacts, location,
advertising identifiers, or payment information, and it includes no analytics
or advertising trackers.

Credentials and signing secrets are deployment configuration, not application
data: keep `.env`, Google service-account material, dashboard access keys, and
optional provider credentials outside source control. The login session uses a
signed, HttpOnly, SameSite=Strict cookie with an eight-hour lifetime. Use the
Secure cookie setting with HTTPS. Browser responses are non-cacheable and the
UI does not load remote font stylesheets.

These pages accurately describe the private authenticated build; they are not
public-distribution approval. Public release still requires a named legal
operator and privacy contact, jurisdiction and governing-law decisions,
provider permissions, defined retention/deletion and incident-response
procedures, and counsel review.

Generate combined report:

```bash
python3 generate_insights.py
python3 backtest.py --html
python3 merge_reports.py
```

Output:

```text
outputs/goldstein_combined.html
```

---

## Output

Daily regional score files:

```text
outputs/daily_scores_{region}.csv
```

Example schema:

```text
date, GRPS, GRPS_label, goldstein_wavg, VIX_zscore,
component_instability, component_vol_premium, component_vix, is_warmup
```

Run health:

```text
logs/health_status.txt
logs/pipeline_run_log.jsonl
```

---

## What this is not

Project Goldstein is not a news aggregator.

It is not a qualitative country-risk score.

It does not predict wars, crises, or market direction.

It measures whether geopolitical event flow is translating into abnormal volatility pressure in linked financial instruments.

---

## Disclaimer

GRPS is informational research data only.

It is not investment advice, a trading recommendation, or a solicitation to buy or sell securities.
