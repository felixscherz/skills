"""Behavior tests for the factory command, run through its CLI.

Run with: python3 -m unittest discover -s skills/software-factory/tests
"""

import json
import os
import subprocess
import tempfile
import textwrap
import time
import unittest
from pathlib import Path

FACTORY = Path(__file__).resolve().parent.parent / "scripts" / "factory"
PROJECT_MEMORY = Path(__file__).resolve().parents[2] / "project-memory" / "scripts" / "project-memory.sh"


class FactoryTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.project = Path(self.tmp.name).resolve() / "acme"
        self.project.mkdir()
        self.root = self.project / "factory"
        subprocess.run(["python3", str(FACTORY), "init", str(self.root)], check=True, capture_output=True)

    def tearDown(self):
        self.tmp.cleanup()

    def factory(self, *args, agent=None, role=None, run=None, cwd=None, check=True, stdin=None):
        env = {k: v for k, v in os.environ.items()
               if k not in ("AGENT_ID", "AGENT_ROLE", "AGENT_RUN", "FACTORY_ROOT")}
        if agent:
            env["AGENT_ID"] = agent
        if role:
            env["AGENT_ROLE"] = role
        if run:
            env["AGENT_RUN"] = run
        proc = subprocess.run(
            [str(self.root / "bin" / "factory"), *args],
            cwd=cwd or self.root, env=env, capture_output=True, text=True, input=stdin,
        )
        if check and proc.returncode != 0:
            self.fail(f"factory {' '.join(args)} failed:\n{proc.stdout}{proc.stderr}")
        return proc

    def orchestrator(self, *args, **kw):
        return self.factory(*args, cwd=self.root / "orchestrator", **kw)

    def human(self, *args, **kw):
        return self.factory(*args, cwd=self.root / "human", **kw)

    def worker(self, n, *args, run="a", **kw):
        """worker-n in its run `run`; the same n and run is the same session."""
        return self.factory(*args, agent=f"worker-{n}", role="worker", run=f"worker-{n}@{run}",
                            cwd=self.root / "worker", **kw)

    def task_dir(self, state, *rest):
        matches = list((self.root / "board" / "tasks" / state).glob("/".join(rest)))
        self.assertEqual(len(matches), 1, f"expected one match for {state}/{'/'.join(rest)}, got {matches}")
        return matches[0]

    def hook(self, name, body):
        path = self.root / "hooks" / name
        path.write_text("#!/bin/sh\n" + textwrap.dedent(body))
        path.chmod(0o755)

    def commits(self):
        out = subprocess.run(["git", "-C", str(self.root), "log", "--format=%an %s"],
                             capture_output=True, text=True, check=True).stdout
        return out.splitlines()

    def make_repo(self, name):
        repo = self.project / name
        repo.mkdir()
        run = lambda *a: subprocess.run(["git", "-C", str(repo), *a], check=True, capture_output=True)
        run("init", "-q", "-b", "main")
        (repo / "README.md").write_text(name)
        run("add", ".")
        run("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "init")
        return repo


class InitTest(FactoryTest):
    def test_creates_roles_board_and_memory_config(self):
        for role in ("orchestrator", "human", "worker"):
            self.assertTrue((self.root / role / "AGENTS.md").is_file())
        for d in ("draft", "open", "claimed", "blocked", "review", "done"):
            self.assertTrue((self.root / "board" / "tasks" / d).is_dir())
        self.assertEqual(self.commits(), ["factory init factory factory"])

    def test_sessions_in_the_project_find_the_factorys_memory(self):
        repo = self.project / "repo1"
        repo.mkdir()
        proc = subprocess.run([str(PROJECT_MEMORY)], cwd=repo, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn(f"root: {self.root / 'board' / 'notes'}\n", proc.stdout)

    def test_refuses_a_folder_that_is_not_empty(self):
        proc = subprocess.run(["python3", str(FACTORY), "init", str(self.root)], capture_output=True, text=True)
        self.assertEqual(proc.returncode, 1)
        self.assertIn("not empty", proc.stderr)

    def test_shim_finds_the_factory_from_outside_it(self):
        outside = self.project / ".factory-work"
        outside.mkdir()
        self.assertIn("Waiting for you", self.factory("status", cwd=outside).stdout)


class ClaimTest(FactoryTest):
    def test_orchestrator_task_is_open_and_one_worker_wins_the_claim(self):
        self.orchestrator("task", "new", "Add retries", "--body", "Problem: ...")
        self.task_dir("open", "worker", "1-add-retries")
        self.worker(1, "task", "claim", "1")
        self.task_dir("claimed", "worker-1", "1-add-retries")
        lost = self.worker(2, "task", "claim", "1", check=False)
        self.assertEqual(lost.returncode, 1)
        self.assertIn("claimed by worker-1", lost.stderr)

    def test_worker_cannot_claim_a_task_for_another_role(self):
        self.orchestrator("task", "new", "Decide the name", "--role", "human")
        proc = self.worker(1, "task", "claim", "1", check=False)
        self.assertIn("for role human", proc.stderr)

    def test_worker_tasks_start_as_drafts_until_the_orchestrator_readies_them(self):
        self.worker(1, "task", "new", "Split the parser")
        self.task_dir("draft", "1-split-the-parser")
        refused = self.worker(1, "task", "ready", "1", check=False)
        self.assertIn("Only orchestrator or human", refused.stderr)
        self.orchestrator("task", "ready", "1")
        self.task_dir("open", "worker", "1-split-the-parser")

    def test_every_change_is_a_commit_by_its_agent(self):
        self.orchestrator("task", "new", "Add retries")
        self.worker(1, "task", "claim", "1")
        self.assertEqual(self.commits()[:2], ["worker-1 worker-1: claim #1", "orchestrator orchestrator: new task Add retries"])


class QuestionTest(FactoryTest):
    def test_question_blocks_the_task_until_answered_then_returns_it_to_its_holder(self):
        self.orchestrator("task", "new", "Add retries")
        self.worker(1, "task", "claim", "1")
        self.worker(1, "task", "ask", "1", "Which client?", "--role", "human")
        self.task_dir("blocked", "1-add-retries")
        self.task_dir("open", "human", "2-which-client")

        self.human("task", "done", "2", "--answer", "The billing client")
        self.factory("sweep")

        task = self.task_dir("claimed", "worker-1", "1-add-retries")
        self.assertIn("The billing client", (task / "answers" / "2-human.md").read_text())


class ReviewTest(FactoryTest):
    def submit(self, risk, *prs):
        self.orchestrator("task", "new", "Add retries")
        self.worker(1, "task", "claim", "1")
        args = [a for pr in prs for a in ("--pr", pr)]
        return self.worker(1, "task", "submit", "1", "--risk", risk, "--reason", "small", *args)

    def test_low_risk_needs_one_signoff_from_a_run_that_did_not_write_the_change(self):
        self.submit("low")
        self.task_dir("open", "worker", "2-review-1-add-retries")
        own = self.worker(1, "task", "claim", "2", check=False)
        self.assertIn("the work of this run", own.stderr)

        self.worker(2, "task", "claim", "2")
        self.worker(2, "task", "signoff", "2")
        self.factory("sweep")

        self.task_dir("done", "1-add-retries")
        self.assertEqual(len(list((self.root / "board" / "landed").glob("*-1.md"))), 1)

    def test_a_later_run_of_the_author_may_review_the_change(self):
        self.submit("low")
        self.worker(1, "task", "claim", "2", run="b")
        self.worker(1, "task", "signoff", "2", run="b")
        self.factory("sweep")
        self.task_dir("done", "1-add-retries")

    def test_medium_risk_needs_sign_offs_from_two_different_runs(self):
        self.submit("medium")
        self.worker(2, "task", "signoff", "2")
        again = self.worker(2, "task", "claim", "3", check=False)
        self.assertIn("already signed off", again.stderr)
        self.factory("sweep")
        self.task_dir("review", "1-add-retries")
        self.worker(2, "task", "signoff", "3", run="b")
        self.factory("sweep")
        self.task_dir("done", "1-add-retries")

    def test_high_risk_goes_to_the_human_and_lands_when_the_pr_is_merged(self):
        self.hook("is-landed", 'echo "merged: $TASK_PRS"; exit 0\n')
        self.submit("high", "https://example.test/pr/1")
        self.task_dir("open", "human", "2-review-1-add-retries")
        self.factory("sweep")
        self.task_dir("done", "1-add-retries")
        self.assertIn("merged: https://example.test/pr/1", (self.task_dir("done", "1-add-retries") / "hooks.log").read_text())
        self.task_dir("done", "2-review-1-add-retries")  # the open review closes with it

    def test_changes_requested_sends_the_task_back_to_its_author(self):
        self.hook("is-landed", "exit 2\n")
        self.submit("low", "https://example.test/pr/1")
        self.factory("sweep")
        self.task_dir("claimed", "worker-1", "1-add-retries")

    def test_rejecting_a_review_sends_the_task_back_with_the_reason(self):
        self.submit("low")
        self.worker(2, "task", "claim", "2")
        self.worker(2, "task", "reject", "2", "--reason", "no test")
        task = self.task_dir("claimed", "worker-1", "1-add-retries")
        self.assertIn("no test", next(task.glob("REVIEW-*.md")).read_text())

    def test_classify_risk_raises_the_level_but_never_lowers_it(self):
        self.hook("classify-risk", "echo high\n")
        out = self.submit("low").stdout
        self.assertIn("risk high", out)
        self.task_dir("open", "human", "2-review-1-add-retries")


class WorkspaceTest(FactoryTest):
    def test_workspace_is_a_worktree_per_repo_outside_the_factory_and_goes_when_the_task_lands(self):
        repo1 = self.make_repo("repo1")
        self.make_repo("repo3")
        self.orchestrator("task", "new", "Add retries")
        self.worker(1, "task", "claim", "1")
        out = self.worker(1, "workspace", "1", "repo1", "repo3").stdout.split()
        work = self.project / ".factory-work" / "task-1"
        self.assertEqual([Path(p) for p in out], [work / "repo1", work / "repo3"])
        branch = subprocess.run(["git", "-C", str(work / "repo1"), "branch", "--show-current"],
                                capture_output=True, text=True).stdout.strip()
        self.assertEqual(branch, "factory/task-1")

        self.worker(1, "task", "submit", "1", "--risk", "low", "--reason", "x")
        self.worker(2, "task", "signoff", "2")
        self.factory("sweep")
        self.assertFalse(work.exists())
        self.assertEqual(subprocess.run(["git", "-C", str(repo1), "branch", "--show-current"],
                                        capture_output=True, text=True).stdout.strip(), "main")


class SupervisorTest(FactoryTest):
    def fake_harness(self, script, workers=2):
        harness = Path(self.tmp.name) / "harness.sh"
        harness.write_text("#!/bin/sh\n" + textwrap.dedent(script))
        harness.chmod(0o755)
        with open(self.root / "factory.env", "a") as fh:
            fh.write(f"HARNESS_CMD={harness} {{prompt}}\nWORKERS={workers}\n")

    # Behaves like worker/AGENTS.md: continue what it holds, else claim what it may, else journal.
    WORKER = """
        work() { if factory task show "$1" | grep -q '^reviews:'; then factory task signoff "$1"
                 else factory task submit "$1" --risk low --reason small; fi; }
        mine=$(factory task list --mine | head -1 | sed 's/^#\\([0-9]*\\).*/\\1/')
        [ -n "$mine" ] && { work "$mine"; exit 0; }
        for id in $(factory task list --open | sed 's/^#\\([0-9]*\\).*/\\1/'); do
            factory task claim "$id" >/dev/null 2>&1 && { work "$id"; exit 0; }
        done
        sleep 1  # a real run takes longer than a second, so its journal entry is its own
        factory journal "nothing to do"
    """

    def supervise_once(self):
        try:
            proc = subprocess.run([str(self.root / "bin" / "factory"), "supervise", "--once"],
                                  capture_output=True, text=True, timeout=20)
        except subprocess.TimeoutExpired as e:
            self.fail(f"the supervisor kept starting runs:\n{e.stdout.decode()}")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return proc.stdout

    def test_starts_one_run_per_open_task_and_stops_when_nothing_is_left(self):
        self.fake_harness("""
            id=$(factory task list --open | head -1 | sed 's/^#\\([0-9]*\\).*/\\1/')
            [ -n "$id" ] || exit 0
            factory task claim "$id" && factory task done "$id"
        """)
        self.orchestrator("task", "new", "One")
        proc = subprocess.run([str(self.root / "bin" / "factory"), "supervise", "--once"],
                              capture_output=True, text=True, timeout=30)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.task_dir("done", "1-one")
        self.assertEqual(proc.stdout.count("started worker-"), 1)

    def test_one_worker_reviews_its_change_in_a_later_run(self):
        self.fake_harness(self.WORKER, workers=1)
        self.orchestrator("task", "new", "One")
        out = self.supervise_once()
        self.task_dir("done", "1-one")
        self.assertEqual(out.count("started worker-1"), 2, out)

    def test_paused_factory_starts_nothing(self):
        self.fake_harness("exit 0\n")
        self.orchestrator("task", "new", "One")
        self.factory("pause")
        proc = subprocess.run([str(self.root / "bin" / "factory"), "supervise", "--once"],
                              capture_output=True, text=True, timeout=30)
        self.assertNotIn("started", proc.stdout)


class LeaseTest(FactoryTest):
    def test_sweep_releases_a_claim_whose_holder_went_quiet(self):
        with open(self.root / "factory.env", "a") as fh:
            fh.write("LEASE=1\n")
        self.orchestrator("task", "new", "Add retries")
        self.worker(1, "task", "claim", "1")
        time.sleep(1.2)
        self.factory("sweep")
        self.task_dir("open", "worker", "1-add-retries")


if __name__ == "__main__":
    unittest.main()
