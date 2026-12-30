# local-ai-agent-mcp

Local AI Agent workflow with MCP, GitHub automation, and local test execution.

- AI Agent integration through MCP
- Local MCP based tool execution
- GitHub Issue based TEST automation
- Documentation-first project structure

## Agent Rule Files

`AGENTS.md` is the single source of project rules. `CLAUDE.md` only imports it.

```mermaid
flowchart LR
    CLAUDE["Claude Code"] --> CLAUDEMD["CLAUDE.md"]
    CLAUDEMD -->|"imports"| AGENTS["AGENTS.md <br/> main rules"]
    CODEX["Codex"] --> AGENTS
    AGENTS -->|"links"| RULE["docs/SKILL.md"]
    RULE -->|"applies to"| DOCS["docs/"]

    classDef entry fill:#1c7ed633,stroke:#1c7ed6,stroke-width:2px
    classDef result fill:#2f9e4433,stroke:#2f9e44,stroke-width:2px
    classDef focus fill:#f08c0033,stroke:#f08c00,stroke-width:4px,font-weight:bold
    class CLAUDE,CODEX entry
    class CLAUDEMD,RULE,DOCS result
    class AGENTS focus
```

| File | Role |
|------|------|
| [AGENTS.md](AGENTS.md) | Main rules shared by all agents; change rules here |
| [CLAUDE.md](CLAUDE.md) | Imports `AGENTS.md` for Claude Code; do not add rules |
| [docs/SKILL.md](docs/SKILL.md) | Writing rules for pages under `docs/` |

## Setup Python Envs

In VS Code, run the Task `Setup: Python Venv`. It works on Windows and Linux, and the `Mkdocs` Tasks use the `.venv` it creates.

To set it up in a terminal instead:

**Windows (PowerShell)**

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

**Linux / WSL2**

```bash
python3 -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt
```

`.venv` is specific to one OS. Use separate clones for Windows and WSL2.

To put the whole documentation into one HTML file that needs no web server and no internet, run the Task `Mkdocs: One HTML File`. It writes `mkdocs-site.html`.

To package the documentation as a desktop app, install Node.js and run the Task `Package : Mkdocs to Electron`. It creates a portable `.exe` on Windows or an AppImage on Linux in `electron/dist/`.

## Documentation

Details are in [docs/](docs/index.md).

| Topic | Document |
|-------|----------|
| Architecture | [System Design](docs/architecture/system-design.md) · [Automation Design](docs/architecture/automation-design.md) |
| MCP | [Gateway](docs/mcp/mcp_gateway.md) · [Local Server](docs/mcp/mcp_server_local.md) · [GitHub Server](docs/mcp/mcp_server_github.md) |
| Agents | [Claude](docs/agents/claude.md) · [Codex](docs/agents/codex.md) · [Ollama](docs/agents/ollama.md) |
| Environments | [OpenClaw on WSL2](docs/envs/openclaw_wsl2_setup.md) · [Self-hosted Runner](docs/envs/github_self_hosted_runner.md) · [GitHub Templates](docs/envs/github_templates.md) |

## License

**Copyright © 2026 Jeonghun Lee.** This project is free software under the **[GNU General Public License v3.0](LICENSE)** (`GPL-3.0-only`): the MCP servers, the desktop app of the site, the scripts, and the documentation.

| You may | Condition |
| :--- | :--- |
| **Use it**, also in a company and for commercial products | None |
| **Change it** for yourself or inside your company | None: you do not have to publish your changes |
| **Pass it on**, changed or not, also for money | With the **complete source**, under the **same license**, with the copyright notice and the text of the license. Say what you have changed |
| Put parts of it into your own program, and pass that on | Your program then needs the GPL-3.0 as well |

| Not covered by this license | License |
| :--- | :--- |
| **Your own projects** that the agents work on with this project | **Yours.** They stay separate programs, so the GPL-3.0 does not apply to them |
| Claude Code, Codex, Ollama and its models, OpenClaw | Their own |
| Packages, such as those of Electron and MkDocs | Their own |

**No warranty:** the program comes as it is, see sections 15 and 16 of the license.
