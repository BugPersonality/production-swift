# Contributing

Start with the incorrect decision a skilled agent might make. Give one rule a single owner and point to it at the moment it matters. Preserve role isolation. A shorter instruction that drops a necessary gate is a regression. Add a check for deterministic failures and demonstrate the bad case with the real tool.

## Verify the kit

Run from the root with Python 3.10+, PyYAML (provided here by uv), Swift 6.1.2 with SwiftPM and swift-format, macOS SDK 15.5 and gitleaks. CI uses the selected runner toolchain and may expose version drift. Swift fences are complete independent programs compiled in Swift 6 mode without optimization. Use exactly three backticks and the lowercase swift tag. State behavioral claims with executable checks. The negative language and formatting probes are intentionally invalid only in their assigned context.

```sh
uv run --with pyyaml python scripts/check-skill.py
swift format lint --strict --configuration lints/.swift-format --recursive checks/Lookup
python3 scripts/check-lints.py
python3 scripts/check-examples.py
python3 scripts/check-package.py
python3 scripts/check-leaks.py
actionlint .github/workflows/check.yml
claude plugin validate .claude-plugin/plugin.json --strict
claude plugin validate .claude-plugin/marketplace.json --strict
```

The link check covers local Markdown links and simple heading fragments. Use direct links. Review external references separately. The hygiene check invokes gitleaks when available. Run `gitleaks dir --redact .` explicitly for a required secret gate. Check actual test discovery and execution in the logs. The package uses XCTest for one case when importable and Swift Testing otherwise. The fallback does not verify XCTest.

## Run Muter separately

Use [Muter 17](https://github.com/muter-mutation-testing/muter/releases/tag/17) on macOS. Its working copy and logs live beside the package, so use a fresh scratch parent. This run exercises one real operator. The package check above also seeds strict inequality, equality only and an unauthorized lower bound on signed inputs.

```sh
(
  set -eu
  scratch=$(mktemp -d)
  cp -R checks/Lookup "$scratch/"
  cd "$scratch/Lookup"
  muter run --skip-update-check --skip-coverage --files-to-mutate Sources/Lookup/Limit.swift \
    --operators RelationalOperatorReplacement --format json --output ../report.json
  jq -e '.totalAppliedMutationOperators == 1 and .numberOfKilledMutants == 1' ../report.json
  printf 'Inspect the baseline and failed assertion in %s\n' "$scratch"
)
```

Read the failing test log and confirm over-limit admission failed for the intended reason. A nonzero mutant count is essential. For actual projects use the [triage brief](skills/swift-coder/references/mutation-triage.md).

For behavior-sensitive changes, rerun the affected [fresh-context exercises](research/VERIFICATION.md). Review content and actual actions. Avoid tests of prompt wording. Keep test evidence out of agent discovery.
