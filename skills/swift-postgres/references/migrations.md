# Can the previous release still run?

Keep applied history immutable. Expand schema for old and new readers and writers. Backfill resumably in bounded transactions. Check concurrent writes and retry data before switching reads. Delay destructive contraction until rollback and replay no longer need the old form.

Check locks, timeouts and rewrite behavior against the actual PostgreSQL version. For eligible constraints add NOT VALID and validate separately. A concurrent index build needs an appropriate nontransactional runner. Check invalid remnants before retrying. Session advisory locks need a session-affine connection.

For tenant tables verify grants, policies, owner bypass, FORCE ROW LEVEL SECURITY where required, views and privileged functions. Test both visibility and write checks with a non-bypass application role. Validate fresh creation, upgrade with existing rows, rollback-compatible clients and schema parity on a real database.
