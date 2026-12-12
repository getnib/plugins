---
name: disclosure-report-pack
description: Package a verified security finding with exact commit SHA, reproducer test, root cause, impact bounds, and minimal patch.
---
# Disclosure report pack

Write concise, falsifiable reports maintainers can verify in two minutes.

1. **Header:** Repository, exact commit SHA/tag, affected file(s) and symbol(s), and CWE/impact summary.
2. **Root cause:** Direct explanation of the violated assumption or missing invariant, citing exact lines.
3. **Impact:** Concrete worst-case outcome proven from reachable entry points, noting any prerequisites.
4. **Reproduction:** Copyable test or command, expected honest result, and actual captured failing output.
5. **Remediation:** Minimal unified diff and post-patch verification output showing the reproducer blocked and existing tests passing.
6. **Packet & Demo Video:** Pair the writeup with `bounty-packet-and-demo-video` for plain-English runtime logs, a verified live terminal demo video, individual clean PoC files, and confidential unlisted sharing.
