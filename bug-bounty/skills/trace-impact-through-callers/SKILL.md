---
name: trace-impact-through-callers
description: Trace any suspect helper through all real callers to verify what an attacker can reach and control.
---
# Trace impact through the callers

1. Find and read every caller of the suspect function in full.
2. Separate attacker-controlled arguments from those clamped, normalized, hashed, or fixed by config/storage upstream.
3. Check preimage, nonce, signature, and timing barriers (`>= 2^80` work is infeasible).
4. Make the reproducing test call the outermost reachable public entry point and assert the broken end state.
5. Report only impact demonstrated through that real call chain.
