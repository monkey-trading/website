#!/usr/bin/env python3
"""This script checks the agent docs.

The check enforces two rules:

- Every relative Markdown link under agents/ and in the root *.md files must resolve to a file or
  directory in the repository.
- The root AGENTS.md and CLAUDE.md, when present, must be symlinks to agents/AGENTS.md.

A path is in the repository when git tracks it, or when git would add it because it is untracked
and not ignored. An ignored local file therefore never counts, because CI's checkout lacks it.

A symlink counts only when the path it leads to exists and is also in the repository. A symlinked
page is read at the path it leads to. A link through a symlinked directory fails, because git
lists the symlink and not the files it leads to.

A link that starts with `/` resolves from the repository root, which matches how GitHub renders
it. Anchors are not checked.

Only fenced code blocks are skipped. The check finds them by Markdown's own rules, including
inside block quotes and list items. Everything else reads as prose, including inline code and
indented code, so an example link belongs in a fenced block. HTML links are not checked.

Markdown that the check cannot read fails the check rather than being skipped. That Markdown is
any of these:

- a `](` outside every link that the check recognizes
- a link with a scheme other than http, https or mailto
- a code fence that never closes

Run the check from anywhere in the repository. The check prints a summary and exits 0, or it lists
every failure on stderr and exits 1.
"""

import os
import re
import string
import subprocess
import sys
from urllib.parse import unquote, urlsplit

INDEX = "agents/AGENTS.md"
INDEX_LINKS = ("AGENTS.md", "CLAUDE.md")
TARGET = "file or directory in the repository"
# The schemes of links that leave the repository. A link with any other scheme fails the check.
SCHEMES = ("http", "https", "mailto")

# These patterns match Markdown's block structure on a line, once the line's tabs are expanded.
# Each block opens with at most three spaces of indentation. A backtick fence's info string holds
# no backtick.
QUOTE_MARKER = re.compile(r" {0,3}>[ \t]?")
LIST_ITEM = re.compile(r" {0,3}(?:[-+*]|\d{1,9}[.)])(?:[ \t]+|$)")
BREAK = re.compile(r" {0,3}(?:(?:-[ \t]*){3,}|(?:\*[ \t]*){3,}|(?:_[ \t]*){3,})$")
FENCE = re.compile(r" {0,3}(`{3,}(?!.*`)|~{3,})")
# Markdown lets a backslash escape any ASCII punctuation.
PUNCTUATION = frozenset(string.punctuation)
ESCAPE = re.compile(rf"\\([{re.escape(string.punctuation)}])")
# These patterns match Markdown's link syntax, with backslash escapes and one level of nested
# brackets or parentheses.
TEXT = r"\[(?:[^\[\]\\]|\\.|\[(?:[^\[\]\\]|\\.)*\])*\]"
DEST = r"<(?:[^<>\n\\]|\\.)*>|(?:[^\s()\\]|\\.|\((?:[^\s()\\]|\\.)*\))+"
TITLE = r"\"(?:[^\"\\]|\\.)*\"|'(?:[^'\\]|\\.)*'|\((?:[^()\\]|\\.)*\)"
# This pattern matches `[text](dest "title")`, including inside `![alt](dest)`.
INLINE_LINK = re.compile(rf"{TEXT}\(\s*({DEST})(?:\s+(?:{TITLE}))?\s*\)", re.DOTALL)
# This pattern matches `[label]: dest`, with the destination on the same line or the next. It does
# not match a `[^note]:` footnote.
REFERENCE = re.compile(
    r"^[ \t]*\[(?!\^)(?:[^\[\]\\]|\\.)+\]:[ \t]*\n?[ \t]*(<(?:[^<>\n\\]|\\.)*>|\S+)", re.MULTILINE
)


def git(*args):
    return subprocess.check_output(["git", *args], text=True)


def real(path):
    """Return the repository-relative path that the symlinks in `path` lead to."""
    return os.path.relpath(os.path.realpath(path))


def repo_paths():
    """Return the repository's files, and a second set of those files with every directory that
    holds one.
    """
    listed = git("ls-files", "-z", "--cached", "--others", "--exclude-standard").split("\0")
    files = {path for path in listed if path and os.path.lexists(path)}
    paths = files | {"."}
    for path in files:
        parent = os.path.dirname(path)
        while parent and parent not in paths:
            paths.add(parent)
            parent = os.path.dirname(parent)
    return files, paths


def index_link_errors(files, paths):
    """Return an error for each root index name that is present but not a symlink to the file that
    `INDEX` identifies."""
    index_exists = INDEX in files and os.path.isfile(INDEX)
    return [
        f"{name}: must be a symlink to {INDEX}"
        for name in INDEX_LINKS
        if name in paths
        and not (index_exists and os.path.islink(name) and real(name) == real(INDEX))
    ]


def indent(text):
    return len(text) - len(text.lstrip(" "))


