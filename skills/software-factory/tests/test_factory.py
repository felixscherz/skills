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

    def human_review(self, *args, **kw):
        return self.factory(*args, cwd=self.root / "human-review", **kw)

    def design(self, *args, **kw):
        return self.factory(*args, cwd=self.root / "design", **kw)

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

    def fake_harness(self, script, workers=2):
        harness = Path(self.tmp.name) / "harness.sh"
        harness.write_text("#!/bin/sh\n" + textwrap.dedent(script))
        harness.chmod(0o755)
        with open(self.root / "factory.env", "a") as fh:
            fh.write(f"HARNESS_CMD={harness} {{prompt}}\nWORKERS={workers}\n")

    def supervise_once(self):
        try:
            proc = subprocess.run([str(self.root / "bin" / "factory"), "supervise", "--once"],
                                  capture_output=True, text=True, timeout=20)
        except subprocess.TimeoutExpired as e:
            self.fail(f"the supervisor kept starting runs:\n{e.stdout.decode()}")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        return proc.stdout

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
    def test_creates_roles_and_board(self):
        for role in ("orchestrator", "design", "human-review", "worker"):
            self.assertTrue((self.root / role / "AGENTS.md").is_file())
        for d in ("draft", "open", "claimed", "blocked", "review", "done"):
            self.assertTrue((self.root / "board" / "tasks" / d).is_dir())
        self.assertEqual(self.commits(), ["factory init factory factory"])

    def test_the_workspace_agents_md_names_the_factorys_memory(self):
        agents = (self.project / "AGENTS.md").read_text()
        self.assertIn(f"agent memory at {self.root / 'board' / 'notes'}", agents)
        self.assertIn("Load the `agent-memory` skill", agents)

    def test_keeps_what_the_workspace_agents_md_already_says(self):
        project = Path(self.tmp.name).resolve() / "other"
        project.mkdir()
        (project / "AGENTS.md").write_text("# Other\n\nUse uv.\n")
        subprocess.run(["python3", str(FACTORY), "init", str(project / "factory")], check=True, capture_output=True)
        agents = (project / "AGENTS.md").read_text()
        self.assertTrue(agents.startswith("# Other\n\nUse uv.\n"))
        self.assertIn(f"agent memory at {project / 'factory' / 'board' / 'notes'}", agents)

    def test_leaves_the_workspace_alone_when_asked(self):
        project = Path(self.tmp.name).resolve() / "other"
        project.mkdir()
        subprocess.run(["python3", str(FACTORY), "init", str(project / "factory"), "--no-workspace-agents-md"],
                       check=True, capture_output=True)
        self.assertFalse((project / "AGENTS.md").exists())

    def test_refuses_a_folder_that_is_not_empty(self):
        proc = subprocess.run(["python3", str(FACTORY), "init", str(self.root)], capture_output=True, text=True)
        self.assertEqual(proc.returncode, 1)
        self.assertIn("not empty", proc.stderr)

    def test_refuses_to_run_a_factory_made_before_interactive_roles(self):
        (self.root / "orchestrator" / "AGENTS.md").write_text("# Orchestrator\n")
        proc = self.factory("supervise", "--once", check=False)
        self.assertEqual(proc.returncode, 1)
        self.assertIn("Upgrade a factory", proc.stderr)
        self.assertNotIn("supervising", proc.stdout)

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
        self.orchestrator("task", "new", "Sketch the parser", "--role", "design")
        proc = self.worker(1, "task", "claim", "1", check=False)
        self.assertIn("for role design", proc.stderr)

    def test_worker_tasks_start_as_drafts_until_the_orchestrator_readies_them(self):
        self.worker(1, "task", "new", "Split the parser")
        self.task_dir("draft", "1-split-the-parser")
        refused = self.worker(1, "task", "ready", "1", check=False)
        self.assertIn("Only orchestrator", refused.stderr)
        self.orchestrator("task", "ready", "1")
        self.task_dir("open", "worker", "1-split-the-parser")

    def test_tasks_from_a_design_session_wait_for_the_orchestrator(self):
        self.design("task", "new", "Extract the retry policy", "--body", "Design: decisions/x.md")
        self.task_dir("draft", "1-extract-the-retry-policy")
        refused = self.design("task", "ready", "1", check=False)
        self.assertIn("Only orchestrator", refused.stderr)

    def test_every_change_is_a_commit_by_its_agent(self):
        self.orchestrator("task", "new", "Add retries")
        self.worker(1, "task", "claim", "1")
        self.assertEqual(self.commits()[:2], ["worker-1 worker-1: claim #1", "orchestrator orchestrator: new task Add retries"])


