"""Put the whole site into one HTML file: menus, search, tabs, pictures, and the dark mode work in it, without a web server.

    python -m mkdocs build
    python scripts/make_html_site.py site site.html

It needs only Python, and the internet while it runs: it also puts Mermaid and the fonts into the file, so that the file needs no internet.
A small program in the file unpacks one page after another into a frame, as a web server would send it.
"""

import argparse
import base64
import gzip
import html
import json
import mimetypes
import posixpath
import re
import sys
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HOME = "https://site.invalid/"  # the address that the pages believe to have; it does not exist
MODULE = re.compile(r"""(\bfrom|\bimport|\bimport\()(\s*)(["'])((?:\.{1,2}/|https://)[^"']+)\3""")
FILE_TYPES = {".js": "text/javascript", ".mjs": "text/javascript", ".css": "text/css", ".json": "application/json", ".svg": "image/svg+xml", ".woff2": "font/woff2"}

SHELL = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>@TITLE@</title>
<style>html, body, iframe { margin: 0; width: 100%; height: 100%; border: 0; display: block; overflow: hidden; }</style>
</head>
<body>
<noscript>This file needs JavaScript.</noscript>
<script id="data" type="application/octet-stream">@DATA@</script>
<script>
const HOME = "@HOME@", addresses = {};
let site, frame, shown;

// The address of a file of the site in the memory of the browser
const file = (number) => addresses[number] ??= URL.createObjectURL(new Blob(
  [site.files[number].text ?? Uint8Array.from(atob(site.files[number].bytes), (letter) => letter.charCodeAt(0))], { type: site.files[number].type }));

function patch(BASE, INDEX) {  // runs in the frame before all other scripts: the search asks for its index here
  const open = XMLHttpRequest.prototype.open, load = window.fetch;
  const here = (address) => String(address).startsWith(BASE + "search/") ? INDEX : address;
  XMLHttpRequest.prototype.open = function (method, address, ...more) { return open.call(this, method, here(address), ...more); };
  window.fetch = (address, ...more) => load(typeof address === "string" || address instanceof URL ? here(address) : address, ...more);
}

function section(name) {
  const place = name && frame.contentDocument.getElementById(name);
  if (!place) return;
  for (let box = place.closest("details"); box; box = box.parentElement.closest("details")) box.open = true;
  place.scrollIntoView();
}

function show() {
  const [name, place] = decodeURIComponent(location.hash.slice(2)).split("#");
  const page = site.pages[name] ? name : site.home;
  if (page === shown) return section(place) ?? (place || frame.contentWindow.scrollTo(0, 0));
  shown = page;
  const modules = Object.fromEntries(Object.entries(site.modules).map(([address, number]) => [address, file(number)]));
  const first = `<script type="importmap">${JSON.stringify({ imports: modules })}<\\/script><script>(${patch})(${JSON.stringify(HOME)}, ${JSON.stringify(file(site.search))})<\\/script>`;
  const next = document.createElement("iframe");
  next.allow = "clipboard-write";
  next.srcdoc = site.pages[page].replace(/asset:(\\d+):/g, (_, number) => file(number)).replace("<head>", () => "<head>" + first);
  next.addEventListener("load", () => {
    document.title = next.contentDocument.title;
    next.contentDocument.addEventListener("click", (event) => {
      const link = event.target.closest?.("a[href]"), address = link?.getAttribute("href");
      if (!address || event.ctrlKey || event.metaKey) return;
      if (address.startsWith("#")) {
        event.preventDefault();
        location.hash = "/" + shown + address;
        section(decodeURIComponent(address.slice(1)));
      } else if (address.startsWith(HOME)) {
        event.preventDefault();
        const [target, part] = address.slice(HOME.length).split("#");
        location.hash = "/" + (target.split("?")[0] || site.home) + (part ? "#" + part : "");
      } else if (/^https?:/.test(address)) link.target = "_blank";
    }, true);
    section(place);
  });
  if (frame) frame.replaceWith(next); else document.body.append(next);
  frame = next;
}

