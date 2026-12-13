# Forecasting Plugin for nib

Rigorous binary-event forecasting workflow powered by strict-blind cross-family estimation, adversarial trap vetoing, and deterministic Bayesian log-odds pooling.

## Overview

Most LLM forecasters fail on liquid prediction markets for two predictable reasons:

1. **Market-price anchoring or overreaction:** Seeing the quoted market price in Stage 1 causes models to either rationalize the market (zero signal) or hallucinate an ungrounded edge on noisy stories.
2. **Unvetoed blind variance:** Pure blind forecasts without quantitative structure or adversarial sanity checks carry high variance and heavy tail losses.

The `opus-gpt-bayesian-veto` scaffold solves both problems with a clean 4-stage pipeline:

```text
+-------------------------------------------------------------------+
| Stage 0: Deterministic Quant Precheck ($0, zero LLM calls)        |
| - Dated series deltas (3d vs 10d trend accel, DOW seasonality)    |
| - Lognormal + Student-t (df=5) spot/strike barrier math           |
| - Weather Daily Climate Report (CLI) lock guard                   |
| -> No quant structure OR unlocked weather => Immediate Market HOLD |
+-------------------------------------------------------------------+
                                  |
                  (Active quant candidates only)
                                  v
+---------------------------------+---------------------------------+
| Stage 1A: Frontier Reasoner     | Stage 1B: Second Model Family   |
| (Claude Opus + bash, <=2 calls) | (GPT, no tools, text+Stage0)    |
| STRICT BLIND (zero quotes/odds) | STRICT BLIND (zero quotes/odds) |
+---------------------------------+---------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
| Cross-Family Sign-Agreement Gate                                  |
| (P_OPUS - P_MKT) * (P_GPT - P_MKT) <= 0 => Exact HOLD (skip Stg2) |
+-------------------------------------------------------------------+
                                  |
                    (Both families agree on side)
                                  v
+-------------------------------------------------------------------+
| Stage 2: Adversarial Trap Veto (GPT, no tools)                    |
| Sees market quote + blind cases + failure taxonomy                |
| Emits ONLY TRAP_VETO: yes|no + FAILURE_CODE + VETO_REASON         |
+-------------------------------------------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
| Stage 3: Deterministic Mathematical Bayesian Log-Odds Pool        |
| p_blind = sigmoid(0.5 * logit(P_OPUS) + 0.5 * logit(P_GPT))       |
| w = 0.00 (veto / unlocked weather / unverified)                   |
|   | 0.25 (partial settlement + Stage-0 quant deltas)              |
|   | 0.30 (verified full print or locked daily weather CLI)        |
| p_model = sigmoid((1 - w) * logit(p_mkt) + w * logit(p_blind))    |
+-------------------------------------------------------------------+
```

## Benchmark Results

Evaluated strictly out-of-sample on frozen pre-close binary event markets (zero post-close leakage, zero market quotes visible during Stage 1, event-clustered bootstrap confidence intervals, exact exchange 1-contract taker ceil fees and 50-contract batch maker fees):

