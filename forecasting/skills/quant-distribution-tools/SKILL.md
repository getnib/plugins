---
name: quant-distribution-tools
description: Python formulas for empirical step/drift (3d-vs-10d accel, DOW), lognormal/Student-t barriers, and daily climate CLI guard in Stage 1.
---
# Quantitative Distribution Tools (Stage 1)

When `./evidence.txt` has numerical series or spot/strike data, run a short `python3` script via `bash` instead of eyeballing. Use at most 2 shell commands, then emit the forecast.

## 1. Empirical Step / Drift (Fuel, Throughput, Grid, Rates, AI Share, Polls)
- Parse dated values `(date, val)` strictly `<= as_of` in order. Compute `deltas = [(v[i]-v[i-1])/gap_days]` (`1 <= gap_days <= 3`). Require `N >= 3` for `DIST_METHOD: empirical_step`:
```python
import math, statistics as st
n = len(deltas)
mu_d = sum(deltas) / n
mu_3d = sum(deltas[-3:]) / min(3, n)
mu_10d = sum(deltas[-10:]) / min(10, n)
accel_3v10 = mu_3d - mu_10d
sd_d = st.stdev(deltas) if n >= 2 else 0.0
mu_proj = latest + mu_d * h_days
sd_proj = max(1e-9, sd_d * math.sqrt(h_days * (1.0 + 1.0 / n)))
z_gt = (mu_proj - strike) / sd_proj  # flip sign for < strikes
```
- `TREND_ACCEL`: report `mu_3d`, `mu_10d`, `accel_3v10`; do not extrapolate a flat 10d mean during a sharp 3d move.
- `DOW_CHECK`: compare weekday vs weekend/holiday means from ISO dates.
- Exclude an incomplete current UTC day when settling on full-day totals or midnight-UTC averages.
- `SETTLEMENT_VERIFIED`: `full` (exact target print verbatim in `./evidence.txt`), `partial` (prior days/intraday/proxy only), `no` (triggers automatic hold).

## 2. Lognormal & Student-t Barriers (FX, Equities, Commodities, Crypto)
- Use `S0`, strike `K`, `rem_hours > 0`, and realized daily log-return vol (or defaults: `0.08` FX, `0.15` equities/rates, `0.20` metals/energy, `0.60` crypto):
```python
import math
T = max(1e-6, rem_hours / 8760.0)
sig_t = sigma_ann * math.sqrt(T)
d2 = (math.log(S0 / K) - 0.5 * sig_t * sig_t) / sig_t
p_norm = 0.5 * (1.0 + math.erf(d2 / math.sqrt(2.0)))
# Integrate Student-t (df=5) CDF over [0, |d2|] via Simpson rule -> p_t5
```
- Report `p_norm`, `p_t5`, and blend `0.5 * (p_norm + p_t5)`; verify touch vs close semantics in rules.

## 3. Daily Climate Report (`CLI`) Guard (Weather)
- Daily high/low/precip markets settle on official post-midnight **CLI** (local standard time), not METAR/ASOS or midday observations.
- Emit `CLI_LOCKED: no` (enforces hold `w = 0.0`) whenever only forecasts, preliminary highs, or `VALID TODAY AS OF` exist with `rem_hours > 2.0`.
- Emit `CLI_LOCKED: yes` ONLY with verbatim target-date `CLI` FINAL (no `PRELIMINARY`) or mathematically locked bound.
