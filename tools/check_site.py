"""Check the built book for defects that Quarto renders without a warning.

Usage: python tools/check_site.py [site folder, default _book]

Lists every figure with no image, image with no alt text, link with no text,
internal link that leads nowhere, unresolved cross-reference or citation, stray
markup, and local file path in a page, and exits 1 if there are any.
"""

import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse

SITE = Path(sys.argv[1] if len(sys.argv) > 1 else "_book")
VOID = {
    "area",
    "base",
    "br",
    "col",
    "embed",
    "hr",
    "img",
    "input",
    "link",
    "meta",
    "source",
    "wbr",
}


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids, self.hrefs, self.problems = set(), [], []
        self.open = []  # (tag, element id or href, whether anything visible was inside)
        self.in_main = False
        self.feed(path.read_text())

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        self.in_main = self.in_main or tag == "main"
        if tag == "a" and attrs.get("aria-hidden") == "true":
            attrs = {}  # Quarto's line anchors in code
        if tag == "a" and attrs.get("href"):
            self.hrefs.append(attrs["href"])
        if tag in {"img", "svg", "table"} or "aria-label" in attrs:
            self.mark()
        if tag == "img" and self.in_main and not attrs.get("alt"):
            self.problems.append(
                f"image with no alt text: {attrs.get('src', '')[:80]}"
            )
        if tag not in VOID:
            self.open.append([tag, attrs, False])

    def handle_endtag(self, tag):
        while self.open:
            name, attrs, filled = self.open.pop()
            if (
                filled
                and self.open
                and name
                not in {"figcaption", "pre", "details", "script", "style"}
            ):
                self.open[-1][2] = True
            if (
                name == "a"
                and self.in_main
                and attrs.get("href")
                and not filled
            ):
                self.problems.append(f"link with no text: {attrs['href']}")
            if name == "figure" and not filled:
                self.problems.append("figure with no image or table")
            if name == tag:
                break
        if tag == "main":
            self.in_main = False

    def handle_data(self, data):
        if self.in_main and not any(
            tag in {"pre", "code", "script", "style"} for tag, *_ in self.open
        ):
            for leak in re.findall(
                r"\?@?(?:fig|tbl|sec|eq)-[\w-]+|:{3,}.{0,30}|\{#\S+", data
            ):
                self.problems.append(
                    f"unresolved reference or stray markup: {leak}"
                )
        inside_link = any(tag == "a" for tag, *_ in self.open)
        if data.strip() and inside_link:
            self.mark()

    def mark(self):
        if self.open:
            self.open[-1][2] = True


pages = {path.name: Page(path) for path in sorted(SITE.glob("*.html"))}
if not pages:
    sys.exit(f"no pages in {SITE}/")

failures = 0
for name, page in pages.items():
    for href in page.hrefs:
        url = urlparse(href)
        if url.scheme or url.netloc:
            continue
        target = Path(unquote(url.path) or name).as_posix()
        target = "index.html" if target == "." else target
        if target in pages:
            if url.fragment and unquote(url.fragment) not in pages[target].ids:
                page.problems.append(f"link to a missing section: {href}")
        elif not (SITE / target).exists():
            page.problems.append(f"link to a missing file: {href}")
    for key in re.findall(
        r'data-cites="([^"]+)"[^>]*>\(?<strong>', (SITE / name).read_text()
    ):
        page.problems.append(f"citation with no entry: {key}")
    for path in set(
        re.findall(
            r"/(?:Users|home)/\w+/[\w./-]*(?:site-packages|lspbe)",
            (SITE / name).read_text(),
        )
    ):
        page.problems.append(f"local path in the page: {path}")
    for problem in page.problems:
        print(f"{name}: {problem}")
    failures += len(page.problems)

print(f"{len(pages)} pages, {failures} problems")
sys.exit(failures > 0)
