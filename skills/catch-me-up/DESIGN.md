# Design: catch-me-up

## The idea

I leave an agent working and come back
without the context it built up.
The reply should get me back into the session
and let me answer every open decision from it alone,
without scrolling back.

## Decisions

- **The whole session, not since my last message.**
  The skill first caught me up only from my last message,
  assuming I remembered that much.
  I often do not remember my last message,
  or why the session started,
  so the reply now opens with the goal of the session,
  and closes the story with where it stands against that goal.
  To keep a long session short,
  it drops work that a later change replaced.
  (2026-12-18, my request in Claude Code.)
- **No neighbour names in the description.**
  The description no longer sets boundaries
  against `handoff` and `session-insights`;
  it routes on its own trigger phrases.
  (2026-12-18, my request.)
- **Short, without cautious guidance.**
  The skill holds the shape of the reply
  and what counts as my decision.
  Guidance a capable agent follows anyway
  is left out:
  that the turn is read-only,
  what counts as my message,
  not inventing decisions,
  plain wording,
  and the finer points of each decision
  (what would make the pick wrong, what has to happen first).
  (2026-12-18, my request.)
