---
name: swift-concurrency
description: >-
  Swift actors, Sendable, task groups, cancellation, continuation bridges, AsyncStream, MainActor state, delayed responses and resource lifetimes.
license: MIT OR Apache-2.0
---

# Swift Concurrency

**After this await, who still has the right to change this state?** A suspended actor method can resume after another operation changed the answer. Establish a valid state before suspension. Recheck the relevant assumption and commit in one synchronous isolated segment. Account for synchronous callbacks that can reenter too.

- For a cache, refresh or latest-only result, force [out-of-order completion](references/ordering.md).
- For a screen or observable model, establish [view and task ownership](references/views.md).
- For continuations, streams, permits, request cancellation or shutdown, trace [execution lifetime](references/lifetime.md).
- For compiler diagnostics, inspect [effective isolation](../swift-coder/references/clients.md) and [ownership](../swift-coder/references/ownership.md).

Use `async let` for a fixed family of child operations and a task group for a dynamic one. Bound fan-out before spawning. Seed at most the positive limit, consume a completion before replacing it and stop admitting work on cancellation. Observe errors and join children. A cancelled group still waits for children. Racing a timeout cannot force an uncooperative child to finish.

An unstructured `Task` needs an owner when its result, failure or lifetime matters. Dropping its handle does not stop it. Detached work loses inherited context and supplies no dedicated blocking thread. Use a suitable bounded executor or existing blocking facility for synchronous waits.

Isolation protects data access. Sendable describes safe sharing across isolation domains. Neither specifies response order. Prefer passing an immutable value, isolating the owner or transferring a disconnected value over suppressing a diagnostic. Document the synchronization proof behind any required unchecked conformance.

Finish when stale success, failure, cleanup and cancellation leave exactly the state the next observer is entitled to see.
