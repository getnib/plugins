---
name: check-design-history
description: Before calling behavior a bug, inspect git history, tests, docs, and known-issues lists to confirm it is not intended design.
---
# Check the design history

1. Run `git log -S '<identifier>' -- <file>` and `git log -p -n 5 -- <file>` to read why the code was written or changed.
2. Read the existing unit and integration tests around that behavior: a test asserting the behavior usually means it is intentional.
3. Read `SECURITY.md`, scope/known-issues docs, and prior audit notes in the repository.
4. If the behavior is documented, tested for, or explicitly accepted as known/out-of-scope, drop the candidate and record the citation.
5. Otherwise record the commit or specification showing what was intended and how the code violates it.
