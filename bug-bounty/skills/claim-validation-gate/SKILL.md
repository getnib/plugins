---
name: claim-validation-gate
description: Four mandatory verification checks every security or bug claim must pass before writeup or disclosure.
---
# Claim validation gate

Do not write up or disclose a finding unless all four checks pass on the current repository state.

1. **Working proof:** Executed reproduction against the real code at a named commit, with exact command and observed output.
2. **No mocks:** Real binaries, contracts, serializers, and auth checks are exercised without stubbed security gates.
3. **Reachable caller impact:** End-state violation is proven from a public entry point an untrusted caller can actually invoke.
4. **Design history verified:** Git log, tests, docs, and known-issues files checked to rule out intended or documented behavior.

Record one line per check (`PASS` or `FAIL` with file/commit/command) before writing the report.
