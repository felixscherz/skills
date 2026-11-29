"""Behavior tests for the claude-code-sessions script, run through its CLI.

Run with: python3 -m unittest discover -s skills/session-insights/tests
"""

import json
import subprocess
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "claude-code-sessions"


def user(text, ts, cwd="/work/api", **extra):
    return {"type": "user", "timestamp": ts, "cwd": cwd, "gitBranch": "main",
            "message": {"role": "user", "content": text}, **extra}


def assistant(blocks, ts):
    return {"type": "assistant", "timestamp": ts, "cwd": "/work/api",
            "message": {"role": "assistant", "content": blocks}}


def tool_result(tool_use_id, content, ts, is_error=False):
    return {"type": "user", "timestamp": ts, "cwd": "/work/api",
            "message": {"role": "user", "content": [
                {"type": "tool_result", "tool_use_id": tool_use_id, "content": content, "is_error": is_error}]}}


def skill_body(name, ts):
    return user([{"type": "text", "text": f"Base directory for this skill: /home/u/.claude/skills/{name}\n\n# {name}\nbody"}],
                ts, isMeta=True)


ENGINEERING_SESSION = [
    {"type": "ai-title", "sessionId": "s1", "aiTitle": "Fix login bug"},
    user("Fix the login bug in auth.py", "2026-11-02T10:00:00Z"),
    assistant([{"type": "text", "text": "I'll follow the Fix a bug playbook."},
               {"type": "tool_use", "id": "t1", "name": "Skill", "input": {"skill": "engineering"}}],
              "2026-11-02T10:00:05Z"),
    tool_result("t1", "Launching skill: engineering", "2026-11-02T10:00:06Z"),
    skill_body("engineering", "2026-11-02T10:00:06Z"),
    assistant([{"type": "tool_use", "id": "t2", "name": "Bash",
                "input": {"command": "pytest", "description": "Run the tests"}}], "2026-11-02T10:01:00Z"),
    tool_result("t2", "FAILED test_login - AssertionError", "2026-11-02T10:01:10Z", is_error=True),
    user([{"type": "text", "text": "[Request interrupted by user]"}], "2026-11-02T10:02:00Z"),
    user("No, don't touch the session code, only auth.py", "2026-11-02T10:02:30Z"),
    assistant([{"type": "text", "text": "Understood, keeping the change in auth.py."}], "2026-11-02T10:03:00Z"),
]

OTHER_SESSION = [
    user("<command-name>/clear</command-name>", "2026-10-01T09:00:00Z", cwd="/work/docs"),
    user("Write release notes", "2026-10-01T09:00:10Z", cwd="/work/docs"),
    assistant([{"type": "text", "text": "Here are the notes."}], "2026-10-01T09:01:00Z"),
]


def write_session(projects, project, session_id, records, subagents=()):
    folder = projects / project
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"{session_id}.jsonl"
    path.write_text("".join(json.dumps(r) + "\n" for r in records))
    for agent_id, meta, agent_records in subagents:
        sub = folder / session_id / "subagents"
        sub.mkdir(parents=True, exist_ok=True)
        (sub / f"agent-{agent_id}.jsonl").write_text("".join(json.dumps(r) + "\n" for r in agent_records))
        (sub / f"agent-{agent_id}.meta.json").write_text(json.dumps(meta))
    return path


class ClaudeCodeSessionsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.projects = Path(self.tmp.name) / "projects"
        self.engineering = write_session(
            self.projects, "-work-api", "s1", ENGINEERING_SESSION,
            subagents=[("a1", {"agentType": "Explore", "description": "Find auth callers"},
                        [user("Find callers", "2026-11-02T10:00:30Z")])])
        self.other = write_session(self.projects, "-work-docs", "s2", OTHER_SESSION)

    def tearDown(self):
        self.tmp.cleanup()

    def run_script(self, *args):
        proc = subprocess.run(["python3", str(SCRIPT), *args], capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return proc.stdout

    def list_sessions(self, *args):
        out = self.run_script("list", "--projects-dir", str(self.projects), *args)
        return [json.loads(line) for line in out.splitlines()]

    def test_list_summarizes_each_session(self):
        sessions = {s["session"]: s for s in self.list_sessions()}
        s1 = sessions["s1"]
        self.assertEqual(s1["title"], "Fix login bug")
        self.assertEqual(s1["cwd"], "/work/api")
        self.assertEqual(s1["skills"], ["engineering"])
        self.assertEqual(s1["prompts"], 2)
        self.assertEqual(s1["interrupts"], 1)
        self.assertEqual(s1["tool_errors"], 1)
        self.assertEqual(s1["subagents"], 1)
        self.assertEqual(s1["started"], "2026-11-02T10:00:00Z")
        self.assertEqual(s1["file"], str(self.engineering))

    def test_list_lists_newest_first(self):
        self.assertEqual([s["session"] for s in self.list_sessions()], ["s1", "s2"])

    def test_list_filters_by_skill(self):
        self.assertEqual([s["session"] for s in self.list_sessions("--skill", "engineering")], ["s1"])

    def test_list_filters_by_date(self):
        self.assertEqual([s["session"] for s in self.list_sessions("--since", "2026-11-01")], ["s1"])
        self.assertEqual([s["session"] for s in self.list_sessions("--until", "2026-10-31")], ["s2"])

    def test_list_includes_and_excludes_by_working_directory(self):
        self.assertEqual([s["session"] for s in self.list_sessions("--exclude", "/work/api")], ["s2"])
        self.assertEqual([s["session"] for s in self.list_sessions("--include", "/work/api")], ["s1"])

    def test_digest_keeps_prompts_skills_errors_and_interrupts(self):
        out = self.run_script("digest", str(self.engineering))
        self.assertIn("Fix the login bug in auth.py", out)
        self.assertIn("No, don't touch the session code, only auth.py", out)
        self.assertIn("I'll follow the Fix a bug playbook.", out)
        self.assertIn("skill loaded: engineering", out)
        self.assertIn("Bash: Run the tests", out)
        self.assertIn("ERROR", out)
        self.assertIn("FAILED test_login", out)
        self.assertIn("interrupted", out)
        self.assertIn("Find auth callers", out)

    def test_digest_leaves_out_skill_bodies_and_successful_tool_output(self):
        out = self.run_script("digest", str(self.engineering))
        self.assertNotIn("Base directory for this skill", out)
        self.assertNotIn("Launching skill", out)

    def test_digest_truncates_long_text(self):
        long_prompt = "x" * 5000
        path = write_session(self.projects, "-work-long", "s3",
                             [user(long_prompt, "2026-11-03T10:00:00Z")])
        out = self.run_script("digest", str(path), "--max-chars", "100")
        self.assertNotIn("x" * 101, out)
        self.assertIn("x" * 100, out)


if __name__ == "__main__":
    unittest.main()
