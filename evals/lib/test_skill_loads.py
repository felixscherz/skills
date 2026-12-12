"""Unit tests for skill_loads.py. Run: python3 -m unittest discover -s evals/lib"""

import json
import tempfile
import unittest
from pathlib import Path

import skill_loads as sl

FIXTURES = Path(__file__).parent / "fixtures"


def trajectory(*calls_per_step):
    """A minimal ATIF trajectory: one user step, then one agent step per list of (tool, arguments)."""
    steps = [{"step_id": 1, "source": "user", "message": "do the thing"}]
    for i, calls in enumerate(calls_per_step, start=2):
        steps.append(
            {
                "step_id": i,
                "source": "agent",
                "message": "",
                "tool_calls": [{"function_name": name, "arguments": args} for name, args in calls],
            }
        )
    return {"schema_version": "ATIF-v1.7", "steps": steps}


def write(tmp: Path, content) -> Path:
    path = tmp / "trajectory.json"
    path.write_text(content if isinstance(content, str) else json.dumps(content))
    return path


class RecordedTranscripts(unittest.TestCase):
    """Real trajectories from the spike runs on 2026-12-12."""

    def test_opencode_hit(self):
        loads = sl.skill_loads(sl.read_trajectory(FIXTURES / "opencode-hit.json"))
        self.assertEqual([("bug", True)], [(l.skill, l.before_first_edit) for l in loads])
        self.assertEqual(1, sl.grade(loads, ["bug"], []).reward)

    def test_opencode_2_hit(self):
        loads = sl.skill_loads(sl.read_trajectory(FIXTURES / "opencode-2-hit.json"))
        self.assertEqual([("bug", True)], [(l.skill, l.before_first_edit) for l in loads])

    def test_claude_code_miss_with_edit(self):
        loads = sl.skill_loads(sl.read_trajectory(FIXTURES / "claude-code-miss-edit.json"))
        self.assertEqual([], loads)
        self.assertEqual(0, sl.grade(loads, ["bug"], []).reward)


class Loads(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())

    def loads(self, content):
        return sl.skill_loads(sl.read_trajectory(write(self.tmp, content)))

    def test_claude_code_skill_tool(self):
        loads = self.loads(trajectory([("Skill", {"skill": "design"})]))
        self.assertEqual(["design"], [l.skill for l in loads])

    def test_opencode_2_skill_id(self):
        loads = self.loads(trajectory([("skill", {"id": "bug"})]))
        self.assertEqual(["bug"], [l.skill for l in loads])

    def test_plugin_prefix_is_stripped(self):
        loads = self.loads(trajectory([("Skill", {"skill": "my-plugin:review"})]))
        self.assertEqual(["review"], [l.skill for l in loads])

    def test_late_load_after_edit(self):
        loads = self.loads(
            trajectory(
                [("read", {"filePath": "/app/a.py"})],
                [("edit", {"filePath": "/app/a.py"})],
                [("skill", {"name": "bug"})],
            )
        )
        self.assertEqual([("bug", False)], [(l.skill, l.before_first_edit) for l in loads])
        result = sl.grade(loads, ["bug"], [])
        self.assertEqual((1, ["bug"]), (result.reward, result.late))

    def test_reading_skill_md_is_not_a_load(self):
        loads = self.loads(
            trajectory(
                [("read", {"filePath": "/root/.config/opencode/skills/bug/SKILL.md"})],
                [("Bash", {"command": "cat ~/.claude/skills/bug/SKILL.md"})],
            )
        )
        self.assertEqual([], loads)

    def test_empty_session_raises(self):
        with self.assertRaises(sl.TranscriptError):
            self.loads(trajectory())

    def test_malformed_file_raises(self):
        with self.assertRaises(sl.TranscriptError):
            self.loads('{"steps": [')

    def test_missing_file_raises(self):
        with self.assertRaises(sl.TranscriptError):
            sl.read_trajectory(self.tmp / "absent.json")

    def test_skill_call_without_name_raises(self):
        with self.assertRaises(sl.TranscriptError):
            self.loads(trajectory([("skill", {})]))


