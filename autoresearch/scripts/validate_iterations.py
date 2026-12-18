#!/usr/bin/env python3
"""Validate an iterations.jsonl file for the autoresearch loop. Exit 0 if valid."""
import json, sys

REQUIRED = ("ts", "effort", "skill", "code", "orchestration", "eval_harness", "model", "served_model", "advisors", "config", "prompt", "inputs", "metric_before", "metric_after", "unit", "kept", "evidence", "transcript")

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
        key = (sk.get("name"), sk.get("version"))
        if key in seen:
            errors.append(f"line {i}: duplicate skill/version {key}")
        seen.add(key)
    return errors

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "-"
    lines = open(path).read().splitlines() if path != "-" else sys.stdin.read().splitlines()
    errs = validate(lines)
    for e in errs: print(e)
    print(f"{len(lines)} lines, {len(errs)} errors")
    return 1 if errs else 0

if __name__ == "__main__":
    raise SystemExit(main())
