# Recipe: Cross-Family Blind + Trap-Veto Bayesian Log-Odds Pool (`opus-gpt-bayesian-veto`)

This recipe specifies the complete 4-stage forecasting pipeline that achieved `-0.004618` Brier improvement (`p = 0.0350`), `-0.010559` Log-Loss improvement, `+140.96%` taker ROI, and `+80.18%` 50-contract batch maker ROI across `n = 90` frozen out-of-sample markets while saving `54.4%` of total LLM calls.

## Stage 0: Deterministic Precheck & Zero-LLM Early-Hold Fast-Path

Before invoking any LLM:
1. Extract causal dated numerical history (`<= as_of`) from primary sources, compute consecutive step mean/std, 3d-vs-10d trend acceleration (`mu_3d - mu_10d`), and day-of-week statistics (`stage0_has_deltas`).
2. For FX/equity/commodity/crypto barrier markets without multi-day step series, compute `lognormal` + Student-t (`df=5`) barrier probabilities from live spot and strike bounds.
3. For weather markets, check whether an official post-midnight target-date `CLI` FINAL print is verified with `<= 2h` remaining (`CLI_LOCKED`).
4. **Early-Hold Fast-Path (0 LLM calls):**
   - If `category == "Climate and Weather"` and `CLI_LOCKED != yes` -> immediately return `p_model = p_market` (`w = 0.0`).
   - If Stage 0 found no quantitative delta series, no spot/barrier distribution, and no locked `full` settlement marker -> immediately return `p_model = p_market` (`w = 0.0`).

## Stage 1A & 1B: Dual Strict-Blind Estimation

**Strict Blind Rule:** Strip all `p_market`, `p_mid`, `yes_bid`, `yes_ask`, prediction-market domain search snippets, sibling strike ladders, and prior market-price references from BOTH the prompt and `./evidence.txt` inside an isolated temporary workdir.

Run Stage 1A and Stage 1B independently in parallel:
- **Stage 1A (`claude-opus-5-5`, `bash` enabled, `max_turns = 6`):**
  - Mandate: run **at most 2 concise `bash` tool calls** (1 quantitative Python distribution script against `./evidence.txt` + at most 1 targeted verification read), then output immediately.
  - Required output tags:
    - `P_BLIND: <float in (0.005, 0.995)>`
    - `SETTLEMENT_VERIFIED: <full|partial|no>`
    - `CLI_LOCKED: <yes|no>`
    - `BLIND_RATIONALE: <concise 2-4 sentence summary with verified metrics>`
- **Stage 1B (`gpt-6.2-astra`, `--no-tools`):**
  - Same blind evidence, Stage 0 quant block, and strict output tags (`P_BLIND`, `SETTLEMENT_VERIFIED`, `CLI_LOCKED`, `BLIND_RATIONALE`).

## Cross-Family Sign-Agreement Gate & Parse-Miss Isolation

1. **Parse-Miss Isolation:** If either Stage 1A (`P_OPUS_BLIND`) or Stage 1B (`P_GPT_BLIND`) fails to emit a valid `P_BLIND` float -> immediately hold at `p_model = p_market` tagged distinctly as `stage1a_parse_miss` or `stage1b_parse_miss` (never misclassify parse errors as disagreement).
2. **Directional Sign Agreement:** Check:
   ```python
   agree = ((p_opus_blind - p_market) * (p_gpt_blind - p_market)) > 0.0
   ```
   - If `not agree` -> immediately hold at `p_model = p_market` (`cross_family_disagree_hold`) and **skip Stage 2** (`0` Stage 2 LLM calls).
   - If `agree` -> compute geometric midpoint in log-odds space:
     ```python
     p_blind_pool = sigmoid(0.5 * logit(p_opus_blind) + 0.5 * logit(p_gpt_blind))
     ```

## Stage 2: Adversarial `TRAP_VETO` Audit (`gpt-6.2-astra`, `--no-tools`)

Show Stage 2 the full contract quote (`bid`, `ask`, `p_market`), Stage 0 quant summary, blind probability estimates, blind rationales, and generalized failure lessons.

Prompt constraints:
- Inspect ONLY for `factual_error`, `stale_anchor`, `rule_mismatch`, `weather_cli_unlocked`, `proxy_spike`, `unverified_count`, `single_actor_timing`, or `missing_catalyst`.
- **Do NOT output a probability estimate** (eliminates Stage-2 market-anchor paralysis).
- Required output tags:
  - `TRAP_VETO: <yes|no>`
  - `FAILURE_CODE: <code or none>`
  - `VETO_REASON: <concise explanation>`

## Stage 3: Deterministic Mathematical Bayesian Log-Odds Pool

Let `logit(p) = log(p / (1 - p))` and `sigmoid(x) = 1 / (1 + exp(-x))`, clipping probabilities to `[0.005, 0.995]`.

Select log-odds weight `w`:
```python
if trap_veto == "yes":
    w = 0.0
elif category == "Climate and Weather" and cli_locked != "yes":
    w = 0.0
elif not cross_family_agree:
    w = 0.0
elif settlement_verified == "full" or cli_locked == "yes":
    w = 0.30
elif settlement_verified == "partial" and stage0_has_deltas:
    w = 0.25
else:
    w = 0.0

p_model = p_market if w == 0.0 else sigmoid((1.0 - w) * logit(p_market) + w * logit(p_blind_pool))
```

*(For single-provider fallback `gpt-bayesian-veto`, omit Stage 1A and Stage 1B agreement gate and use weights `w = 0.25` for `full`/`cli_locked`, `w = 0.18` for `partial` with `stage0_has_deltas`, `w = 0.0` otherwise.)*
