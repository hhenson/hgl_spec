#!/usr/bin/env python3
"""Check that the diagnostic catalog is an index of the rules.

The catalog is the section "Diagnostic catalog" of
`spec/language/errors-and-diagnostics.md`. Its two tables are

    | Code | Category | Rule | Status |      source rejections
    | Execution code | Rule | Status |       execution failures

A. Each row has its table's columns: one code, a known category, at least one
   rule, and a status. No other table stands in the section, so no row states
   a condition. A line of a table is a row with or without its outer pipes.
B. Each rule that a row cites has a head under the directory checked, and the
   rule's own text names the code. A fenced example does not name it.
C. A status is `agreed`, `proposed`, or `agreed; ID proposed`, which may
   have several IDs. Each is cited in the row, and its rule begins
   "Proposed:".
D. A code has one row in a table.
E. A list item in a rule that begins with a code states that code's condition
   or location: a row for the code cites the rule.

A rule of hgl_core stands in a row after `core`, each a link into that
repository. The form of the link is always checked. With `--core DIR`, the
`spec` directory of a checkout of hgl_core, B holds of these rules too: the
chapter linked has the rule's head, and the rule names the code, or a table
row of that chapter names both the rule and the code.

The one other argument is the `spec` directory, by default this repository's.
Exit 0 when the catalog is an index, 1 when it is not, 2 when it cannot be
read.
"""

import argparse
import re
import sys
from pathlib import Path

SPEC = Path(__file__).resolve().parent.parent / "spec"
CHAPTER = Path("language") / "errors-and-diagnostics.md"
SECTION = "## Diagnostic catalog"
HEADERS = {
    ("Code", "Category", "Rule", "Status"): "source",
    ("Execution code", "Rule", "Status"): "execution",
}
CATEGORIES = {
    "parse", "name", "type", "shape", "constraint", "function-kind", "phase",
    "injectable", "operator", "module", "build",
}
ID = r"[A-Z]+-\d+"
CODE = r"[a-z][a-z0-9_]*\.[a-z][a-z0-9_]*"
HEAD = re.compile(rf"- \*\*({ID})\.\*\* ?(.*)")
ITEM = re.compile(rf"\s+[-*] `({CODE})`:")
FENCE = re.compile(r"(\s*)(`{3,}(?=[^`]*$)|~{3,})(.*)")
STATUS = re.compile(rf"agreed|proposed|agreed; ({ID}(?:, {ID})*) proposed")
CORE_LINK = re.compile(
    rf"\[({ID})\]\(https://github\.com/hhenson/hgl_core/blob/main/spec/([a-z-]+\.md)\)"
)
BLOCK = re.compile(r" {0,3}(#{1,6} |>|[-*+] |\d+[.)] )")
PIPE = re.compile(r"(?<!\\)\|")


def read_unfenced(text):
    """Return (number, line) for each line outside a fence, fences left out.

    A fence ends at a marker of its own character, at least as long as the one
    that opened it, with nothing behind it and not indented as code is.
    """
    lines, opened = [], None
    for number, line in enumerate(text.splitlines(), 1):
        fence = FENCE.match(line)
        if opened:
            if (fence and fence[2].startswith(opened[2]) and not fence[3].strip()
                    and len(fence[1]) < len(opened[1]) + 4):
                opened = None
        elif fence:
            opened = fence
        else:
            lines.append((number, line))
    return lines


def read_rules(documents):
    """Return {ID: text} and [(name, line number, ID, code)] for code items.

    A rule is a list item: it ends at the first line outside a fence that is
    neither blank nor indented.
    """
    rules, items = {}, []
    for name, text in documents:
        current = None
        for number, line in read_unfenced(text):
            head = HEAD.match(line)
            if head:
                current = head[1]
                rules[current] = head[2] + "\n"
            elif line.strip() and not line[0].isspace():
                current = None
            elif current:
                rules[current] += line + "\n"
                item = ITEM.match(line)
                if item:
                    items.append((name, number, current, item[1]))
    return rules, items


def read_cells(line):
    """Return the cells of a table's line, whose outer pipes are optional."""
    parts = [part.strip() for part in PIPE.split(line.strip())]
    if len(parts) > 1 and not parts[0]:
        parts = parts[1:]
    if len(parts) > 1 and not parts[-1]:
        parts = parts[:-1]
    return tuple(parts)


def is_table(header, delimiter):
    """Whether two lines begin a table: as many cells in each, dashes below."""
    cells = read_cells(delimiter)
    return ("|" in header and "|" in delimiter
            and all(re.fullmatch(r":?-+:?", cell) for cell in cells)
            and len(cells) == len(read_cells(header)))


def read_lines(text):
    """Yield (number, kind, line) for each unfenced line of `text`.

    As in GitHub's Markdown, a table is a "header", the one delimiter under it,
    which is not yielded, and as a "row" each line after them up to a blank
    one or the start of another block. Any other line is "text".
    """
    lines = read_unfenced(text)
    in_table, last, delimiter = False, 0, None
    for index, (number, line) in enumerate(lines):
        if number != last + 1:
            in_table = False
        last = number
        below = lines[index + 1] if index + 1 < len(lines) else (0, "")
        if number == delimiter:
            continue
        if in_table and line.strip() and not BLOCK.match(line):
            yield number, "row", line
        elif below[0] == number + 1 and is_table(line, below[1]):
            in_table, delimiter = True, below[0]
            yield number, "header", line
        else:
            in_table = False
            yield number, "text", line


