#!/bin/bash
# Grade a trigger case from the agent's trajectory.
# No reward is written when the transcript cannot be read.
exec python3 /tests/skill_loads.py grade --task /tests/task.toml --skills /tests/repo_skills.txt --logs /logs/agent --out /logs/verifier
