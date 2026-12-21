---
name: deepen
description: User-invoked. Deepen a module - give its callers a simpler interface and move into the module the complexity they carry today - without changing behavior. Use when the user asks to deepen a module, make a module deeper, simplify an interface for its callers, or pull complexity down into a module. A module can be a package, class, function, or any unit with an interface and an implementation.
disable-model-invocation: true
argument-hint: "<module>"
metadata:
  opencode/autoinvoke: false
---

# Deepen a module

A module earns its place
when its interface is much simpler than what it hides.
Every decision it makes for its callers
is one they no longer repeat,
and every detail it leaks
is one they can break.
Deepening moves complexity from the callers into the module,
and judges the result from the callers' side.

The interface is everything a caller has to know,
not only the signatures:
errors, ordering, configuration,
side effects, lifecycle,
and the data formats others read.

Deepening changes structure, not behavior.
A bug or a missing feature found on the way
becomes a follow-up,
and its current behavior stays.

## Steps

1. **Start from the callers.**
   Trace every caller of the module,
   including consumers outside the codebase,
   such as users of a package or readers of a wire format.
   List the jobs they use the module for,
   and the behavior each relies on.
   Find the complexity they carry
   that the module could own:
   calls in a set order,
   low-level errors they catch,
   options they pass without caring about the value,
   the same transformation before or after every call,
   knowledge two modules share,
   parameters that only pass through.
2. **Measure the depth.**
   Record, per job:
   the public names the module exposes,
   the imports a caller needs,
   and the steps and concepts a caller has to know.
3. **Design it twice.**
   Sketch at least two substantially different interfaces
   as caller code,
   such as a small general one
   and one tailored to today's callers.
   The first idea usually mirrors the current implementation.
4. **Agree it with me.**
   Bring me, in one message,
   the behavior the change keeps,
   as callers observe it,
   the interfaces that may change,
   and the designs,
   with the one you propose
   shown as caller code before and after.
   Wait for my agreement and my choice.
5. **Pin the behavior first.**
   Where tests do not already pin the preserved behavior
   through the public interface,
   write them against the current code,
   see them pass,
   and commit them on a branch of their own,
   so the pin is reviewed apart from the move.
   Type checks are not a pin.
6. **Move in small steps.**
   Start the deepening branch from the pinning branch.
   Keep the pin green at every commit.
   Keep mechanical commits,
   such as renames and moves,
   apart from reshaping ones.
   Migrate every caller
   and delete the old interface in the same change,
   unless outside consumers still need it.
   Do not change the assertions of a pinning test;
   when one has to change,
   the behavior is changing,
   and that comes back to me.
7. **Measure again.**
   Take the measures from step 2
   and compare the caller code with the agreed target.
   A change that reduces none of them
   did not make the module deeper.

## Done

Two stacked branches,
or only the second when the existing tests already pinned everything:
the pin, passing against the current code,
and the deepening,
with every preserved behavior passing its pin
and only the agreed interfaces changed.

The reply shows caller code before and after,
the depth measures before and after,
how outside consumers are handled,
and the bugs and features found on the way as follow-ups.
