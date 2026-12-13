---
name: swift-security
description: >-
  Defensive Swift trust boundaries, credential handling, JWT verification, URLSession egress, storage, archive limits, subprocesses and diagnostic redaction.
license: MIT OR Apache-2.0
---

# Swift Security

Which untrusted value can authorize an effect? Establish a single positive rule before use. Missing, ambiguous, expired or malformed authority must fail closed. Recheck concrete tenant, object and action on replay. Exercise every changed boundary with a negative case.

**Identity.** Use a maintained verifier and separate [token profiles](https://www.rfc-editor.org/rfc/rfc8725) by purpose, allowed algorithms, key source and freshness, issuer, audience, type and time rules. Prove a valid credential from one profile cannot authorize another. Keep credentials in the project's protected storage, such as Keychain on supported Apple platforms. Check access groups, accessibility and lifecycle against the actual threat model.

**Egress.** Separate fixed upstreams from user-selected destinations. Use a single parsed representation. Allow only intended schemes, hosts and ports. Reject ambiguous authorities and userinfo. Validate redirects and resolved addresses, including mapped addresses. Prevent resolution changes between validation and connection. Where the client cannot enforce the destination, use a constrained trusted proxy or reject the route. Preserve TLS and hostname validation. Never forward credentials across an unapproved origin.

**Files and processes.** Confine access to the authorized root at use time, accounting for symlink replacement and archive links. Reject escaping entries and special files. Use executable paths and argument vectors with controlled option positions. Bound bytes, expansion, entry count, depth, time and concurrent work before spending them.

**Diagnostics.** Trace canary data through thrown errors, NSError userInfo and underlying causes, Codable paths, string interpolation, reflection, OSLog privacy, metrics, crash reports and HTTP bodies. Emit only deliberately safe context. A custom description alone cannot protect another logging path. Check captured outputs on success and failure without using real secrets.
