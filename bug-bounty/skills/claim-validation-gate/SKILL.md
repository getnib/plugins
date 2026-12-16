---
name: claim-validation-gate
description: Four mandatory checks every bug or security claim must pass on current code before writeup or disclosure.
---
# Claim validation gate

Do not write up or disclose a finding unless all four pass on current code:

1. **Working proof:** Executed reproduction at a named commit with exact command and output.
2. **No mocks:** Real binaries, contracts, serializers, and auth checks run without stubbed gates.
3. **Reachable caller impact:** Broken end state proven from a public entry point an untrusted caller can invoke.
4. **Design history verified:** Git log, tests, docs, and known-issues checked to exclude intended behavior.

Log one line per check (`PASS`/`FAIL` + file/commit/command) before writing the report.
