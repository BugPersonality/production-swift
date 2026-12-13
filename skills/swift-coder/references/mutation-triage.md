# Would the suite reject the wrong code?

Map integration diff hunks to production modules and reachable obligations. Establish a clean [executed baseline](../../swift-testing/references/runners.md) with the exact command, including both engines where required. Use disposable sibling directories with independent build products. Bound concurrent workers to actual capacity.

With Muter 17, inspect `muter run --help` and the project configuration. Set executable and arguments to the real test command. For SwiftPM the executable can be `/usr/bin/swift` on macOS with `test` as its first argument. For Xcode preserve workspace, scheme, plan, test action and destination. Ensure scratch paths don't collide across replays. Check excludes and coverage filters. One file-scoped example follows.

```sh
muter run --skip-update-check --skip-coverage --files-to-mutate Sources/Lookup/Limit.swift \
  --operators RelationalOperatorReplacement --format json --output ../report.json
```

This probes one operator. File selection includes unchanged lines and can miss whole kinds of error. Inspect actual locations, applied operators, baseline logs and individual assertion failures. Compare with the diff. For missing operators or unavailable tooling, apply isolated, reversible source mutations in scratch copies and run the same suite. Record exact patches, affected modules and uncovered obligations.

Replacing <= with >= leaves equality untouched. Replacing it with < checks equality but can still leave a gap. A suite with only equal and over-limit inputs kills both mutants while accepting `count == limit`. Which case proves that a smaller value succeeds?

- **Killed** requires the intended product failure. Compilation errors are unviable. A failing baseline invalidates the run.
- **Survived** means inspect reachability. Add a deterministic distinguishing case, prove red under mutation and green on real code. Remove dead branches. Justify equivalents from the contract. For invisible cost changes use a focused measurement.
- **Timed out** means establish whether the case started and retry with adequate capacity. Keep persistent hangs, tool failures and incomplete scopes separate.

Preserve valid tests, locked inputs and public promises. Repair genuine defects separately with regressions. Recheck affected mutants and normal strict checks. Report each disposition and remaining gaps. A score alone cannot discharge the gate.
