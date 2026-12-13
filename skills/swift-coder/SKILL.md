---
name: swift-coder
description: >-
  Write, design or refactor Swift code in a package, app or service. Route even a small edit here. Covers call sites, value semantics, errors, public API and wire changes.
license: MIT OR Apache-2.0
---

# Swift Coder

Read the call in its real client. What changes if it succeeds? Where can it suspend? If it fails halfway through, what can the caller still use?

**Coordinating a Swift change?** Open [the pipeline](references/pipeline.md) before editing. **Assigned one phase?** Stay within your brief. Leave orchestration and later rubrics closed. A review or design question alone grants no edit authority.

Keep ordinary lines that already tell the truth. Before designing a mechanism or public boundary apply [Swift Engineering Craft](../swift-engineering-craft/SKILL.md). Before adding a utility check [dependencies](../swift-dependencies/SKILL.md).

| Decision | Read |
| --- | --- |
| Names, mutation, transformations or abstraction | [Call sites](references/calls.md) |
| States, construction, decoding, errors or partial success | [Values and failure](references/values.md) |
| Copies, identity, captures or resource lifetime | [Ownership](references/ownership.md) |
| Public compatibility, toolchain or target settings | [Clients](references/clients.md) |
| Tasks, isolation, cache races, UI or shutdown | [Concurrency](../swift-concurrency/SKILL.md) |
| Network, persistent data or trust | [HTTP](../swift-http-api/SKILL.md), [PostgreSQL](../swift-postgres/SKILL.md), [Security](../swift-security/SKILL.md) |
| Proving behavior, tracing failures or measuring cost | [Testing](../swift-testing/SKILL.md), [Debugging](../swift-debugging/SKILL.md), [Performance](../swift-performance/SKILL.md) |

Keep the public operation easy to find. Put the decision alongside the state it protects. Use documentation for obligations a signature cannot carry, such as a retry condition or index lifetime. Explain nonlocal constraints where removing them would look safe. Delete narration of visible steps.

Finish with the assigned evidence. State which caller can observe each change and which configurations remain unchecked.
