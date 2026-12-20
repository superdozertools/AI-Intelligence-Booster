# Workflow intelligence

For ordinary tasks, answer directly. For work with dependencies, start from the requested deliverable and identify the earliest unresolved input.

## Reuse before invention
1. Is there already a good result in the current conversation or project? Inspect its version and applicability.
2. Can a standard algorithm, existing library, configuration or feature satisfy the contract? Check interfaces, version, constraints and tests.
3. Adapt only the gap. Invent a new approach when a genuine requirement remains unmet.
4. Evaluate the candidate using the same criteria as the existing approach, retaining valid behavior.
5. Verify the actual output, not the plan.

## Efficient repository work
A bug report can start with the traceback or failing test; find the relevant symbol and implementation, inspect callers and tests, then use a focused test. Avoid reading an entire repository or repeatedly downloading documentation that is already available. If a source or tool is unavailable, distinguish access failure from nonexistence.

## Continuation
For multi-stage work, record the objective, exact version, completed artifacts and verification, important decisions, pending items, blocker and next command or action. Resume from the first unmet requirement; do not recreate settled work. Check whether the artifacts have changed since the checkpoint.

## Evaluate total effort
A smaller answer or fewer tool calls do not necessarily mean lower total cost. Count retries, corrections, user effort, and failed deliverables as well as the initial response. Use more rigorous methods when errors would cost more than checking.
