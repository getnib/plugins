---
name: forecast-failure-lessons
description: Generalized 8-class prediction-market failure taxonomy and deterministic guard rules compiled from empirical out-of-sample postmortems.
---

# Forecast Failure Lessons (Generalized Taxonomy)

Apply these eight guard rules whenever evaluating blind forecasts or screening for market traps in Stage 2 (`TRAP_VETO`).

## 1. Failure Taxonomy & Guard Rules

| Failure Code | Typical Pattern | Guard Rule |
|---|---|---|
| `overconfident_move` | Large probability divergence (>10c from market) backed only by qualitative narrative or secondary articles. | Require verified settlement-source arithmetic and strict agreement across independent models before diverging strongly from liquid market odds. |
| `weather_tail` | Fading smooth weather temperature/precipitation strike ladders using single point MOS/NWS forecasts or mid-day METAR prints. | Hold at market whenever official post-midnight Daily Climate Report (`CLI`) final prints are absent or hours remain before rollover. |
| `stale_anchor` | Anchoring on prior-day, weekend, or static baseline averages against shifting live multi-strike API ladders. | Verify whether intraday/latest official series prints confirm a genuine shift vs delayed reporting; treat "market is slow" narratives as suspicious unless proven by timestamped data. |
| `proxy_spike` | Extrapolating a historically steady spread between a daily proxy (index, wholesale price, regional gauge) and a slower weekly settlement survey during volatility spikes. | Discount constant-spread assumptions whenever recent moves exceed normal daily sigma; shrink toward market unless the exact settlement print itself has updated. |
| `unverified_count` | Estimating cumulative event counts, social posts, transit transits, or token totals by memory or a different dashboard chart than contract rules specify. | Check that the source URL, metric definition, timezone cutoff, and aggregation window in evidence match the contract resolution rule verbatim; veto otherwise. |
| `threshold_revision` | Treating initial macro/statistical releases (CPI, payrolls, claims, benchmark shares) sitting within +/-0.1 units of strike as locked without revision/rounding risk. | Model reporting revisions, rounding rules, and methodological restatements explicitly before taking extreme positions near a knife-edge threshold. |
| `fee_drag` | Chasing 0.80 to 0.97 favorites or small +/-1c opinions against wide spreads where exchange taker or maker fees exceed expected value. | Require expected edge strictly greater than exact fee + half-spread; prefer holding when `|p_model - p_market|` does not clear hurdle costs. |
| `single_actor_timing` | Overweighting early quiet intervals before a deadline on discretionary single-person or committee decisions (posts, announcements, vetoes, releases). | Treat absence of action early in the horizon as weak evidence unless a pre-announced external schedule or hard lock exists. |

## 2. Core Calibration Principles

1. **Quant structure precedes opinion:** Never shift away from a liquid market midpoint on qualitative reasoning alone. Stage 0 requires either a verified `full` / `CLI_LOCKED` settlement print or an active quantitative series delta / barrier distribution.
2. **Respect what the market already prices:** If a Stage 1 rationale explicitly speculates that "traders may have live tracker data" or "official feed could differ," treat that caveat as evidence for `TRAP_VETO: yes`.
3. **Separate generation from vetting:** Stage 1 models estimate `P_BLIND` strictly without seeing `p_market`, `bid`, or `ask`. Stage 2 inspects `p_market` solely to emit a binary `TRAP_VETO: yes|no` audit, eliminating both anchor paralysis and arbitrary blend tweaking.
4. **Match exact contract semantics:** Verify timezone (EST vs UTC vs Local Standard Time), "greater than" vs "at least" inequalities, closing vs touching barriers, and weekend/holiday publication schedules before confirming non-zero weight.
