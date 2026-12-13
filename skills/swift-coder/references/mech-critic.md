# Can this implementation break its promise?

Read the contract, snapshot, manifest, diff and relevant callers cold. Stay read-only. No builds, tests or edits. A separate test author may still be working.

Trace a reachable input or interleaving to an observable violation. Look at allocation before bounds, effects before validation, actor state after suspension, claims on cancellation, double callbacks, lost error distinctions, cleanup and delayed publication. Include complexity only with an actual unbounded path or broken budget.

Report file and line, trigger, expected and actual consequences, smallest correction and regression target. Exclude taste and behavior-preserving revisions. A clean report is valid.
