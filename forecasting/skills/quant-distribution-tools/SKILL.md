---
name: quant-distribution-tools
description: Quantitative Python distribution formulas (empirical step and drift with 3d-vs-10d trend acceleration and day-of-week seasonality, lognormal and Student-t FX/equity/commodity/crypto barriers, and daily climate CLI partial-day hard guard) for Stage 1 forecasting scripts.
---

# Quantitative Distribution Tools (Stage 1 Python Mandate)

Whenever `./evidence.txt` contains numerical series or spot/strike readings, run a short `python3` script inside `.` via `bash` instead of eyeballing sigma multiples or daily moves. Limit exploration to at most 2 concise shell commands, then emit your forecast immediately.

## 1. Empirical Step / Drift Distribution (Fuel, Throughput, Grid Load, Rates, AI Share, Polls)

- Extract all dated numerical readings `(date, val)` from `./evidence.txt` strictly up to `as_of` in chronological order.
- Compute consecutive daily normalized changes `deltas = [(v[i] - v[i-1]) / gap_days]` (`1 <= gap_days <= 3`). Require `N >= 3` steps before emitting `DIST_METHOD: empirical_step`:
  ```python
  import math
  import statistics as st

  n = len(deltas)
  mu_d = sum(deltas) / n
  mu_3d = sum(deltas[-3:]) / min(3, n)
  mu_10d = sum(deltas[-10:]) / min(10, n)
  accel_3v10 = mu_3d - mu_10d  # mandatory 3d-vs-10d trend-acceleration check
  sd_d = st.stdev(deltas) if n >= 2 else 0.0
  mu_proj = latest + mu_d * h_days
  sd_proj = max(1e-9, sd_d * math.sqrt(h_days * (1.0 + 1.0 / n)))
  z_gt = (mu_proj - strike) / sd_proj  # flip sign for less-than strikes
  ```
- **Trend-Acceleration Check (`TREND_ACCEL`):** Report `mu_3d`, `mu_10d`, and `accel = mu_3d - mu_10d`. Never extrapolate a slow 10-day stationary average when the most recent 3 days accelerated sharply in one direction.
- **Day-of-Week Seasonality (`DOW_CHECK`):** Parse ISO dates to compare weekday vs weekend/holiday averages (critical for power load, TSA throughput, gas/diesel cadence, and weekly AI gateway share).
- **Incomplete Intraday Caution:** Exclude an incomplete current UTC day from daily series computations if the settlement metric measures full-day totals or midnight-UTC averages.
- **3-Tier `SETTLEMENT_VERIFIED` (`full|partial|no`):**
  - `full`: the exact official settlement print for the target settlement date/window appears verbatim in `./evidence.txt`.
  - `partial`: only prior days, intraday snapshots, or proxy forecasts from the named settlement source are present; the final target print is not yet published.
  - `no`: no verified settlement source series or official reading is available (triggers automatic hold in downstream pooling).

## 2. Lognormal & Student-t Barrier Formula (FX, Equity Index, Commodities, Crypto)

- Extract underlying spot `S0`, strike bounds (`floor` / `cap`), remaining horizon `rem_hours > 0`, and annualized volatility `sigma_ann` (from recent realized daily log-returns or conservative defaults: `0.08` FX, `0.15` equities/rates, `0.20` precious metals/energy, `0.60` crypto):
  ```python
  import math

  T = max(1e-6, rem_hours / 8760.0)
  sig_t = sigma_ann * math.sqrt(T)
  d2 = (math.log(S0 / K) - 0.5 * sig_t * sig_t) / sig_t
  p_norm = 0.5 * (1.0 + math.erf(d2 / math.sqrt(2.0)))
  # Also integrate fat-tailed Student-t (df=5) CDF numerically over [0, |d2|] via Simpson rule
  ```
- Report both `p_norm` and fat-tailed `p_t5`, using the blended estimate `0.5 * (p_norm + p_t5)` as the quantitative anchor while checking touch-barrier vs close-price contract semantics in the market rules.

## 3. Daily Climate Report (`CLI`) Partial-Day Guard (Weather)

- Verify exact contract resolution rules: daily station high/low temperature and precipitation markets normally settle strictly on the official post-midnight **Daily Climate Report (`CLI`)** in local standard time, not mid-day METAR/ASOS prints or preliminary hourly observations.
- **HARD GUARD (`CLI_LOCKED: no`):** If `./evidence.txt` shows only weather forecasts, preliminary midday highs, or `VALID TODAY AS OF` bulletins with hours remaining before post-midnight CLI rollover (`rem_hours > 2.0`), you MUST output `CLI_LOCKED: no`. Downstream Bayesian pooling automatically enforces an exact market hold (`w = 0.0`).
- Set `CLI_LOCKED: yes` ONLY when the official post-midnight target-date `CLI` FINAL summary is verified verbatim in `./evidence.txt` (without `PRELIMINARY` qualifiers) or the discrete target bound is already mathematically locked.
