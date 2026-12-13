# Production Swift

Eleven English Agent Skills for writing, changing and reviewing Swift in libraries, Apple applications and services. Start with the caller. A clear three-line function can be the finished design.

An independent adaptation of [Production Rust](https://github.com/Dankosik/production-rust/tree/136e81c089adf1ab898018f05862f4e64b9c57b9). No preferred framework or architecture.

## Installation

Clone the repository with an account that has access. Choose one installation method below.

```sh
gh repo clone BugPersonality/production-swift
cd production-swift
```

### Codex CLI

Run these commands from the cloned directory with a Codex CLI that supports local marketplaces. Keep the checkout in place as the marketplace source.

```sh
codex plugin marketplace add "$PWD"
codex plugin add production-swift@production-swift
codex plugin list --marketplace production-swift --json
```

Check that `production-swift` is enabled. Open a new Codex session in your Swift project and try one of the [sample requests](#give-it-work).

### Claude Code

From the clone, run `claude --plugin-dir "$PWD"` for a single session. To start in a different project, use the absolute path to this clone instead of `$PWD`.

### Project-local Agent Skills

For a project with an Agent Skills host, copy the **whole set** into its repository skill directory. Run from this directory, replacing the project path. The example refuses to replace an existing skill.

```sh
project=/absolute/path/to/your/project
(
  set -eu
  test -d "$project"
  dest="$project/.agents/skills"
  mkdir -p "$dest"
  for skill in skills/swift-*; do
    test ! -e "$dest/${skill##*/}" && test ! -L "$dest/${skill##*/}" || exit 1
  done
  cp -R skills/swift-* "$dest/"
)
```

Open a new session in that project. Keep the folders as siblings so relative links resolve. To remove, delete only the copied folders. No hooks, server, compiler plugin or agent launcher is required. The research, checks and lints are maintainer material. Only skills belong in the prompt catalog.

The manifests describe local sources only. A host must support fresh isolated workers for the full [pipeline](skills/swift-coder/references/pipeline.md). When a gate cannot run, report its missing evidence.

## Give it work

Try “Rename this private local without changing output”, “Add an optional field while keeping old clients working”, or “Find out whether a previous refresh can still publish after this one.” With bare skills, explicitly request `$swift-coder` or `$swift-review` when needed. Use the host's displayed qualified name in a plugin. Swift names are distinct from the Rust kit, including craft. In a mixed project select the language of the affected client.

| Start here | Decision |
| --- | --- |
| [swift-coder](skills/swift-coder/SKILL.md) | Change or refactor Swift, from a local edit to a public contract |
| [swift-engineering-craft](skills/swift-engineering-craft/SKILL.md) | Choose an owner and decide whether a seam earns its cost |
| [swift-dependencies](skills/swift-dependencies/SKILL.md) | Pick a product, package or minimum toolchain |
| [swift-concurrency](skills/swift-concurrency/SKILL.md) | Decide who can still publish or release after suspension |
| [swift-http-api](skills/swift-http-api/SKILL.md) | Interpret client responses and protect route contracts |
| [swift-postgres](skills/swift-postgres/SKILL.md) | Scope a lease, migrate or reconcile a write |
| [swift-security](skills/swift-security/SKILL.md) | Check authority, limits and confidential data |
| [swift-performance](skills/swift-performance/SKILL.md) | Establish where time or memory goes |
| [swift-testing](skills/swift-testing/SKILL.md) | Make a wrong implementation fail |
| [swift-debugging](skills/swift-debugging/SKILL.md) | Locate the first divergent event |
| [swift-review](skills/swift-review/SKILL.md) | Give independent evidence on two axes |

## Evidence

See [verification commands](CONTRIBUTING.md), [local results and limits](research/VERIFICATION.md), [source comparison](research/PORT.md) and [Swift evidence](research/SWIFT.md). The optional [formatter rules](lints/.swift-format) are a starting point for reviewed production paths. Merge with an existing policy deliberately.

[Privacy](PRIVACY.md) · [Attribution](NOTICE) · [MIT](LICENSE-MIT) or [Apache-2.0](LICENSE-APACHE)
