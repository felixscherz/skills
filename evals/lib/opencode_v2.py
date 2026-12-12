"""Harbor agent for opencode 2.x.

Harbor 0.25's built-in `opencode` agent installs from the npm package
`opencode-ai`, which stops at 1.x: opencode 2.x ships only as GitHub release
binaries. Its CLI also changed: `--model` moved under `run`, and
`--dangerously-skip-permissions` became `--auto`. This class keeps everything
else from Harbor's agent (config, skills, the stdout-to-ATIF conversion, whose
event format 2.x kept) and replaces the install and the run command.

run-evals loads it with an import_path from evals/jobs/agents.toml and puts
this directory on PYTHONPATH.
"""

import shlex
from typing import override

from harbor.agents.installed.base import NonZeroAgentExitCodeError, with_prompt_template
from harbor.agents.installed.opencode import OpenCode
from harbor.environments.base import BaseEnvironment
from harbor.models.agent.context import AgentContext

RELEASES = "https://github.com/sst/opencode/releases/download"


class OpenCodeV2(OpenCode):
    @override
    def get_version_command(self) -> str | None:
        return "opencode --version"

    @override
    async def install(self, environment: BaseEnvironment) -> None:
        if not (self._version or "").startswith("2."):
            raise ValueError(f"evals run opencode 2.x only, pinned as 2.<minor>.<patch>, not {self._version!r}")
        await self.ensure_system_dependencies(environment, ("curl", "bash", "coreutils"))
        base = shlex.quote(f"{RELEASES}/v{self._version}")
        await self.exec_as_root(
            environment,
            command=(
                "set -euo pipefail; "
                'case "$(uname -m)" in x86_64|amd64) arch=x64;; aarch64|arm64) arch=arm64;; '
                '*) echo "unsupported arch $(uname -m)" >&2; exit 1;; esac; '
                "libc=; if ldd --version 2>&1 | grep -qi musl || [ -f /etc/alpine-release ]; then libc=-musl; fi; "
                'asset="opencode-linux-${arch}${libc}.tar.gz"; '
                "tmp=$(mktemp -d); cd \"$tmp\"; "
                f'curl -fsSL -o "$asset" {base}/"$asset"; '
                f"curl -fsSL -o SHA256SUMS {base}/SHA256SUMS; "
                'grep " ${asset}$" SHA256SUMS | sha256sum -c -; '
                'tar xzf "$asset"; install -m 0755 opencode /usr/local/bin/opencode; '
                'cd /; rm -rf "$tmp"; opencode --version'
            ),
        )

    @override
    @with_prompt_template
    async def run(
        self,
        instruction: str,
        environment: BaseEnvironment,
        context: AgentContext,
    ) -> None:
        # Mirrors OpenCode.run in Harbor 0.25 except for the opencode command line.
        self._instruction = instruction
        if not self.model_name:
            raise ValueError("Model name must be in the format provider/model_name")

        env = dict(self.model_connection.env)
        env["OPENCODE_FAKE_VCS"] = "git"
        env["XDG_DATA_HOME"] = (self.environment_logs_dir / "opencode" / "xdg-data").as_posix()
        env["XDG_STATE_HOME"] = (self.environment_logs_dir / "opencode" / "xdg-state").as_posix()

        if skills_command := self._build_register_skills_command():
            await self.exec_as_agent(environment, command=skills_command, env=env)
        if config_command := self._build_register_config_command():
            await self.exec_as_agent(environment, command=config_command, env=env)

        cli_flags = self.build_cli_flags()
        extra = (cli_flags + " ") if cli_flags else ""
        resume = "--continue " if self._resume else ""
        output = shlex.quote((self.environment_logs_dir / self._OUTPUT_FILENAME).as_posix())
        await self.exec_as_agent(
            environment,
            # --standalone runs a private server instead of 2.x's background service.
            command=(
                f"opencode run --standalone --model={shlex.quote(self._execution_model_name())} "
                f"--format=json {resume}{extra}--thinking --auto -- {shlex.quote(instruction)} "
                f"2>&1 </dev/null | stdbuf -oL tee {output}"
            ),
            env=env,
        )

        if messages := self._error_messages():
            raise NonZeroAgentExitCodeError("OpenCode emitted error event(s): " + "; ".join(messages[:3]))