def read_rows(text):
    """Return the section's rows as (number, table, cells), and its problems."""
    rows, problems = [], []
    inside, table = False, None
    for number, kind, line in read_lines(text):
        if line.startswith("## "):
            inside = line.strip() == SECTION
        elif not inside:
            continue
        elif kind == "header":
            table = HEADERS.get(read_cells(line))
            if table is None:
                problems.append((number, f"no table of the catalog: {line[:80]}"))
        elif kind == "row" and table:
            rows.append((number, table, read_cells(line)))
        elif kind == "text" and line.lstrip().startswith("|"):
            problems.append((number, f"a row outside a table: {line[:80]}"))
    return rows, problems


def split_rules(cell):
    """Return the rules `cell` cites here and, as (ID, file), core's, or None."""
    local, core = cell, ""
    if cell.startswith("core "):
        local, core = "", cell.removeprefix("core ")
    elif "; core " in cell:
        local, core = cell.split("; core ", 1)
        if not local:
            return None
    ids = local.split(", ") if local else []
    links = [CORE_LINK.fullmatch(part) for part in core.split(", ")] if core else []
    if not ids and not links or not all(links):
        return None
    if not all(re.fullmatch(ID, part) for part in ids):
        return None
    return ids, [(link[1], link[2]) for link in links]


def check_core(code, rule, name, core):
    """Return what is wrong with a citation of core's `rule`, or None."""
    if name not in core:
        return f"core has no chapter {name}"
    text = core[name]
    rules, _ = read_rules([(name, text)])
    if rule not in rules:
        return f"{rule} has no head in core's {name}"
    if f"`{code}`" in rules[rule]:
        return None
    for _, kind, line in read_lines(text):
        if kind == "row" and f"`{code}`" in line and re.search(rf"\b{rule}\b", line):
            return None
    return f"core's {rule} does not name the code"


def check(chapter, documents, core=None):
    """Return the number of rows read and the problems as (name, line, text).

    `core` is {file name: text} of hgl_core's chapters, or None to check only
    the form of its links.
    """
    chapter_name, chapter_text = chapter
    rules, items = read_rules(documents)
    rows, found = read_rows(chapter_text)
    problems = [(chapter_name, number, text) for number, text in found]
    seen, cited = {}, {}

    for number, table, cells in rows:
        def problem(text):
            problems.append((chapter_name, number, text))

        if len(cells) != (4 if table == "source" else 3):
            problem("a row has another number of columns than its table")
            continue
        code = re.fullmatch(rf"`({CODE})`", cells[0])
        if not code:
            problem(f"no code: {cells[0]}")
            continue
        code = code[1]
        if (table, code) in seen:
            problem(f"{code} has a row already, at line {seen[table, code]}")
        seen.setdefault((table, code), number)
        if table == "source" and cells[1] not in CATEGORIES:
            problem(f"{code}: no source category: {cells[1]}")
        cites = split_rules(cells[-2])
        if cites is None:
            problem(f"{code}: no list of rules: {cells[-2]}")
            continue
        ids, links = cites
        for rule, name in links if core is not None else ():
            wrong = check_core(code, rule, name, core)
            if wrong:
                problem(f"{code}: {wrong}")
        cited.setdefault(code, set()).update(ids)
        for rule in ids:
            if rule not in rules:
                problem(f"{code}: {rule} has no head")
            elif f"`{code}`" not in rules[rule]:
                problem(f"{code}: {rule} does not name the code")
        status = STATUS.fullmatch(cells[-1])
        if not status:
            problem(f"{code}: no status: {cells[-1]}")
        for rule in status[1].split(", ") if status and status[1] else ():
            if rule not in ids:
                problem(f"{code}: {rule} is proposed and not cited")
            elif not rules.get(rule, "").startswith("Proposed:"):
                problem(f"{code}: {rule} is no proposal")

    for name, number, rule, code in items:
        if rule not in cited.get(code, ()):
            problems.append((name, number, f"{code}: no row cites {rule} for it"))
    for table in HEADERS.values():
        if not any(row[1] == table for row in rows):
            problems.append((chapter_name, 0, f"no rows of the {table} table"))
    return len(rows), problems


def main(argv):
    parser = argparse.ArgumentParser(description="Check the diagnostic catalog.")
    parser.add_argument("spec", nargs="?", type=Path, default=SPEC)
    parser.add_argument("--core", type=Path, metavar="DIR",
                        help="the spec directory of a checkout of hgl_core")
    options = parser.parse_args(argv)
    spec, core = options.spec, None
    try:
        documents = [
            (file, file.read_text(encoding="utf-8"))
            for file in sorted(spec.rglob("*.md"))
        ]
        chapter = (spec / CHAPTER, (spec / CHAPTER).read_text(encoding="utf-8"))
        if options.core:
            core = {
                file.name: file.read_text(encoding="utf-8")
                for file in sorted(options.core.glob("*.md"))
            }
            if not core:
                raise OSError(f"{options.core}: no chapters of hgl_core")
    except (OSError, UnicodeError) as error:
        print(f"check_catalog: {error}", file=sys.stderr)
        return 2
    count, problems = check(chapter, documents, core)
    for name, number, text in problems:
        print(f"{name}:{number}: {text}")
    print(f"check_catalog: checked {count} rows")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
