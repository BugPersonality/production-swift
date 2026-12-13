---
name: swift-http-api
description: >-
  Swift URLSession clients and server routes, authentication precedence, body limits, idempotency, conditional requests, streaming and wire compatibility.
license: MIT OR Apache-2.0
---

# Swift HTTP API

What will the client actually observe? Read the mounted stack and the consumer. A URLSession call returning data can still carry an HTTP error. Inspect HTTPURLResponse, contracted status, headers and content type before choosing a decoder. Handle empty successes and non-HTTP responses deliberately. Streaming or transport limits may be necessary before materializing Data. Content-Length alone cannot bound decoded bytes.

**Admission.** Verify credentials and object permissions at the contracted point before protected decoding or work. Test malformed input with absent credentials on the assembled route, including method and fallback handling where protected. Preserve documented distinctions among malformed credentials, challenge (401 with appropriate WWW-Authenticate), forbidden, concealed and missing resources. Preserve Allow on 405. A middleware declaration alone cannot prove ordering.

**Representation.** Bound framing, decompressed bytes and domain sizes. Keep omitted, null and malformed [values](../swift-coder/references/values.md) distinct where required. Normalize framework and application errors into the documented safe format, such as [Problem Details](https://www.rfc-editor.org/rfc/rfc9457). No raw decoder, driver or credential details. Compare OpenAPI or fixtures against actual routes and supported upgrade and rollback clients.

**Replay.** Reauthorize. Scope operation keys to caller, tenant, method, route and request semantics including preconditions. Distinguish an in-progress duplicate from key reuse with different input (409 and 422 where contracted). Atomically store durable outcomes with the [write](../swift-postgres/SKILL.md). No cache eviction on rejected input. Follow [HTTP precondition order](https://www.rfc-editor.org/rfc/rfc9110.html#section-13.2), including missing resources, tag lists, wildcard and strong If-Match versus weak If-None-Match comparison.

**Streaming.** After headers, an error cannot change status. Use the agreed terminal event or close. Tie body ownership to disconnect, producer capacity to actual termination and idle deadlines to an independent clock. Exercise a stalled reader and disconnect over loopback. Apply [egress policy](../swift-security/SKILL.md) to redirects and retries.
