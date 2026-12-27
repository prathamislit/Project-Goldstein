# GRPS validation decision — 2026-12-27

**Decision: measurement validity and economic association are not jointly established.**

The economic estimates below test association only. Independent threat labels and country GPR data were unavailable locally. The event review queue awaits blinded review. No missing labels were invented.

## Frozen measure

0% instability, 56.6212% volatility premium, 43.3788% VIX. These fitted weights came from a 21-day ETF volatility objective, not independent threat labels. Feature file: 2016-02-22–2026-12-24, 32,736 post-warmup rows, 12 regions. SHA-256 hashes and caveats: `freeze_manifest.json`. These are reconstructed lagged features, **not exact archived production scores**. Production scores enter only the descriptive region audit.

## Independent measurement

No independent labels or country GPR series were present. Sensitivity, specificity, inter-reviewer agreement, event misses, false alarms, and GPR convergence **cannot be estimated**. `event_review_queue.csv` lists high score spikes for human review. The daily cross-region dispersion is in `regional_dispersion.csv`; dispersion alone cannot establish specificity.

## Economic associations

Outcome: future 21-trading-day ETF realized volatility (annualized). Estimates per one sample SD of signal, controlling for past 21-day ETF volatility, VIX component, region, and year. Confidence intervals cluster by date. This is observational. ETF volatility feeds the GRPS premium, so persistence can create associations.

- Reconstructed GRPS: -0.0095 [-0.0129, -0.0061], p=6.12e-08.
- Instability alone: -0.0028 [-0.0041, -0.0015], p=2.43e-05.

Four horizons and three periods appear in `economic_associations.csv`. The 1-day windows overlap across regions; dates are clustered. Coefficients are descriptive associations, not causal effects. The fitted weights were trained on related ETF outcomes before this audit. This reuse is not independent economic validation. Production weights remain unchanged.

## Required remaining work

1. Obtain timestamped independent event labels from authorized sources. Blind two reviewers to GRPS. Measure agreement, misses, and false alarms.
2. Download the authors’ country GPR series. Prespecify country–region mapping. Compare matched and unaffected regions by month.
3. Audit source coverage and publication times. Repeat after adding independent labels and negative controls.

Interpret the coefficients using their reported signs and intervals. Period results vary. No coefficient substitutes for measurement validity.

## Held-out forecasting comparison

| Window | Fitted MAE | Earlier 40/40/20 MAE | Past-volatility MAE | 95% block-bootstrap fitted gain interval |
|---:|---:|---:|---:|---:|
| 1 day | 0.1472 | 0.1479 | 0.1586 | −0.0011 to 0.0025 |
| 5 days | 0.1097 | 0.1129 | **0.0952** | 0.0010 to 0.0059 |
| 10 days | 0.1018 | 0.1050 | **0.0842** | 0.0010 to 0.0059 |
| 21 days | 0.0960 | 0.0996 | **0.0797** | 0.0011 to 0.0062 |

Source: local `outputs/weight_training/summary.json`, generated December 27, 2026. Lower MAE is better. These horizons share underlying observations. Earlier weights are shown only as an historical baseline. The independent measurement study is unfinished.

## Interpretation and utility

The 21-day objective set the regional event term to zero. A score built from
these weights is mainly an ETF volatility and global VIX indicator. It cannot
establish that a Middle East score detects Middle East threats, for example.
Cross-region score differences can reflect ETF proxies rather than threats.

The adjusted association is negative in the full sample. Within 2020–2022,
the 21-day interval includes zero (estimate −0.0010, interval −0.0071 to
0.0051). The pooled coefficient therefore should not be described as a stable
positive risk effect. A lower volatility forecast error would also not prove
that geopolitical events were measured accurately.

The provisional score may help display market stress beside geopolitical
events and prioritize cases for human review. It is not currently justified as
an independent geopolitical risk index, an event detector, a trading signal,
or a causal measure. To establish the stated purpose, compare blinded regional
event labels and Caldara–Iacoviello country series, then repeat economic tests
with clear publication times and unaffected-region controls.
