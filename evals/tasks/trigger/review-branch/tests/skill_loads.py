#!/usr/bin/env python3
"""Read which skills an agent loaded from its Harbor ATIF trajectory, and grade trigger cases.

    skill_loads.py loads <trajectory.json>
        Print the skills loaded, in order, as JSON.

    skill_loads.py grade --task <task.toml> --skills <repo_skills.txt> --logs <agent logs dir> --out <verifier logs dir>
        Grade a trigger case: write reward.json (numbers only, as Harbor requires)
        and skill_loads.json (the lists) into --out.
        Only skills listed in --skills count; loads of others, such as a harness's
        built-in skills, are recorded as other_loads and do not change the reward.

An unreadable transcript is an error: grade exits non-zero and writes no reward,
so a broken run never looks like a skill that did not load.
"""

from __future__ import annotations

import argparse
import json
import sys
import tomllib
from dataclasses import asdict, dataclass
from pathlib import Path

# The skill tool of each harness, and the argument that names the skill.
SKILL_TOOLS = {
    "skill": ("name", "id"),  # opencode: "name" in 1.x, "id" in 2.x
    "Skill": ("skill",),  # Claude Code
}

# Tools that change files. A shell command that writes a file is not counted.
EDIT_TOOLS = {
    # opencode
    "edit",
    "write",
    "patch",
    "apply_patch",
    "multiedit",
    # Claude Code
    "Edit",
    "Write",
    "MultiEdit",
    "NotebookEdit",
}


class TranscriptError(Exception):
    """The transcript is missing, malformed, or holds no agent turn."""


@dataclass
class Load:
    skill: str
    before_first_edit: bool


def read_trajectory(path: Path) -> dict:
    if not path.is_file():
        raise TranscriptError(f"no trajectory at {path}")
    try:
        trajectory = json.loads(path.read_text())
    except (ValueError, UnicodeDecodeError) as e:
        raise TranscriptError(f"trajectory at {path} is not valid JSON: {e}") from e
    if not isinstance(trajectory, dict) or not isinstance(trajectory.get("steps"), list):
        raise TranscriptError(f"trajectory at {path} has no steps list")
    if not any(isinstance(s, dict) and s.get("source") == "agent" for s in trajectory["steps"]):
        raise TranscriptError(f"trajectory at {path} holds no agent turn")
    return trajectory


def skill_name(raw: str) -> str:
    # A plugin skill is called as "plugin:skill".
    return raw.rsplit(":", 1)[-1].strip()


def skill_loads(trajectory: dict) -> list[Load]:
    loads: list[Load] = []
    edited = False
    for step in trajectory["steps"]:
        if not isinstance(step, dict) or step.get("source") != "agent":
            continue
        for call in step.get("tool_calls") or []:
            name = call.get("function_name")
            if name in SKILL_TOOLS:
                arguments = call.get("arguments") or {}
                raw = None
                if isinstance(arguments, dict):
                    raw = next((arguments[k] for k in SKILL_TOOLS[name] if k in arguments), None)
                if not isinstance(raw, str) or not raw.strip():
                    raise TranscriptError(f"skill call without a skill name: {call!r}")
                loads.append(Load(skill_name(raw), before_first_edit=not edited))
            elif name in EDIT_TOOLS:
                edited = True
    return loads


@dataclass
class Grade:
    reward: int
    loaded: list[str]
    late: list[str]
    false_loads: list[str]
    other_loads: list[str]


def grade(loads: list[Load], expect: list[str], forbid: list[str], repo_skills: set[str] | None = None) -> Grade:
    """Grade the loads of skills in repo_skills; loads of other skills are reported apart."""
    all_loaded = list(dict.fromkeys(load.skill for load in loads))
    if repo_skills is not None:
        other = [s for s in all_loaded if s not in repo_skills]
        loads = [load for load in loads if load.skill in repo_skills]
    else:
        other = []
    loaded = list(dict.fromkeys(load.skill for load in loads))
    on_time = {load.skill for load in loads if load.before_first_edit}
    late = [s for s in expect if s in loaded and s not in on_time]
    false_loads = [s for s in loaded if s not in expect]
    if expect:
        passed = all(s in loaded for s in expect) and not any(s in loaded for s in forbid)
    else:
        passed = not loaded
    return Grade(int(passed), loaded, late, false_loads, other)


def read_case(task_toml: Path) -> tuple[list[str], list[str]]:
    if not task_toml.is_file():
        raise ValueError(f"no task.toml at {task_toml}")
    metadata = tomllib.loads(task_toml.read_text()).get("metadata", {})
    if metadata.get("kind") != "trigger":
        raise ValueError(f"{task_toml} is not a trigger case (metadata.kind = {metadata.get('kind')!r})")
    expect, forbid = metadata.get("expect"), metadata.get("forbid", [])
    if not isinstance(expect, list) or not isinstance(forbid, list):
        raise ValueError(f"{task_toml}: metadata.expect and metadata.forbid must be lists")
    return expect, forbid


def read_repo_skills(path: Path) -> set[str]:
    if not path.is_file():
        raise ValueError(f"no repo skill list at {path}")
    names = {line.strip() for line in path.read_text().splitlines() if line.strip()}
    if not names:
        raise ValueError(f"repo skill list at {path} is empty")
    return names


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    p_loads = sub.add_parser("loads")
    p_loads.add_argument("trajectory", type=Path)
    p_grade = sub.add_parser("grade")
    p_grade.add_argument("--task", type=Path, required=True)
    p_grade.add_argument("--skills", type=Path, required=True)
    p_grade.add_argument("--logs", type=Path, required=True)
    p_grade.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)

    try:
        if args.command == "loads":
            loads = skill_loads(read_trajectory(args.trajectory))
            print(json.dumps([asdict(load) for load in loads], indent=2))
            return 0
        expect, forbid = read_case(args.task)
        repo_skills = read_repo_skills(args.skills)
        result = grade(skill_loads(read_trajectory(args.logs / "trajectory.json")), expect, forbid, repo_skills)
    except (TranscriptError, ValueError) as e:
        print(f"skill_loads: {e}", file=sys.stderr)
        return 2

    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "skill_loads.json").write_text(
        json.dumps({"expect": expect, "forbid": forbid, **asdict(result)}, indent=2) + "\n"
    )
    (args.out / "reward.json").write_text(
        json.dumps({"reward": result.reward, "late": len(result.late), "false_loads": len(result.false_loads)})
        + "\n"
    )
    print(json.dumps(asdict(result)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
