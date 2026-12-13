# The second response arrives first

Two reads miss the same cache entry. If either value is interchangeable and there is no invalidation, look again after fetching and use the resident value if present. Publish a new entry only when still empty. A cache supporting invalidation needs to distinguish an empty slot from one cleared during the fetch. Coalescing identical work adds a separate policy for a departing waiter.

A latest-only screen has a different rule. Even identical query text can represent a new intent. Here the owner admits a fresh request and compares identity before publishing. The suspended operation does not cooperate with cancellation.

```swift
@MainActor
final class Results {
  private final class Request {}
  private var current: Request?
  private(set) var text = ""

  func refresh(_ load: () async -> String) async {
    let request = Request()
    current = request
    let response = await load()
    guard current === request else { return }
    text = response
  }
}

@MainActor
func exercise() async {
  let results = Results()
  let (starts, signal) = AsyncStream<CheckedContinuation<String, Never>>.makeStream()
  let first = Task {
    await results.refresh {
      await withCheckedContinuation { pending in
        signal.yield(pending)
      }
    }
  }
  var events = starts.makeAsyncIterator()
  guard let pending = await events.next() else { preconditionFailure("Missing first load") }
  signal.finish()
  await results.refresh { "new" }
  precondition(results.text == "new")
  pending.resume(returning: "old")
  await first.value
  precondition(results.text == "new")
}
await exercise()
```

Delete the identity guard. Only the final observation should fail. Joining the first task distinguishes a discarded result from one that has not arrived yet.

Here admission means entry into refresh. If a synchronous tap defines order, assign identity at the tap before launching tasks. Gate errors, loading flags and cleanup too. Invalidate on explicit stop when required. An existing version or task identity can already prove ownership. Cancellation saves work when supported. It cannot alone order two uncancelled successes.
