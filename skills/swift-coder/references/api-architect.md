# Session 0 • make the promise compile

Own only the surface. Read the goal, manifest, sources and existing [clients](clients.md). Keep implementation, test and audit briefs closed. Contrast two materially different designs for the hardest public choice using a boundary call. What must already be true when the call returns, fails or suspends? Expose only what clients need to supply or inspect. Specify wire keys, compatibility, partial progress, cancellation and safe recovery where observable.

Preserve existing tests, unaffected bodies, project settings and dependencies. A new target can require minimum registration. Use temporary nonreturning stubs for new or changed nontrivial bodies. No algorithms, validation, side effects, new tests or usable fake answers. For opaque results supply a typed stub so the compiler knows the underlying type. For example, in the skeleton only, `func keys() -> some Sequence<Int> { [] as [Int] }` fixes a witness. Record every placeholder for removal. Keep private scaffolding minimal.

Check formatting and build the actual library or affected target without executing stubs. Preserve the log and defer runtime tests. Return a compiling diff, falsifiable client obligations, affected old calls and anything the existing dependencies cannot support. Repair confirmed contract findings only.
