# What does copying promise?

```swift
final class Counter { var value = 0 }
struct Row { let counter: Counter }

let original = [Row(counter: Counter())]
var copy = original
copy[0].counter.value += 1
precondition(original[0].counter.value == 1)
copy[0] = Row(counter: Counter())
precondition(original[0].counter !== copy[0].counter)
```

The array has value semantics. The rows still point to the same object until replacement. Copy-on-write for the buffer cannot protect an object inside it. If this is a snapshot, store the observed number. If it is a live meter, shared identity may be the point. Test a nested mutation and a replacement. A `let` binding prevents reassignment, with no promise of deep immutability.

Use an ordinary value parameter for inspection. Use `inout` for scoped exclusive mutation of a caller's variable. Don't infer persistent address identity from `&`. Keep unsafe pointers within their documented validity. Introduce explicit ownership modifiers for a real lifetime or noncopyable requirement supported by the toolchain.

## Who keeps work alive?

For a finite required save, capture the immutable payload and writer strongly until completion. Give a durable owner responsibility for failures and joining the work. Weakening every capture can silently skip a save. Strong capture cannot guarantee survival of process termination.

For an ongoing subscription diagram owner → handle → closure → owner. A single `guard let self` before an endless loop can retain the owner across every wait. Reacquire only for each required delivery or separate observation from the owner. Provide a real stop path that unregisters, finishes or cancels even with no incoming events. Test stop while idle and after a queued callback. Use `unowned` only with a proven outlives relation.

## When is it finished?

A final release can free memory or dispose a local token with infallible synchronous cleanup. Do not equate last source line with destruction. Use scoped APIs or `defer` for synchronous cleanup on ordinary exits, including throws. A failed flush, transaction outcome or asynchronous close needs explicit completion and a caller that can handle failure. Keep the scarce resource with the [actual work](../../swift-concurrency/SKILL.md) until it really stops.
