---
name: swift-testing
description: >-
  Prove Swift behavior with Swift Testing or XCTest. Select SwiftPM targets or Xcode plans, verify execution, transfer public tests and challenge mutations.
license: MIT OR Apache-2.0
---

# Swift Testing and XCTest

**Mutation Mental Test.** Which plausible wrong implementation would still pass? Invert a boundary, omit a write or let an old request finish last. Derive expected values independently. If unsure, run the broken version and identify the assertion that fails.

- [Runner evidence](references/runners.md) for SwiftPM, Xcode, filters, discovery, frozen inventories and compile-time constraints.
- [Cross-tests](references/cross-tests.md) when running one implementation's tests on another.
- [Controlled suspension](../swift-concurrency/references/ordering.md) for delayed completion, replacement or cancellation.
- [Mutation triage](../swift-coder/references/mutation-triage.md) for a mechanical campaign or surviving mutant.

Use the narrowest layer that can see the promise. Test pure decisions with explicit inputs. Supply time as data when that is all the rule needs. Use a normal-import client for public behavior, mounted middleware for routing, loopback for transport, and real database roles and pool mode for isolation. A mock of the boundary cannot prove its behavior.

Keep the decisive input, event order and expected consequence visible. Assert state after failure and on the next operation. For a law over many inputs use a small deterministic generator and retain the failing seed. Never weaken a safety assertion to remove a flake. Verify [glue](../swift-engineering-craft/SKILL.md#build-glue) directly.

A passing command without the intended executed cases leaves the claim unproven.
