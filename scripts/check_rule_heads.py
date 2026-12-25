#!/usr/bin/env python3
"""Check that every rule head is the one form the compiler reads.

The compiler's rule table (`rules_defined` / `rules_in_chapter` in
hgl-compiler's `crates/hgl_cli/tests/common/rules.rs`) parses Markdown and
rejects any strong span whose visible text starts with a rule-ID candidate,
including bold links (`**[LEX-8](x.md)**`) and bold code spans
(``**`LEX-7`**``). This script scans raw lines without a Markdown parser: it
catches those forms too so nothing that fails the compiler's reader slips past,
and is stricter on fences and inline code.

Four line-by-line checks on the raw text:

A. A strong delimiter (two or more of `*` or `_`, or `<b>`, `<strong>`),
   directly or through link (`[`) or code-span (`` ` ``) opening syntax, before
   a token shaped like a rule ID: the line must be exactly `- **ID.** text`
   from column 0, and that head must be the line's only such place.
B. A list item, at any indent and with any marker, whose first word is shaped
   like a rule ID: the line must be exactly that head form.
C. The ID must be one the compiler's rule_parts takes: a family of ASCII
   capitals, ASCII digits, and a number that fits u32.
D. No rule ID may have two heads across the files checked.

Markdown is not interpreted, so a malformed head inside a fence, a code span
or any other unusual construct is also reported. An example of a head writes
the placeholder `ID`, which is shaped like no rule ID.

Paths are Markdown files or directories searched recursively; with no path,
the repository's `spec` directory is checked. A nested repository (a directory
with `.git`) descends only into its `spec` subdirectory, if it has one. Normal
completion prints the number of files and rule heads checked. Exit 0 when every
head is the form and at least one Markdown file was read from every path, 1
when one is not or an ID has two heads, 2 when a path cannot be read, yields no
Markdown file, or contains an empty directory or uninitialized submodule.
"""

import re
import sys
from pathlib import Path

ID_SHAPE = r"[A-Z][A-Z0-9]*-\d+"
STRONG_BEFORE_ID = re.compile(
    rf"(?:[*_]{{2,}}(?:[\[`][*_\[`\s]*)?|<(?:b|strong)>[\s\[`*_]*){ID_SHAPE}"
)
ITEM_FIRST_WORD_ID = re.compile(
    rf"\s*(?:[-+*]|[0-9]+[.)])\s+[*_`]*{ID_SHAPE}(?![A-Za-z0-9-])"
)
HEAD = re.compile(r"- \*\*([A-Z]+)-([0-9]+)\.\*\* \S")
U32_MAX = "4294967295"
SPEC = Path(__file__).resolve().parent.parent / "spec"


def fits_u32(digits):
    """Whether an ASCII digit string parses as a u32, as rule_parts requires."""
    significant = digits.lstrip("0") or "0"
    return len(significant) < 10 or (
        len(significant) == 10 and significant <= U32_MAX
    )


def scan(text):
    """Return (bad line numbers, [(rule ID, line number), ...]) for one text."""
    bad = []
    heads = []
    for number, line in enumerate(text.split("\n"), 1):
        strong = STRONG_BEFORE_ID.findall(line)
        if not strong and not ITEM_FIRST_WORD_ID.match(line):
            continue
        head = HEAD.match(line)
        if head and len(strong) == 1 and fits_u32(head.group(2)):
            heads.append((f"{head.group(1)}-{head.group(2)}", number))
        else:
            bad.append(number)
    return bad, heads


def check_documents(documents):
    """Return (findings, duplicates, head_count) for `documents`."""
    findings = []
    heads = {}
    head_count = 0
    for name, text in documents:
        lines = text.split("\n")
        bad, ids = scan(text)
        for number in bad:
            findings.append((name, number, lines[number - 1]))
        for rule, number in ids:
            heads.setdefault(rule, []).append((name, number))
            head_count += 1
    duplicates = [
        (rule, places) for rule, places in heads.items() if len(places) > 1
    ]
    return findings, duplicates, head_count


def collect(documents):
    """Return ([(name, line, text)], [(rule ID, [(name, line), ...])])."""
    findings, duplicates, _ = check_documents(documents)
    return findings, duplicates


def _gitmodules_paths(repo_root):
    """Return resolved submodule paths declared in `repo_root/.gitmodules`."""
    gitmodules = repo_root / ".gitmodules"
    if not gitmodules.is_file():
        return []
    paths = []
    in_submodule = False
    for raw in gitmodules.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith(("#", ";")):
            continue
        if line.startswith("[") and line.endswith("]"):
            in_submodule = line[1:-1].strip().lower().startswith("submodule")
            continue
        if in_submodule:
            match = re.match(r"path\s*=\s*(.+)$", line, re.IGNORECASE)
            if match:
                sub_path = match.group(1).strip().strip('"')
                if sub_path:
                    paths.append((repo_root / sub_path).resolve())
    return paths


def _check_submodules(directory):
    """Reject uninitialized submodules declared under the checked tree."""
    effective = directory
    if (directory / ".git").exists():
        effective = directory / "spec"
        if not effective.is_dir():
            return
    resolved = effective.resolve()
    seen = set()
    for root in (directory.resolve(), resolved, resolved.parent):
        if root in seen:
            continue
        seen.add(root)
        for sub in _gitmodules_paths(root):
            if sub == resolved or resolved in sub.parents:
                if not (sub / ".git").exists():
                    raise OSError(
                        f"uninitialized submodule: {sub} "
                        "(run git submodule update --init)"
                    )


def _walk_markdown(directory):
    """Yield Markdown files in `directory`, restricting repositories to `spec/`."""
    if (directory / ".git").exists():
        directory = directory / "spec"
        if not directory.is_dir():
            return
    entries = sorted(directory.iterdir())
    if not entries:
        raise OSError(
            f"empty directory (uninitialized nested repository?): {directory}"
        )
    for entry in entries:
        if entry.is_dir() and not entry.is_symlink():
            yield from _walk_markdown(entry)
        elif entry.is_file() and entry.name.endswith(".md"):
            yield entry


def markdown_files(paths):
    """Yield the Markdown files named by files and directories in `paths`."""
    for path in paths:
        path = Path(path)
        if path.is_dir():
            _check_submodules(path)
            found = list(_walk_markdown(path))
            if not found:
                raise OSError(f"no Markdown files found in: {path}")
            yield from found
        elif path.is_file():
            yield path
        else:
            raise FileNotFoundError(f"no such file or directory: {path}")


def main(argv):
    paths = [Path(path) for path in argv] if argv else [SPEC]
    try:
        documents = [
            (file, file.read_text(encoding="utf-8"))
            for file in markdown_files(paths)
        ]
    except (OSError, UnicodeError) as error:
        print(f"check_rule_heads: {error}", file=sys.stderr)
        return 2
    if not documents:
        print("check_rule_heads: no Markdown files read", file=sys.stderr)
        return 2
    findings, duplicates, head_count = check_documents(documents)
    for name, number, line in findings:
        print(f"{name}:{number}: not the one rule-head form: {line.strip()[:120]}")
    for rule, places in duplicates:
        where = ", ".join(f"{name}:{number}" for name, number in places)
        print(f"rule ID {rule} has {len(places)} heads: {where}")
    file_word = "file" if len(documents) == 1 else "files"
    head_word = "head" if head_count == 1 else "heads"
    print(
        f"check_rule_heads: checked {len(documents)} {file_word}, "
        f"{head_count} rule {head_word}"
    )
    return 1 if findings or duplicates else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
