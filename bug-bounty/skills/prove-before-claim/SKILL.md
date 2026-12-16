---
name: prove-before-claim
description: Write and run a test against real code that fails due to the bug before reporting any finding.
---
# Prove before you claim

1. Write a reproducible test against the real repo or deployed fork at a named commit/block: no mocks, stubbed security checks, re-implemented logic, or vacuous `require(true)`/`assertTrue(true)` assertions without real state diffs.
2. Run it and capture the exact command and full output proving real target execution.
3. Run an honest-input control test and verify it passes.
4. Drive an untrusted external entry point under authentic caller context: never spoof `msg.sender` past ERC-2771 forwarders, proxies, or `FallbackManager` guards (`msg.sender == safe`), and never pass impossible internal args to private helpers.
5. Never write "likely", "could", or "appears vulnerable" without an executed reproduction.
