# Setting up an agent memory

Only when the user asks,
and in a folder the user names.
This skill creates the notes;
where the folder lives,
how it is shared,
and how agents are told about it
are decided outside this skill.

1. `git init` the folder,
   or clone the remote the user gives into it.
2. Fill `templates/README.md` into `<root>/README.md`
   with the user:
   what the project is,
   its repositories,
   and where the docs live.
3. Create the type folders from
   [notes.md](notes.md#layout).
4. Ask the user for the project's direction,
   and write it as the first `direction` note.
   Skip it if they have none yet,
   and leave the entry point's direction link empty.
5. Commit.
6. Tell the user that agents find the memory
   only when the instructions they load name its root,
   such as a line in an `AGENTS.md`:

   ```md
   This project has an agent memory at <root>.
   Load the `agent-memory` skill at the start of work.
   ```

   Those instructions are also where to say
   when agents pull and push.
