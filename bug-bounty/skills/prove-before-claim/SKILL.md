---
name: prove-before-claim
description: Before reporting any bug or security finding, write and run a test against the real code that fails because of the bug.
---
# Prove before you claim

A finding counts only when a test you ran demonstrates the bad state on the real code.

1. Write a reproducible test against the real repository or deployed fork at a named commit/block—zero mocked targets, zero stubbed security checks, zero re-implemented logic, and zero vacuous `require(true)` / `assertTrue(true)` assertions without real target state diffs.
2. Run the test and capture the exact command and full output showing real calls into the target contract or binary.
3. Run a control case with honest input to verify normal behavior passes; a test that fails on honest input proves nothing.
4. Verify the test drives a real untrusted external entry point under authentic caller context—never spoof `msg.sender` past ERC-2771 forwarders, proxies, or `FallbackManager` caller guards (`msg.sender == safe`), and never pass impossible internal arguments to a private helper.
5. Never write "likely", "could", or "appears vulnerable" without an executed reproduction.
