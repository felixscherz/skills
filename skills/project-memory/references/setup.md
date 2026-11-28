# Setting up a project memory

Only when the user asks.
A project memory has two parts:
the memory itself, a folder of notes,
and a config that tells agents where it is.

## 1. Decide with the user

- **Where the memory lives.**
  Its own git repository is the default:
  agents commit and push to `main`,
  and every machine and agent sees the same notes.
  A plain folder works for a memory only one machine uses.
  Keep it separate from the project's docs.
- **Where the config goes.**
  The script walks up from the working folder,
  so put `.agents/project-memory.json`
  in a folder that contains every repository of the project,
  such as the workspace folder or a workspace home repository.
  If the repositories share no parent,
  the user sets `PROJECT_MEMORY_FILE`
  to the config's path,
  for example with direnv,
  in each repository.

## 2. Create the memory

1. Create the root folder,
   and `git init` it if it is a repository.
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
5. Commit,
   and push if the repository has a remote.

## 3. Write the config

```json
{ "root": "../project-memory", "entrypoint": "README.md" }
```

`root` may be absolute
or relative to the config's folder.
`entrypoint` is optional and defaults to `README.md`.

## 4. Check it

From inside one of the project's repositories,
run `scripts/project-memory.sh`.
It must print the root
and the entry point's contents.

## 5. Make agents load it

Add one line to the AGENTS.md
that sessions on this project read,
such as the workspace's:
"This project has a project memory.
Load the `project-memory` skill at the start of work."
Show the user the line before writing it.
