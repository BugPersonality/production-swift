# Did the right tests run?

Read the repository's test command first. Record the [target context](../../swift-coder/references/clients.md) including conditional compilation. Preserve unfiltered output. Distinguish discovered identifiers, executed cases, parameters, disabled or skipped cases, expected failures and retries. Compare sorted names with multiplicity before and after revision, per configuration. An unchanged count can hide a replacement.

## SwiftPM

From the package root inspect `swift package describe` and `swift test --help`. Build the production target with `swift build --target Lookup` for a Lookup target. That does not execute its clients. Use `swift test list` on supporting toolchains and copy the real identifier into a regex. For example, `swift test --filter 'LookupTests[./]exactLimit'`. Confirm a named finish and nonzero executed cases. Then run the required suite without that filter. Use the project's release flags, traits, sanitizers and resolver policy as applicable.

Preserve each engine's output. A zero XCTest summary may precede a successful Swift Testing run. Conversely, Swift Testing success cannot account for an absent XCTest bundle. Check enabled libraries and SDK imports. Inspect `--xunit-output` reports against console results before treating them as complete, especially for mixed engines and parameterized cases. List output alone proves discovery only.

## Xcode

Inspect the actual workspace or project with `xcodebuild -list` and the shared scheme with `-showdestinations`, `-showTestPlans` where supported and `-showBuildSettings`. Check the Test action, plan configurations, host app, membership and exclusions. Use real names in a command of this shape. Use `-project` instead for a standalone project and omit a plan only when appropriate.

```sh
xcodebuild test -workspace "$workspace" -scheme "$scheme" -testPlan "$plan" \
  -destination "id=$destination" -derivedDataPath "$scratch/DerivedData" \
  -resultBundlePath "$scratch/Run.xcresult"
```

Use fresh output paths. Narrow via `-only-testing:Target/Suite/testName` with identifiers from the chosen runner, then restore required coverage. Building for testing or enumerating tests proves no execution. Inspect the result bundle's per-destination test tree and failures. On supporting Xcode versions use `xcrun xcresulttool get test-results tests --path "$scratch/Run.xcresult"` and `summary` in place of `tests`. Check installed help or open the bundle in Xcode. Match successful leaf names and iterations to the intended plan. Distinguish macOS, simulator runtime and physical device. Record missing runtimes, signing or CI evidence.

## Negative client

Build the module first. Typecheck a known-good external client in the same environment. Change one expression to the forbidden use and demand a diagnostic at that expression for the intended reason. A missing module, stale binary or unrelated availability failure proves nothing.
