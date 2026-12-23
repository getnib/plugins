#!/usr/bin/env python3
"""Validate an iterations.jsonl file for the autoresearch loop. Exit 0 if valid."""
import json, math, sys

REQUIRED = ("ts", "effort", "skill", "code", "orchestration", "eval_harness", "model", "served_model", "advisors", "config", "prompt", "inputs", "metric_before", "metric_after", "unit", "kept", "evidence", "transcript")

# --- optional benchmark score / frozen-split / decision fields ---
# Mirrored from nib-orchestration autoresearch/tools/bench_schema.py; additive, old rows stay valid.

SCORE_FIELDS = ("train_score", "test_score", "full_score")
COUNT_FIELDS = ("n_train", "n_test")
STRING_FIELDS = ("split_version", "split_hash")
CHANGE_CLASSES = ("capability", "cost", "infra", "qol")
BENCH_FIELDS = SCORE_FIELDS + COUNT_FIELDS + ("ci",) + STRING_FIELDS + ("cost_usd",)
DECISION_FIELDS = ("reasoning", "change_class", "benchmark_run")


def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def norm_ci(ci):
    """Return (lo, hi) floats, or None when malformed."""
    if isinstance(ci, (list, tuple)) and len(ci) == 2:
        lo, hi = ci
    elif isinstance(ci, dict) and "lo" in ci and "hi" in ci:
        lo, hi = ci.get("lo"), ci.get("hi")
    else:
        return None
    if not (_num(lo) and _num(hi)) or lo > hi:
        return None
    return float(lo), float(hi)


def bench_warnings(row):
    """Non-blocking advisories: capability/cost changes should carry a benchmark_run."""
    if not isinstance(row, dict):
        return []
    cc = str(row.get("change_class") or "").strip().lower()
    br = row.get("benchmark_run")
    if cc in ("capability", "cost") and not (isinstance(br, str) and br.strip()):
        return [f"change_class={cc} without benchmark_run (recommended: benchmark run id)"]
    return []


def validate_bench_fields(row):
    """Errors for the optional benchmark/split fields of one record ([] when absent or valid)."""
    if not isinstance(row, dict):
        return []
    errs = []
    present = [k for k in BENCH_FIELDS if k in row and row.get(k) is not None]
    present += [k for k in DECISION_FIELDS if k in row and row.get(k) is not None]
    if not present:
        present = []
    for k in SCORE_FIELDS:
        if k in row and row.get(k) is not None and not _num(row.get(k)):
            errs.append(f"{k} must be a number")
    for k in COUNT_FIELDS:
        v = row.get(k)
        if v is not None and not (_num(v) and v >= 1 and float(v) == int(v)):
            errs.append(f"{k} must be an integer >= 1")
    if "ci" in row and row.get("ci") is not None and norm_ci(row.get("ci")) is None:
        errs.append("ci must be [lo,hi] or {lo,hi} with lo <= hi")
    for k in STRING_FIELDS:
        v = row.get(k)
        if v is not None and (not isinstance(v, str) or not v.strip()):
            errs.append(f"{k} must be a non-empty string")
    if row.get("cost_usd") is not None and not (_num(row.get("cost_usd")) and row.get("cost_usd") >= 0):
        errs.append("cost_usd must be a number >= 0")
    has_train = row.get("train_score") is not None or row.get("test_score") is not None
    if has_train and not _num(row.get("full_score")):
        errs.append("full_score is required when train_score/test_score are given (headline = FULL score)")
    if _num(row.get("full_score")) and _num(row.get("score")):
        if abs(float(row["score"]) - float(row["full_score"])) > 1e-9:
            errs.append("score must equal full_score (headline point = FULL score)")
    if (row.get("split_version") is not None) != (row.get("split_hash") is not None):
        errs.append("split_version and split_hash must be given together (a frozen split is committed with its hash)")
    if "reasoning" in row and row.get("reasoning") is not None and not isinstance(row.get("reasoning"), str):
        errs.append("reasoning must be free text (string)")
    cc = row.get("change_class")
    if cc is not None and (not isinstance(cc, str) or cc.strip().lower() not in CHANGE_CLASSES):
        errs.append("change_class must be one of " + "|".join(CHANGE_CLASSES))
    br = row.get("benchmark_run")
    if br is not None and (not isinstance(br, str) or not br.strip()):
        errs.append("benchmark_run must be a non-empty string or null")
    pts = row.get("points")
    if isinstance(pts, list):
        for i, p in enumerate(pts):
            if isinstance(p, dict) and any(p.get(k) is not None for k in BENCH_FIELDS + DECISION_FIELDS):
                errs.extend(f"points[{i}]: {e}" for e in validate_bench_fields(p))
    return errs



def validate(lines):
    errors = []
    seen = set()
    for i, line in enumerate(lines, 1):
        line = line.strip()
        if not line:
            continue
        try:
            row = json.loads(line)
        except Exception as e:
            errors.append(f"line {i}: bad JSON: {e}"); continue
        for k in REQUIRED:
            if k not in row or row[k] in (None, ""):
                errors.append(f"line {i}: missing {k}")
        if not isinstance(row.get("kept"), bool):
            errors.append(f"line {i}: kept must be true/false")
        sk = row.get("skill") if isinstance(row.get("skill"), dict) else {}
        for k in ("name", "version", "commit"):
            if not sk.get(k):
                errors.append(f"line {i}: skill.{k} missing")
        code = row.get("code")
        if not isinstance(code, list) or not code or not all(isinstance(c, dict) and c.get("repo") and c.get("commit") for c in code):
            errors.append(f"line {i}: code must be a non-empty list of objects with repo and commit")
        for e in validate_bench_fields(row):
            errors.append(f"line {i}: {e}")
        key = (sk.get("name"), sk.get("version"))
        if key in seen:
            errors.append(f"line {i}: duplicate skill/version {key}")
        seen.add(key)
    return errors

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "-"
    lines = open(path).read().splitlines() if path != "-" else sys.stdin.read().splitlines()
    for l in lines:
        if l.strip():
            try:
                for w in bench_warnings(json.loads(l)):
                    print("warning: " + w, file=sys.stderr)
            except Exception:
                pass
    errs = validate(lines)
    for e in errs: print(e)
    print(f"{len(lines)} lines, {len(errs)} errors")
    return 1 if errs else 0

if __name__ == "__main__":
    raise SystemExit(main())