def enter(containers, line):
    """Match a line against the open containers, outermost first.

    A block quote continues on a line that carries its marker. A list item continues on a blank
    line, or on a line indented to the item's content column. Returns how many containers matched
    and the rest of the line.
    """
    for count, container in enumerate(containers):
        if container == ">":
            if not (marker := QUOTE_MARKER.match(line)):
                return count, line
            line = line[marker.end() :]
        elif line.strip() and indent(line) < container:
            return count, line
        else:
            line = line[min(container, indent(line)) :]
    return len(containers), line


def prose(text):
    """Return the page with fenced code blanked and container markers removed, line for line.

    Also return the line of a fence that never closes, or None. A fence closes on a closing fence
    inside its containers, or where one of those containers ends.
    """
    kept, containers, fence, paragraph = [], [], None, False
    for number, line in enumerate(text.expandtabs(4).split("\n"), 1):
        matched, rest = enter(containers, line)
        if fence:
            marker, depth, _ = fence
            if matched >= depth:
                closing = rest.strip()
                if indent(rest) <= 3 and len(closing) >= len(marker):
                    if closing == marker[0] * len(closing):
                        fence = None
                kept.append("")
                continue
            fence = None  # One of the fence's containers ended.
        blocks = (QUOTE_MARKER, LIST_ITEM, FENCE, BREAK)
        starts = any(block.match(rest) for block in blocks)
        if paragraph and matched < len(containers) and rest.strip() and not starts:
            kept.append(rest)  # A lazy line continues the open paragraph and its containers.
            continue
        del containers[matched:]
        while True:
            if marker := QUOTE_MARKER.match(rest):
                containers.append(">")
            elif not BREAK.match(rest) and (marker := LIST_ITEM.match(rest)):
                containers.append(marker.end())
            else:
                break
            rest = rest[marker.end() :]
        if match := FENCE.match(rest):
            fence = (match.group(1), len(containers), number)
            rest = ""
        paragraph = bool(rest.strip()) and not BREAK.match(rest)
        kept.append(rest)
    return "\n".join(kept), fence[2] if fence else None


def brackets(text):
    """Return the offsets of each unescaped `[` and each unescaped `](`."""
    opens, closes, i = [], [], 0
    while i < len(text):
        char = text[i]
        if char == "\\" and text[i + 1 : i + 2] in PUNCTUATION:
            i += 1
        elif char == "[":
            opens.append(i)
        elif char == "]" and text[i + 1 : i + 2] == "(":
            closes.append(i)
        i += 1
    return opens, closes


def parse(text):
    """Return a page's links and problems in file order.

    Each is a tuple of (line, destination, problem).
    """
    page, unclosed = prose(text)
    opens, closes = brackets(page)
    inline = [match for match in (INLINE_LINK.match(page, start) for start in opens) if match]

    def line(offset):
        return page.count("\n", 0, offset) + 1

    found = []
    for match in [*inline, *REFERENCE.finditer(page)]:
        dest = match.group(1)
        if url(dest).scheme in ("", *SCHEMES):
            found.append((line(match.start(1)), dest, None))
        else:
            problem = f"{dest} is not a web, mail, or relative link"
            found.append((line(match.start(1)), None, problem))
    found += [
        (line(close), None, "a link the check cannot read")
        for close in closes
        if not any(match.start() <= close < match.end() for match in inline)
    ]
    if unclosed:
        found.append((unclosed, None, "a code fence that never closes"))
    return sorted(found, key=lambda item: item[0])


def url(dest):
    """Split a link destination into a URL.

    The destination's angle brackets and backslash escapes are removed first.
    """
    return urlsplit(ESCAPE.sub(r"\1", dest[1:-1] if dest.startswith("<") else dest))


def resolve(source, dest):
    """Return the repository path that a relative link points to.

    Return None for a web or mail link.
    """
    parts = url(dest)
    if parts.scheme or parts.netloc or not parts.path:
        return None
    path = unquote(parts.path)
    base = "" if path.startswith("/") else os.path.dirname(source)
    return os.path.normpath(os.path.join(base, path.lstrip("/")))


def main():
    os.chdir(git("rev-parse", "--show-toplevel").strip())
    files, paths = repo_paths()
    errors = index_link_errors(files, paths)
    pages = set()
    for path in sorted(files):
        if path.endswith(".md") and (path.startswith("agents/") or "/" not in path):
            if real(path) in files and os.path.isfile(path):
                pages.add(real(path))
            else:
                errors.append(f"{path}: does not resolve to a file in the repository")
    checked = 0
    for page in sorted(pages):
        with open(page, encoding="utf-8") as markdown:
            text = markdown.read()
        for line, dest, problem in parse(text):
            if problem:
                errors.append(f"{page}:{line}: {problem}")
                continue
            target = resolve(page, dest)
            if target is None:
                continue
            checked += 1
            if not (target in paths and real(target) in paths and os.path.exists(target)):
                errors.append(f"{page}:{line}: {dest} does not resolve to a {TARGET}")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Checked {checked} relative links in {len(pages)} Markdown files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
