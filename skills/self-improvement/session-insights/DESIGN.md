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

## One scope gate, not many (2026-12-18)

The skill had grown a wait or a permission for nearly every step:
a nine-point scope interview before any metadata was read,
permission for a pilot's content, for scratch files, for the ledger,
and long cautions on how to read evidence.
It was the most cautious skill in the repository
and contradicted its neighbours:
`recall`, `reflect`, and `make-into-a-skill` read the same session stores
without such a ceremony.
It also flagged waits the user always approves as candidates to remove,
while being made of them.

Now one gate guards session content:
the scope, proposed with defaults and confirmed by the user,
with exclusions always asked about.
The approval of a full-depth run and its limit stays,
since it answers the failure above.
Scratch files go in the session's scratch directory by default.
How to reach the stores lives in `recall`'s `references/sessions.md`,
which already owned it,
instead of a second copy of the opencode schema here.
This came from a review of the skills for over-caution,
not from an observed failure.
