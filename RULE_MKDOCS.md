# RULE_MKDOCS

Writing rules for the MkDocs site under `docs/`.
Follow them when adding or editing any page, so every page looks and reads the same.

`docs/index.md`, `docs/tools/main-mcp.md`, and `docs/tools/sub-mcp.md` include sections of `README.md`; edit those in `README.md` (see [Links and structure](#7-links-and-structure)).

---

## 1. Page layout

Every page follows this order:

```markdown
# Page Title

<br/>

!!! abstract "Page Title"
    One to three sentences: what this page covers and where to go next.
    [Related page](path.md) · [Other page](path.md)

(optional overview diagram)

## Section

<br/>

Content…
```

| Rule | Example |
|---|---|
| Start with `# Title`, then `<br/>`, then one `!!! abstract` box | See every page in `docs/` |
| Put `<br/>` on its own line after each `##` heading | `## Install` → blank line → `<br/>` |
| Put the most-used content first, reference material last | Usage → Configuration → Troubleshooting → Structure |
| End with links to the next pages, or a `!!! success` box for results | `!!! success "Next"` |

---

## 2. Headings

| Rule | Correct | Wrong |
|---|---|---|
| Never write numbers in headings; the site numbers them | `## Tasks` | `## 1. Tasks` |
| Link to anchors without a number | `mcp-server.md#install` | `mcp-server.md#1-install` |
| Do not rename a heading that other pages link to without updating those links | `#connect-an-agent`, `#lock-rules` | — |
| Avoid two identical headings on one page; their anchors collide | `### Install QEMU`, `### Install Python` | `### Install` twice |

Before renaming a heading, search for links to it:

```bash
grep -rn "page.md#old-anchor" docs README.md AGENTS.md
```

---

## 3. Admonitions

Use admonitions instead of plain paragraphs for anything the reader must notice.
Indent the body by 4 spaces.

| Type | Use for | Example title |
|---|---|---|
| `!!! abstract` | Page summary, once at the top | `"Device Locks"` |
| `!!! info` | Background, how something works | `"Available now"` |
| `!!! note` | Small facts and exceptions | `"Limits of emulation"` |
| `!!! tip` | Shortcuts, recommended next step | `"Update"` |
| `!!! warning` | Preconditions, things that fail | `"Requirements"` |
| `!!! danger` | Hardware or safety risk | `"Tools that change device state"` |
| `!!! success` | Results and outcomes | `"Next"` |
| `??? example` | Collapsible long source: JSON files, full trees, schemas | `"Source: .vscode/tasks.json"` |

```markdown
!!! warning "Requirements"
    Install QEMU before using the virtual board.

??? example "Source: .vscode/settings.json"

    ```json
    { ... }
    ```
```

| Rule | Reason |
|---|---|
| Always give a short title in quotes | The title is what readers scan |
| Keep each box to one topic | Several small boxes read better than one long box |
| Tables and lists may go inside a box | Indent them by 4 spaces like any other body text |
| Put a file over ~30 lines in `??? example` | Keeps the page short; the reader opens it only when needed |

---

## 4. Tables

| Rule | Example |
|---|---|
| Prefer a table to a list of commands with one-line captions | `\| Goal \| Command \| VS Code \|` |
| Add a VS Code column when a Task or Run and Debug entry does the same job | `Firmware: Build Examples` |
| Put each name in backticks: files, commands, Tasks, flags | `` `get_devices` `` |
| Bold the one row the reader most likely needs | `\| **Install the server and connect an agent** \| … \|` |

---

## 5. Code blocks

| Rule | Example |
|---|---|
| Always set a language | ` ```bash `, ` ```toml `, ` ```json `, ` ```text ` |
| Write commands for Linux (bash) | `python3 -m venv .venv` |
| Show alternatives for the same step as content tabs | `=== "Claude Code (SSH)"` / `=== "Codex (SSH)"` |
| Number multi-step procedures, with the command under each step | `1. Select the OS.` + indented code block |
| Keep embedded copies of config files identical to the real file | Copy `configs/devices.example.toml` again after it changes |

```markdown
=== "Claude Code (SSH)"

    1. Register the server.

        ```bash
        claude mcp add linux-dev -- ssh -T dev-server workspace/installed/.venv/bin/linux-dev-mcp
        ```

=== "Codex (SSH)"

    1. Register the server.

        ```bash
        codex mcp add linux-dev -- ssh -T dev-server workspace/installed/.venv/bin/linux-dev-mcp
        ```
```

---

## 6. Mermaid diagrams

Draw flows with Mermaid, not with `↓` text arrows. There are three types; choose one before drawing.

| | General diagram | Functional diagram |
|---|---|---|
| Shows | One flow, from start to result | How the functions of a system are grouped and connected |
| Use for | The overview at the top of a page | System architecture, or several components with their own parts |
| Direction | `flowchart LR` | `flowchart TD` |
| Layout | Default, no header | ELK header, straight lines |
| `subgraph` | No | One for each functional group |
| Classes | `entry`, `result`, `focus` | The same three, `mcp`, `native`, `testing`, and `target` |
| Example | `docs/tools/device-locks.md` | `architecture` section of `README.md` |

The third type is the **area diagram**: one area of the functional diagram, drawn alone. It has the ELK header, the classes, and the colored groups of the functional diagram, but `flowchart LR` and at most about 15 nodes. Examples are in `docs/index.md` and `docs/tools/sub-mcp.md`.

Use the general diagram by default. Use the functional diagram only when the groups matter to the reader.

### Common rules

| Rule | Example |
|---|---|
| Quote every label | `NODE["label"]` |
| Break long labels with `<br/>` | `["Fails at once <br/> and names the holder"]` |
| Emphasize with the `focus` class, not with `**…**` | `class SERVER focus` |
| Do not use `<`, `>`, or `*` patterns inside labels, except `<br/>` | `{execution-id}` instead of `<execution-id>` |
| Color nodes with the shared classes below, not with new colors | `class START entry` |
| Keep the fills transparent and set no text color, so labels stay readable in light and dark mode | `fill:#1c7ed633` |
| Do not add the `mermaid2` plugin; Material renders the diagrams | — |

| Class | Color | Use for | Type |
|---|---|---|---|
| `entry` | Blue | Where the flow starts: AI agent, source file, fault | Both |
| `result` | Green | Intermediate steps and results: lock, firmware, log | Both |
| `focus` | Yellow, thick border | What the page is about: MCP server, virtual board, crash dump | Both |
| `mcp` | Orange, thin border | Sub MCP servers and the parts of the Main MCP; the Main MCP itself is `focus` | Functional |
| `native` | Teal | Linux native tools that a Sub MCP runs: `make`, `perf`, `openocd` | Functional |
| `testing` | Purple | Test side: test interface, test equipment | Functional |
| `target` | Pink | Device under test: embedded target | Functional |

### General diagram

Keep it to one short flow and emphasize one or two nodes with `focus`.

```text
flowchart LR
    START["Start"] --> MIDDLE["Step"] --> END["Result"]

    classDef entry fill:#1c7ed633,stroke:#1c7ed6,stroke-width:2px
    classDef result fill:#2f9e4433,stroke:#2f9e44,stroke-width:2px
    classDef focus fill:#f08c0033,stroke:#f08c00,stroke-width:4px,font-weight:bold
    class START entry
    class MIDDLE result
    class END focus
```

### Functional diagram

| Rule | Example |
|---|---|
| Start with the ELK header; `docs/javascripts/mermaid-elk.mjs` adds ELK to the site | `layout: elk` |
| Put each functional group in a titled `subgraph` | `subgraph Target["Embedded Target"]` |
| Give each group a dashed border and a lighter fill (`11`) in the color of its nodes; use a thick solid border for the groups that must stand out | `style Target fill:#e6498011,…` |
| Connect a line to the group when it is for all of its nodes, so it does not cross the title | `MCP --> Target` |
| Use `focus` only for the one to three key nodes | `class MCP focus` |
| Label a line only when its meaning is not clear; use a dotted line for a physical connection such as power | `-.->\|power / measure\|` |

```text
---
config:
  layout: elk
  flowchart:
    curve: step
---
flowchart TD
    subgraph Agent["AI Agent"]
        A1["Claude Code"]
        A2["Codex"]
    end

    MCP["MCP Server"]
    LOG["Log"]

    subgraph Target["Embedded Target"]
        T1["SoC"]
        T2["FPGA"]
    end

    A1 & A2 -->|command| MCP
    MCP --> Target
    MCP --> LOG

    classDef entry fill:#1c7ed633,stroke:#1c7ed6,stroke-width:2px
    classDef result fill:#2f9e4433,stroke:#2f9e44,stroke-width:2px
    classDef focus fill:#f08c0033,stroke:#f08c00,stroke-width:4px,font-weight:bold
    classDef mcp fill:#f08c0033,stroke:#f08c00,stroke-width:2px
    classDef native fill:#0c859933,stroke:#0c8599,stroke-width:2px
    classDef testing fill:#7048e833,stroke:#7048e8,stroke-width:2px
    classDef target fill:#e6498033,stroke:#e64980,stroke-width:2px
    class A1,A2 entry
    class LOG result
    class MCP focus
    class T1,T2 target
    style Agent fill:#1c7ed611,stroke:#1c7ed6,stroke-dasharray:5 5
    style Target fill:#e6498011,stroke:#e64980,stroke-width:3px
```

---

## 7. Links and structure

| Rule | Example |
|---|---|
| Use relative links to `.md` files | `[Install and Connect](../mcp-server.md)` |
| Getting Started explains setup; MCP explains use. Link each to the other | `[Tool Overview](tools/overview.md)` |
| Reuse README content by section instead of copying it | `--8<-- "README.md:transport"` |
| Keep the `<!-- --8<-- [start:…] -->` and `[end:…]` markers in `README.md` | `architecture`, `transport`, `roles` |
| List every implemented tool in the overview | `docs/tools/overview.md` |
| Add every new page to `nav` in `mkdocs.yml` | `- Device Locks: tools/device-locks.md` |
| Say for every tool and page whether it belongs to the Main MCP, a Sub MCP, or the Pipeline Runner | `nav` group `MCP`, first column of the tool overview |
| Keep the last `nav` item as the link to the profile page | `Go To My Profile Page` |
| Keep names identical to `.vscode/tasks.json` and workflows | `Mkdocs: Build Strict` |

---

## 8. Required extensions

These `mkdocs.yml` `markdown_extensions` entries support the rules above. Do not remove them.

| Extension | Used for |
|---|---|
| `admonition` | `!!!` boxes |
| `pymdownx.details` | `???` collapsible boxes |
| `pymdownx.superfences` (mermaid fence) | Mermaid diagrams and code inside boxes and tabs |
| `pymdownx.tabbed` (`alternate_style: true`) | `===` content tabs |
| `pymdownx.snippets` (`check_paths: true`) | README sections in `docs/index.md`, `docs/tools/main-mcp.md`, and `docs/tools/sub-mcp.md` |
| `pymdownx.emoji` | Icons such as `:fontawesome-brands-github:` |
| `md_in_html` | HTML blocks with Markdown inside |

---

## 9. Check before committing

```bash
python -m mkdocs serve -a 127.0.0.1:8000 # review the pages in the browser
python -m mkdocs build --strict           # fails on broken links and missing pages
```

| Check | How |
|---|---|
| No numbered headings | `grep -rnE "^#+ [0-9]+\. " docs --include=*.md` |
| Every page has an abstract | `grep -rLE "^!!! abstract" docs --include=*.md` |
| No text-arrow flows left | `grep -rn "        ↓" docs --include=*.md` |
