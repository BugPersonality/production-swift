---
name: swift-engineering-craft
description: >-
  Design Swift modules, package boundaries, schema changes and supporting build glue. Native-First, deep modules, Deletion Test and Design It Twice.
license: MIT OR Apache-2.0
---

# Swift Engineering Craft

What would each client have to learn if you deleted this type?

**Native-First.** Trace a real input through creators, decoders, sibling writes and readers. Extend the existing owner. Check platform facilities and [resolved packages](../swift-dependencies/SKILL.md) before writing generic machinery. For a solved problem, study a mature implementation and the constraints that made it necessary.

**Deep module.** Hide a decision clients would otherwise have to repeat, including ordering, cancellation and recovery. Let one positive admission rule produce the value used by the protected operation. When a second path needs the rule, converge there. Keep distinct reasons to change separate. Depth means a small interface buys substantial behavior and the next policy change stays local.

**Deletion Test.** Remove a proposed wrapper mentally. If callers retain the same obligations and no dependency wall falls, leave it out. A single adapter can earn its place by containing a real driver. A test double alone doesn't create that boundary. Remove the superseded path and all its configuration and callers.

**Design It Twice.** For public, storage, recovery or cross-module commitments contrast materially different designs on a concrete failure. Which leaves fewer clients coordinating steps? What must change together? For large decisions use independent read-only design input through the coordinator.

## Build glue

Call native tools directly. Add automation only for a live gap, such as comparing inventories or validating linked metadata. Verify scripts, CI, infrastructure and test helpers with native validators and real runs. No wrapper stacks, unit tests of glue, grep assertions on instructions, command mocks or seams added just to test a verifier.

Stop when each rule has one owner, one meaningful [falsification](../swift-testing/SKILL.md) and no removable machinery. Keep a sound existing design unchanged.
