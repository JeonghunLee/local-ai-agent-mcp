---
name: write-docs
description: "How to write a page of the MkDocs site in docs/, so that every page looks and reads the same: layout, headings, boxes, tables, tabs, and Mermaid pictures. Use it before you add, change, rename, or split a page."
---

# Write the Documents

1. **Look at a similar page**, and copy its form. The rules are below.
2. **Give the page its name:** the menu in `mkdocs.yml`, the title, and the file are the same, or nearly. After renaming, add the old name to `PAGES` in `scripts/site_pages.py`.
3. **Mark what does not exist yet** as **Planned**. Write only what the source really does.
4. **Look at the page in the browser**, also at its pictures.
5. **Check it:** `python -m mkdocs build --strict` and `python scripts/check_docs.py`.

These rules come from the repository [mkdocs_template_A](https://github.com/JeonghunLee/mkdocs_template_A), and its page **Write a Page** shows each element. Keep the rules short, and the same in all repositories.

---

## Page layout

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
| Never put a table directly below a heading, also below `###` and `####`: first a sentence that explains it, or at least `<br/>` | `### Find Them` → sentence → table |
| Put the most-used content first, reference material last | Usage → Configuration → Troubleshooting → Structure |
| End with links to the next pages, or a `!!! success` box for results | `!!! success "Next"` |

---

## Headings

**On this page**, the menu on the right, must be visible as a whole on one screen, without scrolling. It is the summary of the page:

- **At most 20 entries**, better about ten: `##` and `###` together. `####` is for details: links reach it, but the menu does not show it.
- **In levels:** `##` is a step or a topic, in the order in which the reader needs it; `###` is a part of it. A single `###` below a `##` is not needed.
- **Short titles:** one to four words, such as `## Install`, `### Permissions`.
- **Too long?** Things of the same kind become tabs (`===`), details a closed box (`???`), and a topic of its own a new page.

### Tabs instead of repeated headings

If three or more headings have the same kind of content, such as one table for each kind of result or tool, **use tabs**. The menu then has one entry instead of many, and the reader selects what is needed:

```markdown
## Results

Select a kind of result:

=== "Build Results"

    | Date | Name | Latest |
    |---|---|---|

=== "Test Results"

    | Date | Name | Latest |
    |---|---|---|
```

- One sentence above says what to select. At most about seven tabs with short names, so that they fit in one row.
- Do not use tabs for steps that the reader does one after another, or for a part that other pages link to: a tab has no link.

### Names

| Rule | Correct | Wrong |
|---|---|---|
| The menu on the left, the title, and the file have the same name, so that people know the page from its address. If that is not possible, the file has words of the title. Only `index.md` and the `Overview` of a group differ | `- Install Tools: install-tools.md` with `# Install Tools` | `server.md` for `# Install Tools` |
| After renaming a file, add its old name to `PAGES` in `scripts/site_pages.py`, so that old links still work | `"old-name": "new-name"` | - |
| Never write numbers in headings; the site numbers them | `## Tasks` | `## 1. Tasks` |
| Link to anchors without a number | `install-tools.md#permissions` | `install-tools.md#1-permissions` |
| Do not rename a heading that other pages link to without updating those links | `#permissions` | — |
| Avoid two identical headings on one page; their anchors collide | `### Install Pandoc`, `### Install Python` | `### Install` twice |

Before renaming a heading, search for links to it:

```bash
grep -rn "page.md#old-anchor" docs README.md AGENTS.md
```

---

## Admonitions

**Use many boxes** instead of plain paragraphs. Indent the body by 4 spaces. When a box gets long, close it:

| Write | The reader sees | For |
|---|---|---|
| `!!!` | Always open | What is short, or must be read: summary, warning |
| **`???`** | Only the title; a click opens it | **More than 12 lines**: details, logs, examples. A long table gets [a button](#long-tables) instead |
| `???+` | Open; a click closes it | Long, but needed at first |

`abstract`, `warning`, `danger`, and "How to read the picture" always stay open. The title of a closed box must say what is in it.

| Type | Use for | Example title |
|---|---|---|
| `!!! abstract` | Page summary, once at the top | `"Build the Site"` |
| `!!! info` | Background, how something works | `"How it works"` |
| `!!! note` | Small facts and exceptions | `"Only on Windows"` |
| `!!! tip` | Shortcuts, recommended next step | `"Update"` |
| `!!! warning` | Preconditions, things that fail | `"Requirements"` |
| `!!! danger` | Loss of data, or a safety risk | `"This deletes the files"` |
| `!!! success` | Results and outcomes | `"Next"` |
| `??? example` | Collapsible long source: JSON files, full trees, schemas | `"Source: .vscode/tasks.json"` |

```markdown
!!! warning "Requirements"
    Install Node.js before you make the package.

??? example "Source: .vscode/settings.json"

    ```json
    { ... }
    ```
```

Explain a topic or a picture with boxes, in this order:

1. `!!! info "Terms"`: what the words mean.
2. `!!! question "Why is this important"`, or `!!! warning` if a mistake is dangerous: what goes wrong otherwise.
3. The picture or the steps, with a table of what to do or check. Put a picture into the box that explains it.

Every screen capture needs all of this:

| Rule | Reason |
|---|---|
| **A box with a table** "On the screen / Meaning" below the picture | A picture alone does not explain itself |
| Alternative text that tells what is on it | For search and for readers who cannot see it |
| Real output only; say so if colors were added | Invented screens become wrong instructions |
| The way to this screen above the picture, with arrows: **Settings → Pages → Source** | The reader has to find it first |
| No account, host name, IP address, serial number, or token | The site is public |
| Pictures are in `docs/imgs/` | Everybody finds them there |

**`!!!` works only in MkDocs.** GitHub shows it as plain text. In issues, comments, pull requests, releases, and `README.md`, use tables and headings, or the boxes of GitHub:

```markdown
> [!WARNING]
> Text of the box
```

| Rule | Reason |
|---|---|
| Always give a short title in quotes | The title is what readers scan |
| Keep each box to one topic | Several small boxes read better than one long box |
| **Begin the title of a box with what it is about**, then `:` and the message: `!!! warning "Size of the model: only 6 GB was tried"`. Fixed titles such as "Next", "Terms", and "How to read the picture" stay | The title alone tells the reader where to look, also when the box is closed |
| **Put a box, `!!!` and `???`, directly above what it is about**: the table, the list, or the steps, and below the heading | Below it, nobody reads it. Only the explanation of a picture is below it, and in `docs/tests/` the result comes first |
| Tables and lists may go inside a box | Indent them by 4 spaces like any other body text |
| Write a command that the reader types as a ```` ```bash ```` block, not in a sentence or a table | A block has a button to copy it |

---

## Tables

| Rule | Example |
|---|---|
| Prefer a table to a list of commands with one-line captions | `\| Goal \| Command \| VS Code \|` |
| Add a VS Code column when a Task or Run and Debug entry does the same job | `Mkdoc: Build Strict` |
| Put each name in backticks: files, commands, Tasks, flags | `` `mkdocs.yml` `` |
| Bold the one row the reader most likely needs | `\| **Start the local site** \| … \|` |

---

## Code blocks

| Rule | Example |
|---|---|
| Always set a language | ` ```bash `, ` ```powershell `, ` ```json `, ` ```text ` |
| Show alternatives for the same step as content tabs | `=== "Windows"` / `=== "Linux"` |
| Number multi-step procedures, with the command under each step | `1. Select the OS.` + indented code block |
| Keep embedded copies of config files identical to the real file | Copy `.vscode/tasks.json` again after it changes |

```markdown
=== "Windows"

    1. Create `.venv`.

        ```powershell
        python -m venv .venv
        ```

=== "Linux"

    1. Create `.venv`.

        ```bash
        python3 -m venv .venv
        ```
```

---

## Mermaid diagrams

Draw flows with Mermaid, not with `↓` text arrows. There are three types; choose one before drawing.

| | General diagram | Functional diagram |
|---|---|---|
| Shows | One flow, from start to result | How the functions of a system are grouped and connected |
| Use for | The overview at the top of a page | System architecture, or several components with their own parts |
| Direction | `flowchart LR` | `flowchart TD` |
| Layout | Default, no header | ELK header: groups, and lines with round corners |
| `subgraph` | From about seven nodes | One for each functional group |
| Classes | `entry`, `result`, `focus` | The same three, `part`, `tool`, `testing`, and `target` |

The third type is the **area diagram**: one area of the functional diagram, drawn alone. It has the ELK header, the classes, and the colored groups of the functional diagram, but `flowchart LR` and at most about 15 nodes.

**A simple picture stays simple:** up to about six nodes, one short flow. **A complex one never becomes one long straight row:** put what belongs together into a `subgraph`, let the flow branch or turn, and use the ELK header, which draws the lines with round corners.

**The simplest picture that answers the question is the best:** one line, from left to right or from top to bottom, and equal parts as a grid in one box.

Boxes get their round corners from `docs/javascripts/mermaid-init.js`: write nothing for them. The width of a box follows its text; for parts of equal rank add `class A,B,C same`, or `wide` for the large boxes, and all have the same size.

**Every picture has colors, and one to three nodes that stand out** with `focus`. It must be readable in the light **and** the dark mode: look at both.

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
| `docs/javascripts/mermaid-init.js` has the settings of all diagrams, and adds ELK. GitHub does not read it | `curve: "step"` |

| Class | Color | Use for | Type |
|---|---|---|---|
| `entry` | Blue | Where the flow starts: A person, a source file | Both |
| `result` | Green | Intermediate steps and results: a file, a log | Both |
| `focus` | Yellow, thick border | What the page is about: the tool that is explained | Both |
| `part` | Orange, thin border | The parts of what the page is about; that itself is `focus` | Functional |
| `tool` | Teal | Programs that a part runs: `make`, `git` | Functional |
| `testing` | Purple | Tests, and what they need | Functional |
| `target` | Pink | What is changed or tested at the end: a device, a site | Functional |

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
| Start with the ELK header; `docs/javascripts/mermaid-init.js` adds ELK to the site | `layout: elk` |
| Put each functional group in a titled `subgraph` | `subgraph Target["Target"]` |
| Give each group a dashed border and a lighter fill (`11`) in the color of its nodes; use a thick solid border for the groups that must stand out | `style Target fill:#e6498011,…` |
| Connect a line to the group when it is for all of its nodes, so it does not cross the title | `SERVER --> Target` |
| Use `focus` only for the one to three key nodes | `class SERVER focus` |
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

    SERVER["Server"]
    LOG["Log"]

    subgraph Target["Target"]
        T1["SoC"]
        T2["FPGA"]
    end

    A1 & A2 -->|command| SERVER
    SERVER --> Target
    SERVER --> LOG

    classDef entry fill:#1c7ed633,stroke:#1c7ed6,stroke-width:2px
    classDef result fill:#2f9e4433,stroke:#2f9e44,stroke-width:2px
    classDef focus fill:#f08c0033,stroke:#f08c00,stroke-width:4px,font-weight:bold
    classDef part fill:#f08c0033,stroke:#f08c00,stroke-width:2px
    classDef tool fill:#0c859933,stroke:#0c8599,stroke-width:2px
    classDef testing fill:#7048e833,stroke:#7048e8,stroke-width:2px
    classDef target fill:#e6498033,stroke:#e64980,stroke-width:2px
    class A1,A2 entry
    class LOG result
    class SERVER focus
    class T1,T2 target
    style Agent fill:#1c7ed611,stroke:#1c7ed6,stroke-dasharray:5 5
    style Target fill:#e6498011,stroke:#e64980,stroke-width:3px
```

---

### Long tables

The reader should scroll little. A table with **more than 10 rows shows only the first 6**, and a button **Show all … rows** below it shows the others. `docs/javascripts/long-tables.js` does it for every table by itself, so write the table as usual:

- Put the most important rows first: only these are visible at once.
- A long table of different kinds becomes [tabs](#tabs-instead-of-repeated-headings). Do not put a long table into `???` only because it is long.

---

## Links and structure

**Always link related content to its page of this site**, so that the reader never has to search:

- The first time that a section names a tool, a command, or a setting with a page of its own, link it there, as close as possible: `[Pandoc](export-with-pandoc.md#install-pandoc)`.
- The box at the top links to the pages before and after, and the box "Next" at the end to the next step. If two pages belong together, each one links to the other.
- Write each thing in one place, and link to it instead of repeating it. Do not link the same word again and again in one section.

| Rule | Example |
|---|---|
| Use relative links to `.md` files | `[Install Tools](../install-tools.md)` |
| Add every new page to `nav` in `mkdocs.yml` | `- Install Tools: install-tools.md` |
| Reuse a section of `README.md` instead of copying it, between its markers `<!-- --8<-- [start:name] -->` and `[end:name]` | `--8<-- "README.md:name"` |
| Keep names identical to `.vscode/tasks.json` and workflows | `Mkdoc: Build Strict` |

---

## Required extensions

These `mkdocs.yml` `markdown_extensions` entries support the rules above. Do not remove them.

| Extension | Used for |
|---|---|
| `admonition` | `!!!` boxes |
| `pymdownx.details` | `???` collapsible boxes |
| `pymdownx.superfences` (mermaid fence) | Mermaid diagrams and code inside boxes and tabs |
| `pymdownx.tabbed` (`alternate_style: true`) | `===` content tabs |
| `pymdownx.snippets` (`check_paths: true`) | Sections of `README.md` in a page |
| `pymdownx.emoji` | Icons such as `:fontawesome-brands-github:` |
| `md_in_html` | HTML blocks with Markdown inside |
| `toc` (`toc_depth: 3`) | On this page without `####` |

These files belong to the rules too: `docs/javascripts/` (long tables, Mermaid), `docs/stylesheets/`, `scripts/site_pages.py` (a hook: old addresses, and no empty line below a heading), and `exclude_docs: SKILL.md`, so that this file is not a page.

---

## Check before committing

```bash
python -m mkdocs serve -a 127.0.0.1:8000 # review the pages in the browser
python -m mkdocs build --strict          # fails on broken links and missing pages
python scripts/check_docs.py             # finds what does not follow these rules
```

`scripts/check_docs.py` finds names that differ, too many headings, long open boxes, tables directly below a heading, pictures without colors, and pages without a link. By hand:

| Check | How |
|---|---|
| No text-arrow flows left | `grep -rn "        ↓" docs --include=*.md --exclude=SKILL.md` |

---

## Only in this repository

The text above is the same in all repositories: change it in [mkdocs_template_A](https://github.com/JeonghunLee/mkdocs_template_A), and copy it. What is different here is in this section, and is stronger than the text above:

- **본문은 한국어, 제목(`#`, `##`, `###`)은 영어.** 서술형 문장 대신 짧게 쓴다: `실행됩니다` → `실행`. 기술 용어(Agent, Tool, Model)는 영어 그대로.
- **파일 이름은 소문자와 `_`**: `mcp_gateway.md`. 이미지는 `docs/imgs/`에 `소문자_00.png`.
- `README.md`는 짧은 요약. GitHub에서 보이지 않는 문법(`!!!`, `???`, `===`)은 쓰지 않는다.
