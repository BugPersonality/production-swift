# Break the frozen implementation

Read the original contract and diff from the integration base. Add only tests within the assigned existing targets. Preserve production, immutable tests, manifests, schemes, resources and locks. No production fixes or visibility changes.

Use [testing](../../swift-testing/SKILL.md) to challenge each material promise and branch. Read the implementation for likely mistakes. Derive expectations from the contract. Label portable cases and identify internal assumptions. Include the next caller's observation after each relevant exit. Exercise private limits at the narrowest reachable seam.

Format, compile and execute the selected tests with required diagnostics. Preserve genuine red cases. Change an expectation only when the contract disproves it. Return test names, what each failure falsifies, raw results and evidence of the assigned freeze.
