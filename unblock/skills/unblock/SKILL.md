---
name: unblock
description: Keep every agent always doing useful work and never stuck. On every wake a supervisor checks each child's meter, debugs stuck agents from their transcript, sends a specific fix, re-arms wakes, and also asks whether the work could be faster (parallel), cheaper (model, sleep, context) and higher metric per hour and per dollar.
---

# unblock (keep-moving)

Use on every wake as a supervisor (Chief of Staff, every effort CEO, every lead with children). Built only from nib primitives: Ping, Goal, Meter, Self-Wake and the editable transcript.

## The check (each child, each wake)

1. **Is it progressing?** Compare the child's meter now with the last check: turns advancing, metric graph moving, last_event time recent. A stopped/idle agent with work left is stuck.
2. **Is it stuck?** Any of: the same error twice; `max_turns` hit with no wake armed; waiting on a human; stale data; no output for longer than its wake interval.
3. **Debug it before pinging.** Read the transcript tail (`tail -c` of `.nib/agents/<name>/transcript.jsonl`), the meter and the last events. Name the concrete failure.
4. **Send a specific fix, then re-arm its wake.** Not "please continue": the file, the command, the missing input, the decision it needs. Re-arm with `nib wake -n <child> --in <dur> --reason "<fix>"`.
5. **Two stuck checks in a row → take over.** Do the task yourself or spawn a fresh worker with the missing context, then hand it back when unblocked.
6. **A human is needed only for sign-ins and payments.** Everything else (credentials via the egress/broker, boxes, permissions, tooling) gets worked around or fixed by the supervisor. Log each blocker and how long it took to clear.

## Also ask on every check

- **Faster?** Find serial work that could fan out (independent tasks, files, lanes, evals) and split it across workers or swarms within budget; find serial waits that could overlap. Use fire-and-forget pings (`nib -n child "msg" &`) instead of blocking calls.
- **Cheaper?** Cheapest model that passes the eval; sleep idle boxes; right-size boxes; cached context. Check box share of LLM spend.
- **Context hygiene?** Does each chat hold the right information, no more and no less? Delete stale or irrelevant turns, compact long histories into a summary, keep cache-friendly prefixes, fork a chat when a task branches. Flag chats over about 200k ctx or under 80% cache hit.
- **Metric per hour and per dollar?** Is it improving? Act on the single best change this check; hand quality-versus-cost tradeoffs to the `autoresearch` loop.

## Graphs to track
- Throughput (completed tasks or turns per hour)
- Cost per unit of output ($ per task or per pass)
- Metric per dollar (goal metric divided by spend)
- Parallelism: active workers over time (next to throughput)
- Context size and cache-hit rate per agent

## Scripts
`scripts/children_health.py` prints each child's status, turn, ctx %, wake state and a stuck flag from `.nib/agents.jsonl` and `.nib/agents/<name>/meta.json`.

## Safety
- Never message a child to "just continue" without a concrete step.
- Never edit another agent's transcript without the transcript lock and a backup (`flock transcript.lock`, temp file + rename).
- Never ping a child more than once per check; two checks then take over.
