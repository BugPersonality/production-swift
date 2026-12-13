# What must survive the port

Research record, 13 December 2026. Keep outside skill discovery. [Language and field evidence](SWIFT.md) supplies the other half of the design.

## Baseline and authority

GitHub reported default branch `main`. Symbolic HEAD and the shallow checkout both resolved to [136e81c089adf1ab898018f05862f4e64b9c57b9](https://github.com/Dankosik/production-rust/tree/136e81c089adf1ab898018f05862f4e64b9c57b9), exactly the task baseline. No pre-existing checkout at the supplied path. Read only. The supplied intent-first path also didn't exist. Compared a local copy (d41919d) with [upstream instructions](https://github.com/Dankosik/intent-first-instructions/blob/dd5fe04de2652274cff199126d82df50b709ac42/SKILL.md) and [mechanics](https://github.com/Dankosik/intent-first-instructions/blob/dd5fe04de2652274cff199126d82df50b709ac42/references/skill-mechanics.md). The newer guidance explicitly protects a requested process. Keep the two independent designs and sequencing. Drop arbitrary answer lengths and ceremonial headings where no tool consumes them.

## Two traces through the source

Read [pipeline](https://github.com/Dankosik/production-rust/blob/136e81c089adf1ab898018f05862f4e64b9c57b9/skills/rust-coder/references/pipeline.md) as authoritative, with [README](https://github.com/Dankosik/production-rust/blob/136e81c089adf1ab898018f05862f4e64b9c57b9/README.md) for cross-test parallelism. Role names below refer to the [actual briefs](https://github.com/Dankosik/production-rust/tree/136e81c089adf1ab898018f05862f4e64b9c57b9/skills/rust-coder/references).

**Rename a private local.** Coordinator records integration HEAD, proves no external effect and less than 40 production lines. Same author implements, establishes green, challenges boundaries in audit 1, repairs with red evidence, then reads for clarity in audit 2. A second spelling with no gain loses. Completion still applies. Discovering a semantic change reopens routing.

**Change one serialized field.** Size no longer matters. Coordinator keeps original base for the final diff. A new caller obligation, including a one-line external label, takes this same route.

| Decision owner | Permitted evidence and edits | Exit evidence |
| --- | --- | --- |
| Session 0 architect, then cold API critic | Goal, manifest, existing callers, types and wire. Architect alone changes surface and necessary stubs. Preserve existing tests, unaffected bodies, dependency graph. Critic reads compiling diff without running it. | Concrete promises, format and library build. Architect repairs confirmed issues. Coordinator rechecks and commits the contract once. Internal work starts at HEAD. |
| Two new authors simultaneously | Same immutable contract, separate clones, opposite positions only on a real choice. Neither sees peer work. A owns code and tests. B owns only code. | A gets green and does audit 1 before its single cold mechanism critique. B first commits a compiling implementation. |
| B test author and B critic simultaneously | Same implementation SHA, separate views. Author sees internals and may add tests. Critic only reads. No production edits or exchanged rationale. | Check all paths, untracked files and source diff before repair. Keep genuine red. B combines both reports into one repair, green then audit 1. No second mechanism critique. A repairs after its critique. |
| Coordinator then one cold selector | Freeze green A and B. Exchange public tests both ways concurrently in disposable trees. Selector reads both implementations, tests and raw outcomes, never edits or builds. | Resolve setup first. Preserve one complete design, at most three compatible transfers with deletions. Account for each counterexample against the literal promise. Coordinator imports real regressions, confirms before retiring loser. |
| Coordinator and mutation triage | Combined candidate, diff against integration base, every production package. | Green baseline, raw mutants, classify all outcomes, strengthen weak tests, remove dead code or repair, rerun affected cases. |
| Fresh reviser then coordinator | Isolated green commit, full diff, tests read-only. Only production source in scope, edits uncommitted. | Frozen test content and identical sorted names plus unchanged contract and green workspace. Commit accepted tree. Reproduce suspected defects in separate work. |
| Cold final reviewers and coordinator | Fixed assembled diff, original task, source and raw receipts. No author's explanation or earlier reviews. | Separate specification and responsibility verdicts. Reproduce blockers before repair or refute in code. Recheck delta and run final project gate. |

[Review](https://github.com/Dankosik/production-rust/blob/136e81c089adf1ab898018f05862f4e64b9c57b9/skills/rust-review/SKILL.md) defines independence and verdicts. Pipeline says “when triggered” and explicitly includes parallel axes for multi-agent delivery. Neither file enumerates every trigger. Adopt explicit review requests, repository gates and all multi-agent delivery (thus the full path). No inferred extra size cutoff for standalone mechanical work. Default to two fresh parallel readers for triggered review. Report a missing participant as missing evidence. The optional FreeHand shell recipe conflicts with the coordinator's native delegation rule. Keep the latter.

## Editorial and mechanical decisions

[Contributing](https://github.com/Dankosik/production-rust/blob/136e81c089adf1ab898018f05862f4e64b9c57b9/CONTRIBUTING.md) separates deterministic checks from judgment. [Craft](https://github.com/Dankosik/production-rust/blob/136e81c089adf1ab898018f05862f4e64b9c57b9/skills/engineering-craft/SKILL.md) makes the second consumer a reason to converge ownership. The coder's description catches ordinary writing as well as API work. Specialist triggers name decisions such as retries and capacity. The testing opener asks which wrong implementation passes. Deep seams contrasts concealed writes with a visible transition. A critic gets sharp negative permissions. Keep those different voices. Use a single directory of prefixed model-invoked skills, including craft, so the two packages can coexist. Only role assignments disclose role documents.

| Source concern | Swift decision and rejected shortcut |
| --- | --- |
| Private module index, traits, panic and comment rules | Control actual access and imports, preserve DocC contracts. No synthetic index file, protocol per type or textual ban on punctuation. Prove negative client compilation for inaccessible construction. |
| Ownership, borrow, Drop, polling, leases | Value independence, identity, ARC, explicit finish, structured scope and task custody. No universal reference-counted handle, destructor deadline, poll boundary or Tokio timer analogue. |
| Crate features, MSRV, Clippy, cargo-mutants | Inspect products, target modes, resolved graph, platform floor and SDK. Compiler probes, swift-format, real runner outcomes and Muter with explicit semantic mutants. Distinguish files from changed lines. |
| Public integration tests | Test target membership alone proves little. Rebuild a normal-import client. Retain private probes locally. Cross results need actual test names, including selected framework and plan. |
| Axum, SQLx and deployment policy | Follow mounted middleware and actual driver scopes. No fixed extractor order or generated SQL metadata assumption. Preserve observable precedence, resource bounds, isolation and ambiguous commit recovery. |
| Security, profiling and diagnosis | Preserve negative cases and cost proof. Inspect NSError and logs, ARC retention, first divergent event. No generic performance preference for chaining or for loops. |

[Original checks](https://github.com/Dankosik/production-rust/tree/136e81c089adf1ab898018f05862f4e64b9c57b9/scripts) cover names, links, paired manifests, executable lint diagnostics, code fences and leaks. Keep these functions, add runtime assertions and a disposable package. Keep local marketplace manifests, notice and privacy scope. Omit hosted claims, shell hooks and maintainer identity from the adaptation. A validated local tree does not establish marketplace acceptance.
