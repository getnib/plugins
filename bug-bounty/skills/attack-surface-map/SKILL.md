---
name: attack-surface-map
description: Map external entry points, trust boundaries, auth checks, and persisted state invariants before auditing code.
---
# Attack surface map

Spend the first pass mapping what an untrusted caller can actually reach before reading helper internals.

1. List every external entry point: HTTP/RPC handlers, CLI/file parsers, public contract functions, webhook callbacks, and deserializers.
2. For each entry point, record the caller identity assumption (anonymous, authenticated user, peer, admin), rate/size bounds, and authorization check location.
3. List critical state invariants: conservation laws, balance/quota bounds, state-machine transitions, path/symlink canonicalization, and ownership checks.
4. Rank entry points where untrusted input crosses a trust boundary into privileged state without prior normalization or validation.
5. Output a compact table (`entry_point | caller_control | auth_gate | state_written`) and start auditing from the highest-exposure rows.
