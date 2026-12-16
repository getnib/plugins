---
name: read-the-run-not-the-gate
description: Read raw command, test, or build output for errors after any gate exits 0 before claiming success.
---
# Read the run, not the gate

Exit code 0 only means the wrapper finished.

1. Search raw logs/recordings/test output for `Error`, `FAIL`, `panic`, `0 passed`, and `skipped`.
2. Verify the count of success lines equals the number of items run.
3. For external services (RPC, registry, API), verify live responses—not cache/fallback. Use a recent block or archive RPC if pinned blocks are pruned.
4. Get timestamps from `date -u`, never from memory.
5. On any failure, fix and rerun; never report an earlier pass.
