#!/usr/bin/env python3
"""Print child-agent health (status, turn, ctx %, wake) from a nib state dir. Stuck flag = stopped without a wake or no wake armed."""
import json, os, sys, time

root = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("NIB_STATE_DIR") or os.path.join(os.getcwd(), ".nib")
parent = sys.argv[2] if len(sys.argv) > 2 else None
reg = os.path.join(root, "agents.jsonl")
now = time.time()
rows = []
for line in open(reg):
    try: d = json.loads(line)
    except Exception: continue
    if parent and d.get("parent") != parent: continue
    name = d.get("name"); status = d.get("status")
    meta = {}
    try: meta = json.load(open(os.path.join(root, "agents", name, "meta.json")))
    except Exception: pass
    turn = meta.get("turn"); ctx = meta.get("ctx_pct") or meta.get("ctx_percent")
    wake = d.get("next_wake_at")
    stuck = (not wake) and (status != "running")
    rows.append((name, status, turn, ctx, wake, stuck))
for r in rows:
    print(f"{r[0]}\t{r[1]}\tturn={r[2]}\tctx={r[3]}\twake={r[4]}\t{'STUCK' if r[5] else ''}")
