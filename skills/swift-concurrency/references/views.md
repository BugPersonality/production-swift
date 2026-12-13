# What survives the view?

Locate the source of truth. A view recreating a value is different from the identity that owns its storage. In an Observation-based SwiftUI target, state can own an observable model, a child can read the supplied instance and a binding can grant intentional edits. In an existing ObservableObject design distinguish StateObject ownership from ObservedObject input. Check framework availability before changing either. In UIKit trace the controller, reuse and observation token directly.

Isolate presentation mutations consistently, often on MainActor. Observation alone provides no synchronization. Keep blocking decode and expensive transforms off the UI executor using the project's supported execution model. Inspect the effective isolation of closures and async callees.

For view-scoped work, a SwiftUI task keyed by the actual input can participate in lifecycle cancellation. Check what happens when the view disappears, the identifier changes or an inner unstructured task escapes. Revoke stale publication before replacing a task. A save that must finish belongs to a longer-lived owner with a result path. See [capture lifetime](../../swift-coder/references/ownership.md).

Exercise fast replacement, disappearance during a wait and a late failure. Observe the model's final value and loading state, then verify the visible result on the required destination.