class QuestionTest(FactoryTest):
    def test_question_blocks_the_task_until_answered_then_returns_it_to_its_holder(self):
        self.orchestrator("task", "new", "Add retries")
        self.worker(1, "task", "claim", "1")
        self.worker(1, "task", "ask", "1", "Which module owns retries?", "--role", "design")
        self.task_dir("blocked", "1-add-retries")
        self.task_dir("open", "design", "2-which-module-owns-retries")

        self.design("task", "done", "2", "--answer", "The billing client")
        self.factory("sweep")

        task = self.task_dir("claimed", "worker-1", "1-add-retries")
        self.assertIn("The billing client", (task / "answers" / "2-design.md").read_text())


class InteractiveRoleTest(FactoryTest):
    def add_role(self, name, interactive):
        (self.root / name).mkdir()
        head = "---\ninteractive: true\n---\n\n" if interactive else ""
        (self.root / name / "AGENTS.md").write_text(f"{head}# {name}\n")

    def test_status_shows_what_waits_in_every_interactive_role(self):
        self.add_role("triage", interactive=True)
        self.orchestrator("task", "new", "Sketch the parser", "--role", "design")
        self.orchestrator("task", "new", "Sort the inbox", "--role", "triage")
        self.orchestrator("task", "new", "Add retries")
        out = self.factory("status").stdout
        waiting, _, rest = out.partition("Draft")
        self.assertIn("#1 Sketch the parser  [design]", waiting)
        self.assertIn("#2 Sort the inbox  [triage]", waiting)
        self.assertNotIn("Add retries", waiting)
        self.assertIn("#3 Add retries  [worker]", rest)

    def test_a_session_in_an_interactive_role_folder_needs_no_agent_id(self):
        self.add_role("triage", interactive=True)
        self.orchestrator("task", "new", "Sort the inbox", "--role", "triage")
        self.factory("task", "done", "1", cwd=self.root / "triage")
        self.task_dir("done", "1-sort-the-inbox")

    def test_the_supervisor_starts_only_roles_that_are_not_interactive(self):
        self.add_role("linter", interactive=False)
        self.add_role("triage", interactive=True)
        out = subprocess.run([str(self.root / "bin" / "factory"), "supervise", "--once"],
                             capture_output=True, text=True, timeout=20).stdout
        self.assertIn("roles: linter, worker)", out)


class ReviewTest(FactoryTest):
    def submit(self, risk, *prs):
        self.orchestrator("task", "new", "Add retries")
        self.worker(1, "task", "claim", "1")
        args = [a for pr in prs for a in ("--pr", pr)]
        return self.worker(1, "task", "submit", "1", "--risk", risk, "--reason", "small", *args, check=False)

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

    def test_high_risk_goes_to_the_human_review_desk_and_lands_when_the_pr_is_merged(self):
        self.hook("is-landed", 'echo "merged: $TASK_PRS"; exit 0\n')
        self.submit("high", "https://example.test/pr/1")
        self.task_dir("open", "human-review", "2-review-1-add-retries")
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
        self.task_dir("open", "human-review", "2-review-1-add-retries")

    def test_a_human_review_signoff_lands_a_high_risk_task(self):
        self.submit("high")
        self.human_review("task", "signoff", "2")
        self.factory("sweep")
        self.task_dir("done", "1-add-retries")

    def test_each_risk_level_names_its_review_role(self):
        with open(self.root / "factory.env", "a") as fh:
            fh.write("REVIEW_ROLE_LOW=design\n")
        self.submit("low")
        self.task_dir("open", "design", "2-review-1-add-retries")

    def test_high_risk_must_be_reviewed_in_an_interactive_role(self):
        with open(self.root / "factory.env", "a") as fh:
            fh.write("REVIEW_ROLE_HIGH=worker\n")
        refused = self.submit("high")
        self.assertEqual(refused.returncode, 1)
        self.assertIn("REVIEW_ROLE_HIGH", refused.stderr)
        self.task_dir("claimed", "worker-1", "1-add-retries")

    def test_a_failed_merge_goes_to_the_orchestrator(self):
        with open(self.root / "factory.env", "a") as fh:
            fh.write("AUTO_MERGE=yes\n")
        self.hook("is-landed", "exit 1\n")
        self.hook("merge", "exit 1\n")
        self.submit("low", "https://example.test/pr/1")
        self.worker(2, "task", "signoff", "2")
        self.factory("sweep")
        self.task_dir("open", "orchestrator", "3-merge-failed-for-1")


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


