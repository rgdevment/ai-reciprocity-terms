"""Checks the format of every annex, and that the terms of a published one never change."""

import re
import subprocess
import sys
from pathlib import Path

NAME = re.compile(r"ART-(\d+\.\d+)-[A-Z]+(?:-\d\.\d)?\.md")
COPYRIGHT = re.compile(r"Copyright \(C\) \d{4} The AI Reciprocity Terms Authors ")
ADDRESS = re.compile(rb"^Original text: https://\S+$", re.MULTILINE)
WIDTH = 72


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, check=True).stdout


def format_problems(path):
    name = NAME.fullmatch(path.name)
    if not name:
        return ["the name is not ART-<version>-<license>.md"], None
    version = name[1]
    text = path.read_text(encoding="utf-8")
    title, *lines = text.splitlines()
    _, _, footer = text.partition("\n---\n")
    flat = " ".join(footer.split())
    problems = []
    if not title.startswith(f"# AI Reciprocity Terms {version} for "):
        problems.append(f"the title does not name version {version}")
    if any(named != version for named in re.findall(r"LicenseRef-ART-(\d+\.\d+)", text)):
        problems.append(f"the identifier does not name version {version}")
    if not COPYRIGHT.match(flat):
        problems.append("the footer does not start with the copyright line")
    if f"based on AI Reciprocity Terms {version}. " not in flat:
        problems.append(f"the footer does not name version {version}")
    if not flat.endswith("This document is not legal advice."):
        problems.append("the footer does not end with the legal advice notice")
    problems += [f"line {n} is wider than {WIDTH}" for n, line in enumerate(lines, 2) if len(line) > WIDTH]
    return problems, (version, re.sub(r"not the (Work|Program) that", "not the X that", flat))


def terms(text):
    """Where the original is kept is an address, not a term, so it is the one line that may move."""
    return ADDRESS.sub(b"Original text:", text)


def published_changes():
    for tag in git("tag", "--list", "v*").decode().split():
        for file in git("ls-tree", "-r", "--name-only", tag, "--", "annexes").decode().splitlines():
            now = Path(file)
            if not now.is_file() or terms(now.read_bytes()) != terms(git("show", f"{tag}:{file}")):
                yield file, f"its terms were published in {tag}, so they cannot change: ship the fix as a new version"


def main():
    found, footers = [], {}
    for file in git("ls-files", "annexes").decode().splitlines():
        problems, footer = format_problems(Path(file))
        found += [(file, problem) for problem in problems]
        if footer and footers.setdefault(footer[0], footer[1]) != footer[1]:
            found.append((file, "the footer differs from the other annexes of its version"))
    found += published_changes()
    for file, problem in found:
        print(f"::error file={file}::{file}: {problem}")
    return bool(found)


if __name__ == "__main__":
    sys.exit(main())