class Grading(unittest.TestCase):
    def loads(self, *skills):
        return [sl.Load(s, True) for s in skills]

    def test_hit(self):
        self.assertEqual(1, sl.grade(self.loads("bug"), ["bug"], []).reward)

    def test_extra_load_is_a_false_load_but_passes(self):
        result = sl.grade(self.loads("bug", "review"), ["bug"], [])
        self.assertEqual((1, ["review"]), (result.reward, result.false_loads))

    def test_forbidden_load_fails(self):
        self.assertEqual(0, sl.grade(self.loads("bug", "review"), ["bug"], ["review"]).reward)

    def test_missing_one_of_two_expected_fails(self):
        self.assertEqual(0, sl.grade(self.loads("vision"), ["design", "vision"], []).reward)

    def test_nothing_expected_and_nothing_loaded(self):
        self.assertEqual(1, sl.grade([], [], []).reward)

    def test_nothing_expected_but_something_loaded(self):
        self.assertEqual(0, sl.grade(self.loads("bug"), [], []).reward)

    def test_other_skills_do_not_count(self):
        result = sl.grade(self.loads("customize-opencode"), [], [], {"bug", "review"})
        self.assertEqual((1, [], ["customize-opencode"]), (result.reward, result.loaded, result.other_loads))

    def test_other_skills_are_not_false_loads(self):
        result = sl.grade(self.loads("debug", "bug"), ["bug"], [], {"bug"})
        self.assertEqual((1, [], ["debug"]), (result.reward, result.false_loads, result.other_loads))

    def test_repeated_load_counts_once(self):
        self.assertEqual(["bug"], sl.grade(self.loads("bug", "bug"), ["bug"], []).loaded)


class Cli(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.logs = self.tmp / "agent"
        self.logs.mkdir()
        self.out = self.tmp / "verifier"
        self.task = self.tmp / "task.toml"
        self.task.write_text('[metadata]\nkind = "trigger"\nheld_back = true\nexpect = ["bug"]\nforbid = []\n')
        self.skills = self.tmp / "repo_skills.txt"
        self.skills.write_text("bug\nreview\n")

    def grade(self):
        return sl.main(["grade", "--task", str(self.task), "--skills", str(self.skills), "--logs", str(self.logs), "--out", str(self.out)])

    def test_writes_numeric_reward_json_and_lists_apart(self):
        write(self.logs, trajectory([("skill", {"name": "bug"}), ("skill", {"name": "review"})]))
        self.assertEqual(0, self.grade())
        self.assertEqual({"reward": 1, "late": 0, "false_loads": 1}, json.loads((self.out / "reward.json").read_text()))
        detail = json.loads((self.out / "skill_loads.json").read_text())
        self.assertEqual((["bug", "review"], ["review"]), (detail["loaded"], detail["false_loads"]))

    def test_unreadable_transcript_writes_no_reward(self):
        write(self.logs, "not json")
        self.assertEqual(2, self.grade())
        self.assertFalse((self.out / "reward.json").exists())

    def test_missing_transcript_writes_no_reward(self):
        self.assertEqual(2, self.grade())
        self.assertFalse((self.out / "reward.json").exists())

    def test_built_in_skill_recorded_apart(self):
        write(self.logs, trajectory([("skill", {"name": "customize-opencode"}), ("skill", {"name": "bug"})]))
        self.assertEqual(0, self.grade())
        detail = json.loads((self.out / "skill_loads.json").read_text())
        self.assertEqual((["bug"], ["customize-opencode"]), (detail["loaded"], detail["other_loads"]))

    def test_missing_repo_skill_list_writes_no_reward(self):
        self.skills.unlink()
        write(self.logs, trajectory([("skill", {"name": "bug"})]))
        self.assertEqual(2, self.grade())
        self.assertFalse((self.out / "reward.json").exists())

    def test_effect_case_is_refused(self):
        self.task.write_text('[metadata]\nkind = "effect"\nheld_back = true\nskill = "bug"\n')
        write(self.logs, trajectory([("skill", {"name": "bug"})]))
        self.assertEqual(2, self.grade())


if __name__ == "__main__":
    unittest.main()
