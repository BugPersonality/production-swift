---
name: swift-performance
description: >-
  Measure Swift release latency, throughput, memory, ARC and copy-on-write costs, startup or main-actor stalls before optimizing.
license: MIT OR Apache-2.0
---

# Swift Performance

What would make you revert this change? Define a workload, resource bounds, baseline and decision threshold. A faster handler can still deliver a slower last byte.

Repeat optimized builds on comparable hardware with identical inputs, warmup, compiler, flags and dependencies. Include spread and profiler overhead. Separate throughput, tail latency, first frame, main-actor occupancy, peak footprint and retained heap. Use symbolized samples, Instruments or the deployment profiler to identify the dominant work. Simulator timing alone cannot establish device performance.

- Time the first write to shared storage as well as a unique buffer. Inspect ARC traffic, bridging and retained slices before replacing a value with shared identity. A tiny ArraySlice may keep a large allocation alive.
- Count traversals and intermediate arrays. Lazy evaluation can repeat work or delay effects. A single-pass sequence may be exhausted. Measure representative sizes before fusing a clear pipeline.
- Inspect generic specialization, existential dispatch and binary growth in the optimized client. An inlinable public body exposes implementation constraints. Weigh build time and evolution cost.
- Include queueing, cancellation, draining and teardown in load tests. Check bounds and work under locks, including last releases. Never trade away admission or backpressure.

Keep the simpler correct form if the measured benefit is inconclusive. Report static suspicions as hypotheses.
