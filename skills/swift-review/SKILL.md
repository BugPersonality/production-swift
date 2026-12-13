---
name: swift-review
description: >-
  Independent read-only review of a Swift diff, PR, design or standalone module. Check specification and test falsifiability separately from production invariants and responsibility.
license: MIT OR Apache-2.0
---

# Swift Review

Coordinating a review request? Use [Completion](../swift-coder/references/pipeline.md#completion) for dispatch. Review alone grants no repair authority.

As a reviewer, inspect the fixed input in a fresh context. Accept the original goal, base and candidate, paths, primary sources and raw results only. No author rationale or self-review. Read the [audit](references/audit.md) for every diff or module. Do not edit. Return only your assigned axis when the coordinator divides the work.

## Axis 1

Which requested behavior can disappear while every test stays green? Trace a real client through the producer, representation and consumer. Check omissions, added obligations, swallowed failures and migration compatibility. Apply the [Mutation Mental Test](../swift-testing/SKILL.md) to each guarded decision. Check that the selected tests actually executed and observed independent expected values.

## Axis 2

Who now has to know step order, cancellation and recovery? Across how many callers? Follow one invariant through all entry points and exits. Apply the [Deletion Test](../swift-engineering-craft/SKILL.md) to production and glue. Include hidden copies, permission to publish, isolation, resource bounds, redaction and residue where relevant.

## Verdict and refutation

Keep the two reports separate. Within each, give each Blocking finding a file and line, reachable counterexample or two independently edited copies of one rule, and the smallest compilable correction. Separate Advisory observations. Omit cosmetic alternatives. End each assigned axis with one verdict.

- **PASS** when evidence suffices and there are zero blockers. No edits is a complete result.
- **FAIL** for at least one anchored blocker.
- **NEEDS_PARENT** for a missing contract, policy, authority or decisive evidence. Name the owner or missing run. Label unrun checks `pending CI`.

The repair owner reproduces a finding in red before fixing it, retains the regression and checks the fix against the Deletion Test. For structural findings demonstrate the concrete duplicated obligation. Refute false positives with direct source or execution evidence.
