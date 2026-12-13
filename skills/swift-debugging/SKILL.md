---
name: swift-debugging
description: >-
  Diagnose Swift build or isolation errors, flaky tests, async stalls, leaks, mutation timeouts, wrong responses and shutdown overruns.
license: MIT OR Apache-2.0
---

# Swift Debugging

Where did actual state first diverge from the promise? Reproduce at the smallest layer that retains the failure. Compare the same invocation at the base. Choose the next observation that separates two explanations.

- Compile failure? Inspect the first diagnostic and effective target flags. Reduce to the client expression. For isolation trace each alias, capture and later use before adding synchronization or an unchecked conformance.
- Hang? Did the test start? Distinguish scheduler and build queue delay from the last completed event. Who must resume a continuation, free executor capacity, close a stream or return a connection? A simulated clock cannot advance a real socket.
- Late write? Record safe operation identities at admission, suspension, replacement and publish. Force that order with [controlled events](../swift-concurrency/references/ordering.md). After a lost commit reply establish the durable outcome before retrying.
- Retention? Compare an ownership graph before and after explicit stop and join. A task awaiting the next event can keep its owner alive. Separate live allocations from process footprint with [measurement](../swift-performance/SKILL.md).
- Wrong response? Follow status and error conversion through middleware to the client, including underlying errors. Redact probes too.

State the observed cause, the falsified hypothesis and remaining uncertainty. When authorized to fix, route through [coder](../swift-coder/SKILL.md), keep a product regression, replay the original failure and remove temporary probes.
