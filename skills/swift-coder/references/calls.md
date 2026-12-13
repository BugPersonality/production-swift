# Read the use aloud

`move(2, 5)` leaves direction to memory. `move(from: 2, to: 5)` gives each Int a role. `contains(element: value)` usually adds nothing over `contains(value)`. Prefer a label that completes the phrase. Keep familiar conventions and evaluate overloads with inferred literals and trailing closures. A property that must scan a collection deserves a cost note or a more explicit operation.

## Which value changes?

```swift
var names = ["Bo", "Al"]
let preview = names.sorted()
precondition(names == ["Bo", "Al"] && preview == ["Al", "Bo"])
names.sort()
precondition(names == preview)
```

For an action, try a verb for mutation and its participle for a new value. For a noun use the library's `union` and `formUnion` pattern. Offer only the operations clients need. Mutation of a class instance need not say `mutating`. Make it clear in the call. If a throwing comparison must leave order untouched, sort a separate result and assign only on success.

## Are we transforming values or performing work?

```swift
let lines = ["3", "bad", "1"]
let accepted = lines.compactMap { Int($0) }.sorted()
precondition(accepted == [1, 3])
```

That is a complete solution when rejection means “skip it” and order is by value. Now require original order, a committed prefix and the first rejected position. A side effect in `compactMap` hides when work stops.

```swift
let lines = ["3", "bad", "1"]
var written: [Int] = []
var rejected: Int?
for (offset, line) in lines.enumerated() {
  guard let number = Int(line) else {
    rejected = offset
    break
  }
  written.append(number)
}
precondition(written == [3] && rejected == 1)
```

An offset counts iterations. It need not be a valid collection index. Keep explicit effects in order, including fallback evaluation and each possible suspension.

## What freedom does the consumer use?

Use the concrete type when it is already the right vocabulary. Pass a closure for one varying operation. Name a protocol when several operations must obey a shared law or contain an actual dependency. Put customization points used through a generic constraint in protocol requirements. An extension-only method can resolve differently through a concrete type.

```swift
func firstPair<C: Collection>(_ left: C, _ right: C) -> (C.Element, C.Element)? {
  guard let a = left.first, let b = right.first else { return nil }
  return (a, b)
}
let pair = firstPair([1], [2])
precondition(pair?.0 == 1 && pair?.1 == 2)
```

Here `C` also forces identical containers. If a slice and an array should work together, keep only the element relationship.

```swift
func firstPair<T>(_ left: some Collection<T>, _ right: some Collection<T>) -> (T, T)? {
  guard let a = left.first, let b = right.first else { return nil }
  return (a, b)
}
let pair = firstPair([1], [0, 2].dropFirst())
precondition(pair?.0 == 1 && pair?.1 == 2)
```

Each `some` input is independently chosen by the caller. A `some` result hides one implementation chosen by the callee per generic specialization. Use `any` when the concrete type can vary at runtime, for instance in heterogeneous storage. Opening one existential for a generic call doesn't recover equality between unrelated erased values. If the consumer only needs two Int arrays, stop there.
