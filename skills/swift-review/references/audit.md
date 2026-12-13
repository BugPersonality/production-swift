# Follow the caller

Read the changed unit in [its Swift context](../../swift-coder/SKILL.md) and its real callers. A hunk can omit a default, extension, generated initializer or transaction scope. Use source proof when sufficient. Leave speculative builds to the verification owner.

For each relevant boundary, ask what the next caller sees.

- Can a client in the oldest supported target still name the overload, satisfy isolation and decode prior bytes? Does an internal test import conceal lost access? Can a decoder or later mutation forge a checked value?
- Can an older request clear a newer error, spinner, claim or permit? Who finishes a stream when nobody polls again? What does a copied value still share?
- Can a replay cross tenants? Does an invalid request displace valid cached state? Can a lost commit reply trigger a second write? Read the actual middleware, queries, roles and error mapping.
- Can a diagnostic leak the rejected input through an underlying error? Does the credible worst case allocate before admission, or block an executor while waiting for work that needs it?

Open only the touched specialist from the coder table. In a standalone audit, declare missing caller evidence instead of inventing a contract.
