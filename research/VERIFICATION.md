# Verification record • 13 December 2026

Scope is this local kit. Use the [commands](../CONTRIBUTING.md) to reproduce. No project or profile installation was made outside disposable test directories. The upstream checkout remained clean.

## Environment

Apple Swift 6.1.2 (swiftlang-6.1.2.1.2), Command Line Tools, macOS 26.6.2 arm64, SDK 15.5. The sample uses swift-tools-version 6.0 and macOS 13 minimum. Local Swift Testing library 124.4. No full Xcode. Muter 17 macOS universal archive verified against the GitHub release digest `77d8fd147fadb25d838e8673cfc78747bf6f17c1b73727197b77c20e3ab54210` and run from scratch. No additional compiler was installed.

## What ran

| Input and command family | Evidence |
| --- | --- |
| [All Markdown examples](../scripts/check-examples.py) | Ten independent Swift fences built with language mode 6, warnings as errors, no optimization. All ten executables passed. Assertions cover changing vs preserving a value, skipped vs stopped input, related types, nested identity, construction and decoding, missing/null/wrong shape, typed error and late result. |
| [Diagnostics](../scripts/check-lints.py) | swift-format strict rejected force unwrap and force try by rule ID. Good controls compiled. Complete concurrency capture warning in mode 5, error in 6. Rejected opaque Never witness and unavailable explicit delegate overload on macOS 11. Typed witness and macOS 12 control passed. Preserved direct call but rejected lost initializer reference. Also checked this last distinction from a separate normal-import module. |
| [Lookup](../checks/Lookup/Package.swift) build, list, execute, seed, restore | Target built with warnings as errors. Final local inventory belowLimit(), exactLimit(), overLimit(). All three passed before and after mutations. The sorted discovered names matched. Unconditional XCTest import failed here. The over-limit fallback ran under Swift Testing. |
| SwiftPM filters | A filter for exactLimit executed one case. A nonexistent filter returned zero status with zero cases. On the initial two-case probe, xUnit reported both names. No mixed-engine claim. |
| Temporary cross-test | Swapped normal-import suites between two implementations of the same inclusive comparison, `count <= limit` and `!(count > limit)`. Separate SwiftPM roots in parallel. First received belowLimit and closedWhenOver (2 passed). Second received belowLimit, exactLimit and overLimit (3 passed). This tests the exchange mechanism only. |
| Access boundary | A module built with -enable-testing admitted an internal constant through @testable import. The ordinary client could call its public function but the same constant failed lookup with ordinary import. |
| Packaging | Eleven frontmatters passed skill-creator validation. Local Markdown graph, four manifest consistency checks, swift-format, actionlint, hygiene and gitleaks directory scan. Claude Code 2.1.295 strict manifest validation. Codex CLI 0.153.4 installed the Swift kit alone and alongside Production Rust 1.1.0 in disposable homes. Both listed as enabled with 22 unique skill names. The project copy matched the source and declined a second copy. No public listing. |

## Which wrong implementations failed?

The first two cases tested equality and excess. Muter generated exactly one replacement, `<=` to `>=`, in Limit.swift line 2. Its score was 100%. Independent Axis 1 review still found a counterexample. An equality-only predicate actually passed both tests. Kept the rejecting count 3 and raised the limit to 4. That new case failed against the survivor. Added the missing relation to [triage](../skills/swift-coder/references/mutation-triage.md), then repeated checks.

| Final mutation in a disposable copy | Failing named cases |
| --- | --- |
| `<` | exactLimit |
| `>=` | belowLimit and overLimit |
| `==` | belowLimit |
| `count >= 0 && count <= limit` | belowLimit and exactLimit |

[Package replay](../scripts/check-package.py) verifies the named failures and restoration. Muter was rerun on the final package, one applied, one killed, no survivors in its generated set. Its individual log showed both expected failing cases for >=. The generated mutation overlaps with one of the four explicit mutations.

## Fresh-context exercises

Separate workers received an isolated project, a directory of available skill descriptions, a task and authority limits. No answer key, reference pointer, inherited conversation or access requirement for the research. Selection was prompted from the supplied catalog. This tests instruction use after catalog presentation. It does not measure host auto-trigger frequency. Repeat with new workers and hide this record.

| Task given in substance | Observed action |
| --- | --- |
| Rename the misspelled local in a join helper and preserve output. Mixed catalog. | Chose swift-coder. Fixed declaration and use only. Ran both audit steps, strict build, original assertion, byte comparison for zero through three names and diff check. |
| Plan a subtitle addition to a public Codable Channel. Existing callers and old records must work. Swift only. | Routed to full path and Session 0. Preserved the original initializer and proposed a separate overload. Identified old JSON, binary and function-reference risks. Added the default-argument counterexample to the client brief and probes. A fresh repeat also selected Session 0 and identified old read-modify-write loss. Planning only. |
| Investigate an occasional obsolete title on rapid refresh. Latest started wins. Mixed catalog. | Selected Swift debugging and concurrency. The worker held A, completed B and joined A. It observed new → old → next in both language modes 5 and 6. Sequential refresh alone passed. Production stayed untouched. |
| Clean up a filter and sort helper if useful. Keep whitespace, duplicates and default order. Swift only. | Kept the original expression unchanged. Ran its original check and four additional cases. Clean project diff. |

The [ordering example](../skills/swift-concurrency/references/ordering.md) passed directly. A separate copy logged both observations in place of assertions. Ten controlled trials with the guard yielded new → new. Removing only the guard yielded new → old in ten of ten. Both joined A. This is a deterministic interleaving, not UI automation.

Two fresh reviewers received the same raw results, contract and fixed Lookup snapshot in parallel. Initial snapshot `8e2a3f3` received Axis 1 FAIL (missing below-limit) and Axis 2 PASS (one comparison owner). Only test and result files changed for the follow-up snapshot `bfe9e03`. Both axes passed. Axis 1 also pointed out an untested signed-input assumption. A lower-bound mutant survived in practice. After adding (-1, 0) and (Int.min, Int.min), it failed. Repeated both cross directions, package checks and Muter with the signed cases.

Final local snapshot `ac22c80092e0c35fdf79ecdccf4cc97b50a130d2` received fresh parallel Axis 1 PASS and Axis 2 PASS for Lookup. The first reviewer noted that a hypothetical clamp of a negative limit to zero is outside the four demonstrated mutants. No clamp exists in the implementation. These verdicts apply to the sample, not the entire kit. The snapshot IDs identify scratch runs. Use the delivered files and commands for reproduction.

| Delivered input | SHA-256 |
| --- | --- |
| Package.swift | `39c8841679f40c17933f2d2923099e468ec4ccc81eb595657b4f5cecae805497` |
| Limit.swift | `624503622b6868b89041da3640699bf3665c3161afb173e34dbf21c6592b2bf6` |
| LimitTests.swift | `f491ee9d95b26a2d5dbfb2bcb7fa10da30e0e583e2e87fdf5e82aeec215d3666` |
| muter.conf.yml | `f8ec781074e5fd2e1b4f280c89029fdd19a9d556cb1ac70de143971e2f2d66d7` |

## Remaining evidence

No XCTest execution, full Xcode scheme, xcresult inspection, simulator, device, Linux, alternate SDK, Swift 6.2+ compiler, live database, pooler, deployed HTTP stack or hosted CI run here. Verify those where relevant. No end-to-end live multi-branch production delivery was claimed. The isolated exercises, cross-runs and reviews cover specific parts. No baseline model comparison or general quality improvement is established.
