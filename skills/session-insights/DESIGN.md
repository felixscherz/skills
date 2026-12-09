# Session insights

## Full-depth reviews at scale

A full review remains a per-session review even when the session count is large.
For substantial runs, the user approves the coverage and time or cost limit
after seeing the eligible count and a plan. Delegation does not replace that approval.
Bounded ID batches and a coverage ledger let the agent resume incomplete work
without treating an inventory as a review. The ledger follows the same scratch-file
permission as the rest of the workflow.

This decision follows the 2026-12-08 opencode session
`ses_da96bf038ffeb6NqSTkdXbh0fK`, where large batches produced inventories
and the coordinator stopped at a partial report despite the requested full review.