(async () => {
  const packed = Uint8Array.from(atob(document.getElementById("data").textContent), (letter) => letter.charCodeAt(0));
  site = JSON.parse(await new Response(new Blob([packed]).stream().pipeThrough(new DecompressionStream("gzip"))).text());
  addEventListener("hashchange", show);
  show();
})();
</script>
</body>
</html>
"""


class Site:
    """The pages, and each file that they use once."""

    def __init__(self, folder: Path) -> None:
        self.folder = folder
        self.files: list[dict] = []
        self.numbers: dict[str, int] = {}
        self.modules: dict[str, int] = {}
        self.missing: set[str] = set()

    def download(self, address: str) -> bytes | None:
        """Return a file from the internet, or None if it is not there; the page then loads it itself."""
        try:
            request = urllib.request.Request(address, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/130.0 Safari/537.36"})
            with urllib.request.urlopen(request, timeout=30) as answer:
                return answer.read()
        except OSError as exc:
            if address not in self.missing:
                print(f"not in the file, because it cannot be loaded: {address}: {exc}", file=sys.stderr)
            self.missing.add(address)
            return None

    def add(self, name: str, content: bytes, kind: str) -> int:
        """Keep a file once, and return its number."""
        if name not in self.numbers:
            self.numbers[name] = len(self.files)
            is_text = kind.startswith("text/") or kind == "application/json"
            self.files.append({"type": kind} | ({"text": content.decode("utf-8")} if is_text else {"bytes": base64.b64encode(content).decode()}))
        return self.numbers[name]

    def script(self, text: str, address: str) -> str:
        """Return a script with complete addresses of its modules, and keep these modules and all that they load."""
        def complete(source: str, place: str) -> tuple[str, set[str]]:
            source = MODULE.sub(lambda match: f"{match[1]}{match[2]}{match[3]}{urllib.parse.urljoin(place, match[4])}{match[3]}", source)
            return source, set(re.findall(r"""["'](https://[^"'\s]+\.mjs)["']""", source))  # also an address in a constant

        text, wanted = complete(text, address)
        with ThreadPoolExecutor(8) as pool:
            while wanted := {name for name in wanted if name not in self.modules and name not in self.missing}:
                following = set()
                for name, content in zip(sorted(wanted), pool.map(self.download, sorted(wanted)), strict=True):
                    if content is not None:
                        source, more = complete(content.decode("utf-8"), name)
                        self.modules[name] = self.add(name, source.encode(), "text/javascript")
                        following |= more
                wanted = following
        return text

    def style(self, text: str, load) -> str:
        """Return a style sheet with its fonts and pictures inside, without the fonts for other alphabets: the browser has its own."""
        text = re.sub(r"/\* (?!latin)[\w\[\]-]+ \*/\s*@font-face \{[^}]*\}", "", text)
        names = {match.strip("\"'") for match in re.findall(r"url\(([^)]+)\)", text)} - {"#"}
        names = sorted(name for name in names if not name.startswith(("data:", "#")))
        with ThreadPoolExecutor(8) as pool:
            contents = dict(zip(names, pool.map(load, names), strict=True))

        def inside(match: re.Match) -> str:
            address = match[1].strip("\"'")
            if (content := contents.get(address)) is None:
                return match[0]
            kind = FILE_TYPES.get(posixpath.splitext(address.split("?")[0])[1], "application/octet-stream")
            return f'url("data:{kind};base64,{base64.b64encode(content).decode()}")'

        return re.sub(r"url\(([^)]+)\)", inside, text)

    def asset(self, address: str, page: str) -> str | None:
        """Return the mark of a file that a page uses, or None if the page loads it itself."""
        address = html.unescape(address)
        if address.startswith(("http://", "https://")):
            if "MathJax" in address:  # it loads many other files by itself
                return None
            if address in self.numbers:
                return f"asset:{self.numbers[address]}:"
            if (content := self.download(address)) is None:
                return None
            if "fonts.googleapis.com" in address or address.endswith(".css"):
                text = self.style(content.decode("utf-8"), lambda name: self.download(urllib.parse.urljoin(address, name)))
                return f"asset:{self.add(address, text.encode(), 'text/css')}:"
            return f"asset:{self.add(address, content, mimetypes.guess_type(address.split('?')[0])[0] or 'text/javascript')}:"
        name = posixpath.normpath(posixpath.join(posixpath.dirname(page), address.split("?")[0].split("#")[0]))
        path = self.folder / name
        if address.startswith(("data:", "#")) or not path.is_file():
            return None
        if name not in self.numbers:
            kind, content = FILE_TYPES.get(path.suffix) or mimetypes.guess_type(name)[0] or "application/octet-stream", path.read_bytes()
            if path.suffix == ".css":
                content = self.style(content.decode("utf-8"), lambda inner: file.read_bytes() if (file := path.parent / inner.split("?")[0].split("#")[0]).is_file() else None).encode()
            elif path.suffix in (".js", ".mjs") and "assets/javascripts" not in name:
                content = self.script(content.decode("utf-8"), HOME + name).encode()
            self.add(name, content, kind)
        return f"asset:{self.numbers[name]}:"

    def page(self, name: str, text: str) -> str:
        """Return a page whose files are marks, and whose links are complete."""
        def tag(match: re.Match) -> str:
            def attribute(entry: re.Match) -> str:
                before, address, quote = entry[1], entry[3] if entry[3] is not None else entry[4], '"'
                if entry[1].strip().startswith("href") and match[1] == "a":
                    plain = html.unescape(address)
                    if re.match(r"[a-z]+:|//|#", plain):
                        return entry[0]
                    if (path := self.folder / posixpath.normpath(posixpath.join(posixpath.dirname(name), plain.split("#")[0].split("?")[0]))).is_file() and path.suffix != ".html":
                        return f'{before}{quote}{self.asset(address, name)}{quote} download="{path.name}"'
                    target = urllib.parse.urljoin(HOME + name, plain)
                    return f"{before}{quote}{html.escape(target)}{quote}"
                mark = self.asset(address, name)
                return f"{before}{quote}{mark}{quote}" if mark else entry[0]

            return re.sub(r"""(\s(?:href|src)=)("([^"]*)"|([^\s"'>]+))""", attribute, match[0])

        text = re.sub(r'<link[^>]*rel="?(?:canonical|preconnect|prev|next|alternate)\b[^>]*>', "", text)
        text = re.sub(r"<(a|link|script|img|source|video)\b[^>]*>", tag, text)
        text = re.sub(r"__md_scope=new URL\([^)]*\)", f'__md_scope=new URL("{HOME}")', text)

        def settings(match: re.Match) -> str:
            values = json.loads(match[2])
            values["base"] = HOME.rstrip("/")
            values["features"] = [entry for entry in values["features"] if not entry.startswith("navigation.instant")]
            values["search"] = self.asset(values["search"], name)
            return match[1] + json.dumps(values).replace("</", "<\\/") + match[3]

        return re.sub(r"""(<script id="?__config"?[^>]*>)(.*?)(</script>)""", settings, text, flags=re.DOTALL)


