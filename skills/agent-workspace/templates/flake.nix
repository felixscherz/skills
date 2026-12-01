{
  description = "{{project}} workspace: the harnesses and tools every workspace of the project runs";

  inputs = {
    # Claude Code, opencode, and other agents, packaged and updated daily.
    llm-agents.url = "github:numtide/llm-agents.nix";
    nixpkgs.follows = "llm-agents/nixpkgs";
  };

  outputs = { nixpkgs, llm-agents, ... }:
    let
      systems = [ "aarch64-darwin" "x86_64-darwin" "aarch64-linux" "x86_64-linux" ];
      forAllSystems = f: nixpkgs.lib.genAttrs systems (system:
        f nixpkgs.legacyPackages.${system} llm-agents.packages.${system});
    in {
      devShells = forAllSystems (pkgs: agents: {
        default = pkgs.mkShell {
          packages = [
            agents.claude-code
            agents.opencode2  # opencode v2; its binary is `opencode2`
            pkgs.git
            pkgs.gh
            pkgs.ripgrep
            pkgs.jq
          ];
          # The versions come from flake.lock; the harnesses must not replace themselves.
          DISABLE_AUTOUPDATER = "1";
          OPENCODE_DISABLE_AUTOUPDATE = "1";
        };
      });
    };
}
