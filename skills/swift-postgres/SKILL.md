---
name: swift-postgres
description: >-
  Swift database access, PostgresNIO or ORM transactions, pool leases, tenant RLS, uncertain commits, retries and online migrations.
license: MIT OR Apache-2.0
---

# Swift PostgreSQL

Which connection executed the query, and who can tell whether a disconnected write committed? For schema changes read [migrations](references/migrations.md).

Use the project's scoped connection and transaction APIs. Pass the transaction-bound client through every nested query. A convenience call on the outer pool may escape both rollback and tenant policy. Bind values and explicitly map allowed SQL identifiers. For repeated tenant operations expose a scoped capability that can be constructed only after successful admission. Restrict its lifetime and prevent escaping cursors or tasks.

With transaction pooling set context on the same connection inside the explicit transaction, for example `SELECT set_config('app.tenant_id', $1, true)`. Never rely on session state surviving or resetting between leases. Verify missing scope fails closed, cross-tenant reads and writes fail and the next tenant can reuse the backend safely. Test as the actual application role through the deployed pool mode.

Wait for application-level admission before checking out scarce connections. Keep unrelated network I/O outside the lease. Bound checkout, queries and lock waits to the remaining request budget. Retain the driver's lifecycle owner until drain. Releasing a connection and completing a request are different events.

## Can this operation be replayed?

Capture a stable operation ID before starting. Commit the effect and replay record atomically. Check preconditions before touching caches. If a stale read is unacceptable, coordinate publication with the authoritative commit and keep an owner able to reconcile after disconnect.

- **Confirmed rejection or rollback.** Retry a whole safe transaction for known transient failures such as serialization failure or deadlock, with bounded attempts and deadline. A constraint failure may require changed input.
- **CommitUnknown.** A lost reply, cancellation or timeout after sending COMMIT can leave the outcome unknown. Check the driver's actual phase and server evidence. Reconcile by operation ID on the authoritative store before replay. A temporarily missing record may still be in flight. Preserve uniqueness and prevent duplicate external effects.

Prove rollback, contention, ambiguous outcomes and tenant isolation with a real engine. Mark missing pooler or disconnect evidence pending.