def one_file(folder: Path) -> str:
    """Return the HTML file with all pages of a built site."""
    site, pages = Site(folder), {}
    for path in sorted(folder.rglob("*.html")):
        text = path.read_text(encoding="utf-8")
        if path.name != "404.html" and "__config" in text:  # not the small page that an old address has
            name = path.relative_to(folder).as_posix()
            pages[name] = site.page(name, text)
    if "index.html" not in pages:
        sys.exit(f"{folder} has no index.html made by MkDocs with Material: run mkdocs build first")
    index = folder / "search" / "search_index.json"
    number = site.add("search", index.read_bytes() if index.is_file() else b'{"config":{},"docs":[]}', "application/json")
    title = re.search(r"<title>(.*?)</title>", pages["index.html"], re.DOTALL)
    data = json.dumps({"home": "index.html", "pages": pages, "files": site.files, "modules": site.modules, "search": number}, ensure_ascii=False)
    print(f"{len(pages)} pages, {len(site.files)} files, {len(site.modules)} modules of JavaScript", file=sys.stderr)
    packed = base64.b64encode(gzip.compress(data.encode("utf-8"), mtime=0)).decode()
    return SHELL.replace("@TITLE@", title[1] if title else "").replace("@HOME@", HOME).replace("@DATA@", packed)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Put the whole site into one HTML file")
    parser.add_argument("site", type=Path, help="the folder that mkdocs build has written")
    parser.add_argument("output", type=Path, help="the HTML file")
    args = parser.parse_args()
    args.output.write_text(one_file(args.site), encoding="utf-8", newline="\n")
    print(f"{args.output}: {args.output.stat().st_size / 1e6:.1f} MB", file=sys.stderr)
