#!/usr/bin/env python3
# check-one-function-per-file: allow-multiple (one standalone script, run by path)
"""Vendor the ai-config fragments that this site's chapters include.

The lab's machine-facing workflow rules live in Morrison-Lab/ai-config. This
site includes several of that repo's ``shared/workflow`` fragments as chapter
sections. They used to arrive through a git submodule; they are now vendored
copies under ``shared/workflow/`` so the site builds from a plain checkout
(see issue #81).

Run this script from the repository root to refresh the copies from ai-config's
``main`` branch::

    python3 scripts/vendor-ai-config-fragments.py

Name one or more fragments to refresh only those::

    python3 scripts/vendor-ai-config-fragments.py ardi.md claim-pr.md

The set of fragments is read from the ``{{< include >}}`` lines of every page
under ``chapters/``, so adding or dropping an include is the only edit needed.
A named fragment must be one that a page includes. Each copy gets a
provenance header naming the upstream path and commit, and three rewrites are
applied to its prose (never to code spans or fenced blocks):

- relative Markdown links become absolute GitHub URLs, because a link such as
  ``[ardi](ardi.md)`` or ``[CLAUDE.md](../../CLAUDE.md)`` only resolves inside
  the ai-config checkout;
- bare ``@mentions`` are backslash-escaped, because Pandoc would otherwise read
  ``@claude`` as a citation key and render it as ``claude?``;
- typographic punctuation is normalized to ASCII, because this repository's
  non-standard-character check scans ``.md`` files.
"""

from __future__ import annotations

import argparse
import json
import os
import posixpath
import re
import sys
import urllib.request
from collections.abc import Callable
from pathlib import Path

REPO = "Morrison-Lab/ai-config"
BRANCH = "main"
API_HOST = "api.github.com"
CHAPTERS = Path("chapters")
DEST = Path("shared/workflow")

# `{{< include ../shared/workflow/<name>.md >}}` in a chapter.
INCLUDE = re.compile(r"\{\{<\s*include\s+\.\./shared/workflow/([\w.-]+\.md)\s*>\}\}")
# A Markdown link target that is neither absolute, an anchor, nor a mailto,
# with an optional "title" after it.
RELATIVE_LINK = re.compile(r'\]\((?!https?://|#|mailto:)([^)\s]+)((?:\s+"[^"]*")?)\)')
# An inline code span: a backtick run closed by a run of the same length,
# possibly wrapping across lines, so a double-backtick span may contain a
# single backtick.
CODE_SPAN = re.compile(r"(`+)(?:(?!\1)[\s\S])*?\1")
# A bare @mention such as "@claude" in prose, which Pandoc reads as a citation
# (GitHub logins may start with a digit).
MENTION = re.compile(r"(?<![\w`\\])@(?=[A-Za-z0-9])")
# A fenced-block delimiter; four or more leading spaces make an indented block.
# A block closes only on a run of the same character at least as long as the
# run that opened it.
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
ASCII_PUNCTUATION = {
    "—": "---",
    "–": "--",
    "‘": "'",
    "’": "'",
    "“": '"',
    "”": '"',
    "…": "...",
}


def fetch(url: str) -> bytes:
    """Fetch a URL, sending GITHUB_TOKEN to the API only, to lift its anonymous rate limit.

    raw.githubusercontent.com serves these public files without a token, and
    answers 404 when it does not accept the token it is sent (issue #334).
    """
    request = urllib.request.Request(url)
    token = os.environ.get("GITHUB_TOKEN")
    if token and request.host == API_HOST:
        request.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(request, timeout=60) as response:
        return response.read()


def head_commit() -> str:
    api = f"https://{API_HOST}/repos/{REPO}/commits/{BRANCH}"
    return json.loads(fetch(api))["sha"]


def fragments() -> list[str]:
    """List the upstream paths of the fragments that any chapter includes."""
    names = {
        name
        for page in CHAPTERS.rglob("*.qmd")
        for name in INCLUDE.findall(page.read_text(encoding="utf-8"))
    }
    if not names:
        sys.exit(f"no shared/workflow includes found under {CHAPTERS}/")
    return [f"shared/workflow/{name}" for name in sorted(names)]


def select(included: list[str], names: list[str]) -> list[str]:
    """Narrow the included fragments to ``names``, or keep them all when it is empty."""
    wanted = {f"shared/workflow/{name}" for name in names}
    unknown = sorted(wanted.difference(included))
    if unknown:
        sys.exit(f"no page under {CHAPTERS}/ includes: {', '.join(unknown)}")
    return [path for path in included if not names or path in wanted]


def map_prose(text: str, transform: Callable[[str], str]) -> str:
    """Apply ``transform`` to prose only, leaving fenced blocks and code spans intact."""
    out: list[str] = []
    chunk: list[str] = []
    opener = ""

    def flush() -> None:
        joined = "\n".join(chunk)
        pieces: list[str] = []
        last = 0
        for span in CODE_SPAN.finditer(joined):
            pieces.append(transform(joined[last:span.start()]))
            pieces.append(span.group(0))
            last = span.end()
        pieces.append(transform(joined[last:]))
        out.append("".join(pieces))
        chunk.clear()

    for line in text.split("\n"):
        fence = FENCE.match(line)
        if opener:
            out.append(line)
            if fence and fence.group(1)[0] == opener[0] and len(fence.group(1)) >= len(opener):
                opener = ""
        elif fence:
            flush()
            out.append(line)
            opener = fence.group(1)
        else:
            chunk.append(line)
    flush()
    return "\n".join(out)


def absolutize(text: str, source_path: str, commit: str) -> str:
    """Rewrite relative links so they point at the upstream file on GitHub."""
    source_dir = posixpath.dirname(source_path)

    def replace(match: re.Match[str]) -> str:
        target, _, anchor = match.group(1).partition("#")
        if target.startswith("/"):
            resolved = posixpath.normpath(target.lstrip("/"))
        else:
            resolved = posixpath.normpath(posixpath.join(source_dir, target))
        url = f"https://github.com/{REPO}/blob/{commit}/{resolved}"
        if anchor:
            url += f"#{anchor}"
        return f"]({url}{match.group(2)})"

    return RELATIVE_LINK.sub(replace, text)


def escape_mentions(text: str) -> str:
    return MENTION.sub(r"\\@", text)


def asciify(text: str) -> str:
    for char, replacement in ASCII_PUNCTUATION.items():
        text = text.replace(char, replacement)
    return text


def header(source_path: str, commit: str) -> str:
    return (
        "<!--\n"
        f"Vendored from https://github.com/{REPO}/blob/{commit}/{source_path}\n"
        "Do not edit by hand; refresh with scripts/vendor-ai-config-fragments.py\n"
        "-->\n\n"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.partition("\n")[0])
    parser.add_argument("names", nargs="*", metavar="fragment.md", help="refresh only these")
    selected = select(fragments(), parser.parse_args().names)
    commit = head_commit()
    DEST.mkdir(parents=True, exist_ok=True)
    for source_path in selected:
        raw = f"https://raw.githubusercontent.com/{REPO}/{commit}/{source_path}"
        text = fetch(raw).decode("utf-8")
        text = map_prose(text, lambda prose: absolutize(prose, source_path, commit))
        text = map_prose(text, escape_mentions)
        text = map_prose(text, asciify)
        out = DEST / posixpath.basename(source_path)
        out.write_text(header(source_path, commit) + text, encoding="utf-8")
        print(f"wrote {out} from {source_path}@{commit[:7]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
