---
name: swift-dependencies
description: >-
  Choose or upgrade SwiftPM products, Xcode packages, binary targets, macros or plugins. Check tools version, platform support, resolved pins and build-time trust.
license: MIT OR Apache-2.0
---

# Swift Dependencies

What capability is missing from this target today? Check the standard library, deployed SDK, current owners, linked products and resolved graph. A product already available to another target may solve the problem with one explicit dependency. Keep domain policy local.

Read the owning Package.swift or project, workspace resolution file and CI resolver settings. Compare actual tags and supported compilers, minimum platforms, conditional imports, resources and transitive products. A range in a library manifest must work for downstream resolution. Its own Package.resolved cannot impose pins on consumers. For applications update the owning resolution file through the resolver, inspect unrelated drift and verify frozen resolution in CI where required.

For a new package compare maintenance, advisories, license, build time and deployed weight. Inspect executable macros, build plugins, requested permissions, binary origin and checksums as code running across a trust boundary. Keep maintainer tools out of the shipped graph. For forks record upstream revision, local delta, reason and removal condition.

Align coupled packages and [target settings](../swift-coder/references/clients.md) deliberately. Build actual consumers at supported extremes, including host and destination for macros. Report the exact resolved change and any unverified platform. No unapproved additions.
