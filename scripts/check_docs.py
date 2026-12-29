"""Check that the pages in docs/ follow the rules of docs/SKILL.md.

    python scripts/check_docs.py

It needs only Python, and prints each mistake with its file and line.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"

# Only these lines differ between the repositories.
GENERATED = r"(?!)"  # pages that a program writes, below docs/, such as r"tests/"; they are not checked
LIGHT_PANEL = False  # True if a stylesheet draws the pictures on a light panel in the dark mode

MENU_ENTRIES = 20  # headings of the levels 2 and 3 on one page
BOX_LINES = 12  # of a box that is always open
ROW_NODES = 6  # of a picture in one straight row


def pages() -> dict:
    """Return the text of the pages that people write, by their name below docs/."""
    names = {path.relative_to(DOCS).as_posix(): path for path in sorted(DOCS.rglob("*.md")) if path.name != "SKILL.md"}
    return {name: path.read_text(encoding="utf-8") for name, path in names.items() if not re.match(GENERATED, name)}


def without_code(text: str) -> str:
    """Return the text without the code blocks, but with their lines, so that the numbers stay."""
    return re.sub(r"^([ \t]*)(`{3,}|~{3,}).*?^\1\2[`~]*[ \t]*$", lambda match: "(code)" + "\n" * match[0].count("\n"), text, flags=re.DOTALL | re.MULTILINE)


def menu(texts: dict) -> list:
    """People find a page by the same name in the menu, in its title, and in its address."""
    settings, found = (ROOT / "mkdocs.yml").read_text(encoding="utf-8"), []
    entries = re.findall(r"^ +- [\"']?(.+?)[\"']? *: +([\w/.-]+\.md) *(?:#.*)?$", settings, re.MULTILINE)
    for name, page in entries:
        title = re.search(r"^# (.+?) *$", without_code(texts.get(page, "")), re.MULTILINE)
        if not title or Path(page).stem in ("index", "overview"):
            continue
        if name not in (title[1], "Overview"):
            found.append(f"mkdocs.yml: the menu says {name}, and the title of {page} is {title[1]}")
        if not all(word in re.sub(r"[^a-z0-9]", "", title[1].lower()) for word in re.split(r"[-_]", Path(page).stem.lower())):
            found.append(f"docs/{page}: its name must have the words of its title: {title[1]}")
    listed = {page for _, page in entries}
    return found + [f"mkdocs.yml: {page} is not in the menu" for page in texts if page not in listed]


def layout(name: str, text: str) -> list:
    """Headings, boxes, and tables."""
    plain, found = without_code(text), []

    def add(match, message: str) -> None:
        found.append(f"docs/{name}:{plain[:match.start()].count(chr(10)) + 1}: {message}")

    if not re.search(r"\A\s*(?:---\n.*?\n---\s*)?# ", plain, re.DOTALL):
        found.append(f"docs/{name}:1: the page needs a title: # Title")
    if not re.search(r"^!!! abstract", plain, re.MULTILINE):
        found.append(f'docs/{name}: the box at the top is missing: !!! abstract "Title"')
    headings = re.findall(r"^#{2,3} +(.+?) *$", plain, re.MULTILINE)
    if len(headings) > MENU_ENTRIES:
        found.append(f"docs/{name}: On this page has {len(headings)} entries, more than one screen shows: at most {MENU_ENTRIES}")
    for title in sorted({title for title in headings if headings.count(title) > 1}):
        found.append(f"docs/{name}: the heading {title} is there twice: use tabs, or other names")
    for match in re.finditer(r"^#{2,6} +\d+\.\s", plain, re.MULTILINE):
        add(match, "no number in a heading, the site numbers them")
    for match in re.finditer(r"^#{2,6} .*\n\s*\|", plain, re.MULTILINE):
        add(match, "a table directly below the heading: write a sentence between them")
    for match in re.finditer(r'^( *)!!! (?:info|note|tip|question|example)\b.*\n((?:\1 {4}.*\n|[ \t]*\n)*)', text, re.MULTILINE):
        lines = sum(bool(line.strip()) for line in match[2].split("\n"))
        if lines > BOX_LINES:
            found.append(f"docs/{name}:{text[:match.start()].count(chr(10)) + 1}: this box has {lines} lines: close it with ???")
    inside = None  # the fence of the code block that is open
    for number, line in enumerate(text.split("\n"), 1):
        fence = re.match(r"\s*(`{3,}|~{3,})(.*)$", line)
        if fence and inside is None:
            inside = fence[1]
            if not fence[2].strip():
                found.append(f"docs/{name}:{number}: the code block needs a language, such as bash or text")
        elif fence and fence[1].startswith(inside) and not fence[2].strip():
            inside = None
    return found


def pictures(name: str, text: str) -> list:
    """Colors, an emphasis, groups, and a text that is readable in the dark mode."""
    found = []
    for match in re.finditer(r"^ *```mermaid *\n(.*?)^ *```", text, re.DOTALL | re.MULTILINE):
        where, picture = f"docs/{name}:{text[:match.start()].count(chr(10)) + 1}", match[1]
        if not re.search(r"^\s*(?:flowchart|graph)\b", picture, re.MULTILINE):  # a sequence or a Gantt chart has its own colors
            continue
        if "classDef" not in picture or not re.search(r"stroke-width: ?[45]px", picture):
            found.append(f"{where}: the picture needs colors and an emphasis: classDef, and focus with stroke-width:4px")
        for group in re.findall(r"^\s*subgraph (\w+)", picture, re.MULTILINE):
            if not re.search(rf"(?:style|class) (?:\w+,)*{group}\b", picture):
                found.append(f"{where}: the group {group} needs a style with a transparent fill")
        if not LIGHT_PANEL and re.search(r"^\s*(?:classDef|style) .*(?:fill:#(?![0-9a-fA-F]{8}\b)|[ ,]color:)", picture, re.MULTILINE):
            found.append(f"{where}: the text is not readable in the dark mode: use a transparent fill such as #1c7ed633, and no color")
        nodes = set(re.findall(r'\b(\w+)(?:\[|\(|\{)+"', picture))
        starts = re.findall(r"\b(\w+)(?:[\[({]+\"[^\"]*\"[\])}]+)? *(?=[-=.<]+[->])", picture)
        ends = re.findall(r"[-=.]>(?:\|[^|]*\|)? *(\w+)", picture)
        if len(nodes) > ROW_NODES and "subgraph" not in picture and "&" not in picture and len(ends) == len(set(ends)) and len(starts) == len(set(starts)) == len(nodes) - 1:
            found.append(f"{where}: {len(nodes)} nodes in one straight row: group them with subgraph")
    return found


def links(texts: dict) -> list:
    """A page that no other one links to is not found by its readers."""
    linked = {(DOCS / name).parent.joinpath(link).resolve() for name, text in texts.items()
              for link in re.findall(r"\]\(([^)#\s:]+\.md)", without_code(text)) if (DOCS / name).parent.joinpath(link).resolve() != (DOCS / name).resolve()}
    return [f"docs/{name}: no other page links to it" for name in texts if name != "index.md" and (DOCS / name).resolve() not in linked]


def problems() -> list:
    texts = pages()
    found = menu(texts) + links(texts)
    for name, text in texts.items():
        found += layout(name, text) + pictures(name, text)
    if "docs/SKILL.md" not in (ROOT / "AGENTS.md").read_text(encoding="utf-8"):
        found.append("AGENTS.md: it must name docs/SKILL.md, because agents only follow a skill that is named there")
    return found


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    errors = problems()
    print("\n".join(errors) or "The documents follow the rules of docs/SKILL.md.")
    sys.exit(bool(errors))
