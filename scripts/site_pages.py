"""Hook of MkDocs: pages without empty space, IDs in one line, and old addresses that still work.

A page has the name of its title, so a new title gives a new address. At the old one, a small page leads to the new one: links from a
blog, an issue, or a bookmark still work.
"""

import posixpath
import re
from pathlib import Path

# Only these lines differ between the repositories.
PAGES = {  # old name, and new name, below docs/ and without its ending, such as "guide/old-name": "guide/new-name"
}


def page(target: str) -> str:
    """Return the page for an old address. It keeps the part after #, which only the browser knows."""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="robots" content="noindex">
<title>This page has moved</title>
<script>location.replace("{target}" + location.hash);</script>
</head>
<body>This page has moved to <a href="{target}">{target}</a>.</body>
</html>
"""


def on_page_content(html, **_):
    """Remove the empty lines that <br/> makes above and below a heading, and keep an ID such as CT-UART-001 in one line: less scrolling."""
    html = re.sub(r"(</h[1-6]>)(?:\s*<p><br\s*/?></p>)+", r"\1", html)
    html = re.sub(r"(?:<p><br\s*/?></p>\s*)+(?=<h[1-6])", "", html)
    return re.sub(r"<code>(?=[A-Z]{2,7}-[\w*-]{1,20}</code>)", '<code class="id">', html)


def on_post_build(config, **_):
    ending = "/index.html" if config["use_directory_urls"] else ".html"
    for old, new in PAGES.items():
        path = Path(config["site_dir"]) / (old + ending)
        if not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(page(posixpath.relpath(new + ending, posixpath.dirname(old + ending) or ".")), encoding="utf-8")
