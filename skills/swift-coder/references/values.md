# What can the caller do next?

An empty search result is ordinary. Use Optional for a single missing value. Use `init?` if all invalid inputs mean the same thing. Throw when the caller can act on the reason. Keep a plain Boolean for an independent fact and a tuple for a local pair. If states exclude one another, put each state's data on its enum case. Switch over owned cases explicitly. Deal deliberately with future cases from evolving libraries.

## Who can create an invalid value?

A validating initializer beside synthesized Decodable can leave a second entrance. For a single integer on the wire, reject the same invalid values at both entrances and keep the result immutable.

```swift
import Foundation

struct PageSize: Decodable {
  let value: Int

  init?(_ value: Int) {
    guard (1...100).contains(value) else { return nil }
    self.value = value
  }

  init(from decoder: any Decoder) throws {
    let container = try decoder.singleValueContainer()
    let raw = try container.decode(Int.self)
    guard let size = Self(raw) else {
      throw DecodingError.dataCorruptedError(in: container, debugDescription: "Invalid page size")
    }
    self = size
  }
}

let decoder = JSONDecoder()
let page = try decoder.decode(PageSize.self, from: Data("100".utf8))
precondition(page.value == 100 && PageSize(0) == nil)
do {
  _ = try decoder.decode(PageSize.self, from: Data("101".utf8))
  preconditionFailure("Accepted an invalid size")
} catch DecodingError.dataCorrupted {
}
```

Keep the real wire shape. An object needs its own keyed encoding. Trace memberwise construction, database loads, property setters and later updates. Validate a proposed replacement before changing the current value. Check bounds before allocation and use exact conversions or reporting arithmetic for untrusted sizes.

## Does missing mean clear?

```swift
import Foundation

enum SwitchEdit: Decodable, Equatable {
  case keep, clear, set(Bool)
  private enum Key: String, CodingKey { case enabled }

  init(from decoder: any Decoder) throws {
    let input = try decoder.container(keyedBy: Key.self)
    if !input.contains(.enabled) {
      self = .keep
    } else if try input.decodeNil(forKey: .enabled) {
      self = .clear
    } else {
      self = .set(try input.decode(Bool.self, forKey: .enabled))
    }
  }
}
func edit(_ text: String) throws -> SwitchEdit {
  try JSONDecoder().decode(SwitchEdit.self, from: Data(text.utf8))
}
let edits = try [edit("{}"), edit(#"{"enabled":null}"#), edit(#"{"enabled":false}"#)]
precondition(edits == [.keep, .clear, .set(false)])
do {
  _ = try edit(#"{"enabled":0}"#)
  preconditionFailure("Expected a Boolean")
} catch DecodingError.typeMismatch {
}
```

If omission and null have the same meaning, `decodeIfPresent` is sufficient. When unknown keys must fail, inspect raw keys before filtering them through a fixed CodingKeys enum.

## Which failure deserves a name?

```swift
enum ResizeError: Error, Equatable { case outsideRange(Int) }

func resized(to value: Int) throws(ResizeError) -> Int {
  guard (1...100).contains(value) else { throw .outsideRange(value) }
  return value
}
do {
  _ = try resized(to: 0)
  preconditionFailure("Expected rejection")
} catch {
  precondition(error == .outsideRange(0))
}
```

Typed throws earns its constraint when clients rely on a stable closed failure set. Prefer ordinary throws when new causes or cancellation must propagate. Use Result to store or deliver an outcome later. A partial write may require `stopped(written:reason:)` with a resume position even if the operation also has an all-success case. Preserve the rejected value if the caller needs it to retry and can safely hold it. Keep confidential payloads out of descriptions.

Map errors where remedies change. Keep safe context and the underlying cause for diagnosis without rendering it twice. Avoid `try?` where absence, cancellation and corrupt input require different responses. Check the effect already visible before promising rollback.
