# Which client still compiles?

Read the actual compiler invocation for each affected target and build configuration. Use SwiftPM's verbose build or Xcode build settings and logs. Verify both the oldest supported client and the current consumer. Record separately:

- Toolchain and compiler version, swift-tools-version and manifest APIs, target language mode, enabled upcoming features and strict concurrency checks. A Swift 6 compiler can build a Swift 5 target.
- Default actor isolation and explicit annotations. In 6.2-capable targets check `NonisolatedNonsendingByDefault` separately from default MainActor inference. An unannotated async function is no reliable promise of background execution.
- SDK, destination triple, deployment floor, availability and actual overload. `canImport` cannot prove runtime availability. Check `#if compiler` versus `#if swift`, compile-time platform branches and runtime availability guards independently.

Use an external client with normal import. Recompile existing calls involving labels, defaulted parameters, overload inference, trailing closures, generic constraints, access, protocol witnesses, isolation, Sendable captures, typed errors and availability. Adding an overload can make a previously valid literal ambiguous. Check Objective-C selectors and generated headers when exposed. Document any intended break and migration.

A defaulted second parameter may preserve `Channel(title: "Reading")` while losing `let make: (String) -> Channel = Channel.init(title:)`. Compile both forms. Keep the original entry point when clients need it.

For distributed libraries inspect the emitted interface, library evolution settings, resilient enums, frozen layouts and inlinable code. Recompiling tests alone cannot prove binary compatibility. For persisted or exchanged data test old bytes with the new reader and new bytes with supported old readers. Include read-modify-write through an old client when it must preserve unknown fields. Inspect names, defaults, dates, units and unknown values independently of source compatibility.
