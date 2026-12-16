---
name: forecast-failure-lessons
description: Eight prediction-market failure modes and deterministic TRAP_VETO guard rules for blind forecasting.
---
# Forecast Failure Lessons

Apply these guards in Stage 1 (`P_BLIND`) and Stage 2 (`TRAP_VETO: yes|no`):

| Code | Trap | Guard |
|---|---|---|
| `overconfident_move` | >10c divergence from liquid market on narrative/secondary articles alone. | Require verified settlement-source math and independent model agreement. |
| `weather_tail` | Fading weather strike ladders with point MOS/NWS forecasts or mid-day METAR. | Hold at market unless final post-midnight Daily Climate Report (`CLI`) is published. |
| `stale_anchor` | Anchoring on prior-day/weekend/static baselines vs moving multi-strike ladders. | Trust live ladders unless timestamped official prints prove delayed reporting. |
| `proxy_spike` | Assuming constant spread between daily proxy and slower weekly settlement during volatility. | Shrink to market when daily move exceeds normal sigma unless the settlement series moved. |
| `unverified_count` | Estimating cumulative counts/posts/transits from memory or a non-settlement dashboard. | Match source URL, metric definition, timezone cutoff, and window verbatim; veto otherwise. |
| `threshold_revision` | Treating initial macro prints (CPI, payrolls, claims, shares) within ±0.1 of strike as final. | Model revisions and rounding before extreme bets near a knife-edge strike. |
| `fee_drag` | Taking 0.80–0.97 favorites or ±1c edges against wide spreads. | Require expected edge > exact fee + half-spread; otherwise hold. |
| `single_actor_timing` | Overweighting early silence before discretionary deadlines (posts, vetoes, announcements). | Treat early silence as weak evidence without a hard schedule or lock. |

## Calibration Rules
1. Never move off liquid market midpoint on qualitative prose alone; require verified `full`/`CLI_LOCKED` settlement print or quantitative series/barrier model.
2. If Stage 1 speculates traders have live tracker data or official feeds may differ, emit `TRAP_VETO: yes`.
3. Stage 1 computes `P_BLIND` without seeing `p_market`/`bid`/`ask`; Stage 2 sees `p_market` only to emit `TRAP_VETO: yes|no`.
4. Match exact contract rules before non-zero weight: timezone (EST/UTC/LST), `>` vs `>=`, touch vs close barrier, and weekend/holiday schedules.
