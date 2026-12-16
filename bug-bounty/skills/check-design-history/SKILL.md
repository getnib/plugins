---
name: check-design-history
description: Inspect git history, tests, docs, and known-issues lists to rule out intended design before calling behavior a bug.
---
# Check the design history

1. Run `git log -S '<identifier>' -- <file>` and `git log -p -n 5 -- <file>` to see why the code exists.
2. Read unit/integration tests for that behavior; a test asserting it usually means it is intended.
3. Read `SECURITY.md`, scope/known-issues docs, and prior audits in the repo.
4. If documented, tested as intended, or known/out-of-scope, drop the candidate and cite the source.
5. Otherwise cite the commit or spec that the code violates.
