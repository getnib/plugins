---
name: trace-impact-through-callers
description: Follow any suspicious helper through every real caller to verify what an attacker can reach and control.
---
# Trace impact through the callers

A helper accepting malformed input is not a vulnerability until a reachable caller passes attacker-controlled values to it.

1. Search the codebase for every caller of the suspect function and read each call site in full.
2. Mark which parameters are attacker-controlled versus clamped, normalized, hashed, or fixed by configuration/storage upstream.
3. Compute whether any preimage, nonce, signature, or timing barrier blocks exploitation (anything requiring >= 2^80 work is infeasible).
4. Extend your reproducing test so it invokes the outermost reachable public entry point and asserts the concrete broken end state.
5. Report only the impact actually demonstrated through the real call chain.
