# Swift change workflow

Coordinator only. Use this for direct work and each Swift slice of a larger delivery. Record the original request, repository rules, integration base SHA, existing local changes and target matrix. Preserve user work. If inputs extend beyond HEAD, establish a reproducible snapshot without silently absorbing unrelated edits.

**Full path** for **40 or more changed production lines**, or any nontrivial logic, concurrency, boundary rule, public API or wire change, regardless of size. Count additions and deletions across the change. Re-route if scope grows.

**Small mechanical path** for a smaller typo, private rename or equivalent edit with none of those triggers. Implement, get green, perform [audit steps 1 and 2](post-green-audit.md) in session, then go to Completion. No parallel designs for a spelling change.

## Dispatch and evidence

Use native delegation, fresh context windows without inherited conversation and a single phase per participant. No nested pipelines or agent launch scripts. Give each the original task and contract, base and assigned immutable SHA, isolated checkout, role pointer, relevant project rules, allowed files, frozen inputs, required checks and return evidence. Give reviewers primary sources and raw results only. Keep other authors' reasoning, prior verdicts and later briefs out. Respect host authority. Missing isolation, concurrency, tooling or authorization leaves that gate pending. Identify the exact absent proof and continue independent checks. Serial self-review cannot establish independence.

Green requires project formatting, strict build and configured lints, [executed tests](../../swift-testing/SKILL.md) and explicit boundary checks for affected packages, targets and required variants. Record each receipt against base, exact tree including uncommitted inputs, command and status, targets, dependencies, configuration, compiler, modes, SDK, platform, destination and environment. Include actual names, counts, skips and raw output location. Reuse only identical inputs. Apply [refutation](../../swift-review/SKILL.md#verdict-and-refutation) to every finding.

For either freeze compare `git status --porcelain -uall`, `git diff --name-status <sha>` and `git diff <sha> -- '*.swift'` with the allowed paths. Inspect new files, staged changes, generated inputs, project membership, resources and inline tests. Git diff alone misses untracked files. Reject out-of-scope edits before proceeding.

## Contract

Public API or wire change → run [Session 0](api-architect.md) once. A fresh [API critic](api-critic.md) reads the compiling skeleton. Resolve confirmed findings, recheck, commit and freeze the contract. Otherwise the starting HEAD fixes the interface. Complete required design review before implementation. If the surface proves impossible, escalate and re-freeze a common contract before comparing fresh implementations.

## Independent implementations

Start fresh A and B implementers **concurrently** in separate share-nothing clones of that contract commit. Isolate Git state, build products, DerivedData, mutable services and test data. Give brief opposing positions only on a consequential real internal choice. Leave both free when there is one natural approach. Both use [coder](../SKILL.md), existing dependencies and native facilities. No unapproved dependencies, speculative layers or replacements for working primitives.

- **A** owns production and tests. Get green and run [audit step 1](post-green-audit.md). On that snapshot send one fresh read-only [mechanism critic](mech-critic.md). Repair confirmed issues with regressions and return green.
- **B** owns production only. Commit the compiling implementation as `impl_sha`. On that exact commit start a fresh [white-box test author](whitebox-test-author.md) **in parallel** with one fresh read-only [mechanism critic](mech-critic.md) in a separate clean view. Wait for both. Verify the production freeze against `impl_sha` before repair. Preserve genuine red tests. Combine failures and critique into one repair pass, get green, then run [audit step 1](post-green-audit.md). This completes B's critique.

## Synthesis and mutation

1. Freeze both green candidates. For **each affected module**, run B's transferable tests against A and A's against B concurrently in [disposable copies](../../swift-testing/references/cross-tests.md). Resolve setup, compilation and discovery before selection. Where no suite transfers, record the gap, obtain equivalent contract evidence or leave pending. Never report that as a cross-pass.
2. One fresh read-only [selector](design-synthesizer.md) inspects both clones and raw results. Apply its plan in the winning clone, importing valid counterexamples with minimal repairs. Confirm the combined candidate before retiring the losing scratch clone.
3. Against the integration diff run [mutation triage](mutation-triage.md) for **every changed production package and target** on the combined candidate. Recheck affected mutations after repairs. A sample or an unsupported operator leaves an explicit scope gap until covered.

## Revision

Commit green as `green_sha`. Record the full sorted test inventory by name and execution results for every required configuration. Give a fresh implementer an isolated clone at that SHA, the integration base and [revision brief](revision-pass.md). Verify the test freeze against `green_sha`, compare identical inventories including parameter cases, check unchanged contract and rerun green workspace checks. Accept only in-scope production Swift changes. Commit accepted edits, preserve exact tree and receipts, then retire the scratch clone. No edit is valid.

Triage suspected defects separately after revision. Reproduce in a failing regression before fixing. Repeat affected checks, including mutation and inventory accounting for added regressions.

## Completion

Trigger [independent review](../../swift-review/SKILL.md) on explicit request, repository requirement or multi-agent delivery (including every full path). Dispatch two fresh read-only reviewers **in parallel** on the fixed assembled diff, one per axis. Preserve both verdicts without merging priorities. Earlier critics cannot replace them. Resolve findings under the refutation rule and re-review affected deltas.

Run scoped checks and the repository pre-push gate once per final candidate. Apply the receipt rule above. Report edge fixes, reading improvements or deliberate nonchanges, cross and mutation outcomes, executed scope, both review verdicts when triggered and pending evidence. A failed or missing required gate precludes a clean completion claim.