| Tier | Model / Scaffold | n | Market Brier | Model Brier | Delta Brier | Delta LogLoss | Exact >=5c Taker PnL (ROI) | Exact >=2c Maker PnL (ROI) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Out-of-Sample Set A (`oos30`) | `gpt-bayesian-veto` (GPT-only) | 30 | 0.146339 | 0.139323 | -0.007016 | -0.012111 | +0.6200 (+163.16%) | +2.3346 (+140.18%) |
| Out-of-Sample Set A (`oos30`) | `opus-gpt-bayesian-veto` | 30 | 0.146339 | 0.137743 | -0.008596 | -0.009319 | +0.6200 (+163.16%) | +1.7872 (+80.77%) |
| Untouched Out-of-Sample Set A2 (`fresh60`) | `gpt-bayesian-veto` (GPT-only) | 60 | 0.122944 | 0.122012 | -0.000931 | -0.003866 | -0.3500 (-100.00%) | +1.3242 (+49.49%) |
| Untouched Out-of-Sample Set A2 (`fresh60`) | `opus-gpt-bayesian-veto` | 60 | 0.122944 | 0.120315 | -0.002628 | -0.011179 | +0.5500 (+122.22%) | +1.7728 (+79.60%) |
| Combined Out-of-Sample (`oos90`) | `gpt-bayesian-veto` (GPT-only) | 90 | 0.130742 | 0.127783 | -0.002959 | -0.006614 | +0.2700 (+36.99%) | +3.6588 (+84.28%) |
| **Combined Out-of-Sample (`oos90`)** | **`opus-gpt-bayesian-veto`** | **90** | **0.130742** | **0.126125** | **-0.004618** | **-0.010559** | **+1.1700 (+140.96%)** | **+3.5600 (+80.18%)** |
| Failure-Regression Set B (`heldout-36`) | `original_mistake` baseline | 36 | 0.125880 | 0.396719 | +0.270840 | +0.752489 | -11.5150 (-100.00%) | -10.6944 (-100.00%) |
| Failure-Regression Set B (`heldout-36`) | `gpt-bayesian-veto` (v1 pool) | 36 | 0.125880 | 0.131529 | +0.005649 | +0.017068 | -0.4700 (-100.00%) | -1.4460 (-100.00%) |

Key statistical & efficiency properties on `combined_oos90` (`n=90`):
- Event-clustered paired Brier delta (`opus-gpt-bayesian-veto` vs market): `-0.004618`, `SE = 0.002945`, `CI95 = [-0.0111, +0.0002]`, one-sided bootstrap `p = 0.0350`.
- Selective precision: `66/90` markets cleanly held at market price (`|d|` mean `0.0095`), concentrating risk on `24` vetted moves (`8/13` hit rate at `>=2c`, `2/4` at `>=5c`, `1/1` at `>=10c`).
- Regression safety on `heldout-36`: reduced Brier excess against market from `+0.270840` to `+0.005649` (a `97.9%` excess error reduction).
- Quota fast-paths: deterministic Stage-0 early-hold short-circuited `45/90` (`50.0%`) markets at `0` LLM calls, and the cross-family disagreement gate skipped Stage 2 on `12` additional markets, cutting total LLM calls by `54.4%` (`123/270`).

## Contents

- `README.md`: Plugin architecture, benchmark results, setup, and quickstart.
- `skills/quant-distribution-tools/SKILL.md`: Deterministic empirical step, trend-acceleration, Student-t5 barrier, and weather CLI guard formulas.
- `skills/forecast-failure-lessons/SKILL.md`: Generalized 8-class prediction-market failure taxonomy and guard rules.
- `recipes/opus-gpt-bayesian-veto.md`: Full prompt templates, parser contracts, fast-paths, and pooling equations.
- `eval/benchmark_summary.json`: Machine-readable benchmark leaderboard and methodology metadata.

## Subscription Setup

You can run the full scaffold through `nib` using your existing model subscriptions:

1. **Cross-family mode (`opus-gpt-bayesian-veto`):**
   - Stage 1A (with `bash` tool): `claude-opus-5-5` via Claude subscription or Antigravity bridge.
   - Stage 1B & Stage 2 (no tools): `gpt-6.2-astra` via Codex / ChatGPT Pro subscription.
2. **Single-provider mode (`gpt-bayesian-veto`):**
   - Stage 1 & Stage 2 (no tools): `gpt-6.2-astra` via Codex / ChatGPT Pro subscription.

## Quickstart

Create an isolated market workspace containing `./evidence.txt` (with all bid/ask/mid quotes removed for Stage 1) and run your `nib` goal against it:

```bash
# 1. Inspect the quantitative tools and failure taxonomy skills
ls skills/

# 2. Run Stage 1 blind estimation inside a clean temporary workspace
nib -p max_turns=6 @./stage1_blind_goal.txt

# 3. Apply the cross-family sign gate + Stage 2 TRAP_VETO + log-odds pool
#    See recipes/opus-gpt-bayesian-veto.md for exact formulas and weights.
```

Maintained by `0xcindersec` (`getnib/plugins`).