class SupervisedOrchestratorTest(FactoryTest):
    def configure(self, *lines):
        with open(self.root / "factory.env", "a") as fh:
            fh.write("".join(f"{line}\n" for line in lines))

    def supervised_orchestrator(self, *args, **kw):
        return self.factory(*args, agent="orchestrator-1", role="orchestrator", run="orchestrator-1@a",
                            cwd=self.root / "orchestrator", **kw)

    def test_with_a_slot_the_supervisor_turns_a_request_into_work_without_the_human(self):
        self.fake_harness("""
            id=$(factory task list --open | head -1 | sed 's/^#\\([0-9]*\\).*/\\1/')
            [ -n "$id" ] || exit 0
            factory task claim "$id"
            [ "$AGENT_ROLE" = orchestrator ] && factory task new "Build it"
            factory task done "$id"
        """)
        self.configure("SLOTS_ORCHESTRATOR=1", "ESCALATION_ROLE=human-review")
        self.orchestrator("task", "new", "Request: add drifting", "--role", "orchestrator")
        out = self.supervise_once()
        self.assertIn("roles: orchestrator, worker)", out)
        self.assertIn("started orchestrator-1", out)
        self.task_dir("done", "1-request-add-drifting")
        self.task_dir("done", "2-build-it")

    def test_supervise_refuses_while_escalation_would_wake_the_orchestrator_itself(self):
        self.configure("SLOTS_ORCHESTRATOR=1")
        proc = self.factory("supervise", "--once", check=False)
        self.assertEqual(proc.returncode, 1)
        self.assertIn("ESCALATION_ROLE", proc.stderr)
        self.assertNotIn("supervising", proc.stdout)

    def test_escalation_goes_to_the_escalation_role_and_blocks_the_task_until_answered(self):
        self.configure("SLOTS_ORCHESTRATOR=1", "ESCALATION_ROLE=human-review")
        self.orchestrator("task", "new", "Request: add drifting", "--role", "orchestrator")
        self.supervised_orchestrator("task", "claim", "1")
        self.supervised_orchestrator("task", "escalate", "1", "Is drifting in scope?")
        self.task_dir("blocked", "1-request-add-drifting")
        self.task_dir("open", "human-review", "2-is-drifting-in-scope")

        self.human_review("task", "done", "2", "--answer", "Yes")
        self.factory("sweep")
        task = self.task_dir("claimed", "orchestrator-1", "1-request-add-drifting")
        self.assertIn("Yes", (task / "answers" / "2-human-review.md").read_text())

    def test_escalating_to_your_own_role_is_refused(self):
        self.configure("SLOTS_ORCHESTRATOR=1")
        self.orchestrator("task", "new", "Request: add drifting", "--role", "orchestrator")
        self.supervised_orchestrator("task", "claim", "1")
        refused = self.supervised_orchestrator("task", "escalate", "1", "Is drifting in scope?", check=False)
        self.assertEqual(refused.returncode, 1)
        self.assertIn("ESCALATION_ROLE", refused.stderr)
        self.task_dir("claimed", "orchestrator-1", "1-request-add-drifting")

    def test_status_lists_tasks_of_a_supervised_role_as_open_not_waiting(self):
        self.configure("SLOTS_ORCHESTRATOR=1", "ESCALATION_ROLE=human-review")
        self.orchestrator("task", "new", "Request: add drifting", "--role", "orchestrator")
        waiting, _, rest = self.factory("status").stdout.partition("Draft")
        self.assertNotIn("add drifting", waiting)
        self.assertIn("#1 Request: add drifting  [orchestrator]", rest)

    def test_high_risk_may_not_go_to_a_role_the_supervisor_runs(self):
        self.configure("SLOTS_HUMAN_REVIEW=1")
        self.orchestrator("task", "new", "Add retries")
        self.worker(1, "task", "claim", "1")
        refused = self.worker(1, "task", "submit", "1", "--risk", "high", "--reason", "auth", check=False)
        self.assertEqual(refused.returncode, 1)
        self.assertIn("REVIEW_ROLE_HIGH", refused.stderr)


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
