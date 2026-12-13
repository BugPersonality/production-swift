# Audit the green change in session

## Step 1

Which wrong implementation would still pass? Read from the entry point through touched state. Try equality at a bound, invalid representation before allocation, failure after a first write, a cancelled waiter or a replaced owner as relevant. Check the returned outcome and what remains for the next caller. Reproduce each real defect, keep the regression, fix the cause and restore green. Report evidence. Stop here for a Step 1 assignment.

## Step 2

Only on the short path, after Step 1 is green. Read the call and its exits as the next owner. Remove needless machinery if that makes the decision easier to see. Preserve effect order, lazy work, failure distinctions, bounds and tests. Leave clear lines alone. Recheck formatting, build, diagnostics and affected behavior after any edits. Report what changed or why nothing earned a revision.
