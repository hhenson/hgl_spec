#!/usr/bin/env python3
"""Check that the diagnostic catalog is an index of the rules.

The catalog is the section "Diagnostic catalog" of
`spec/language/errors-and-diagnostics.md`. Its two tables are

    | Code | Category | Rule | Status |      source rejections
    | Execution code | Rule | Status |       execution failures

A. Each row has its table's columns: one code, a known category, at least one
   rule, and a status. No other table stands in the section, so no row states
   a condition.
B. Each rule that a row cites has a head under the directory checked, and the
   rule's text names the code.
C. A status is `agreed`, `proposed`, or `agreed; ID proposed`. The ID is cited
   in the row, and its rule begins "Proposed:".
D. A code has one row in a table.
E. A list item in a rule that begins with a code states that code's condition
   or location: a row for the code cites the rule.

A rule of hgl_core stands in a row after `core`, each a link into that
repository. The form of the link is checked. Whether the rule names the code
is not, since hgl_core is not read here.

The one argument is the `spec` directory, by default this repository's. Exit 0
when the catalog is an index, 1 when it is not, 2 when it cannot be read.
"""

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
    "injectable", "operator", "module",
}
ID = r"[A-Z]+-\d+"
CODE = r"[a-z][a-z0-9_]*\.[a-z][a-z0-9_]*"
HEAD = re.compile(rf"- \*\*({ID})\.\*\* ?(.*)")
ITEM = re.compile(rf"\s+[-*] `({CODE})`:")
FENCE = re.compile(r"\s*(```|~~~)")
STATUS = re.compile(rf"agreed|proposed|agreed; ({ID}) proposed")
CORE_LINK = re.compile(
    rf"\[{ID}\]\(https://github\.com/hhenson/hgl_core/blob/main/spec/[a-z-]+\.md\)"
)


def read_rules(documents):
    """Return {ID: text} and [(name, line number, ID, code)] for code items."""
    rules, items = {}, []
    for name, text in documents:
        current, fenced = None, False
        for number, line in enumerate(text.splitlines(), 1):
            head = None if fenced else HEAD.match(line)
            if head:
                current = head[1]
                rules[current] = head[2] + "\n"
            elif not fenced and line.startswith("#"):
                current = None
            elif current:
                rules[current] += line + "\n"
                item = None if fenced else ITEM.match(line)
                if item:
                    items.append((name, number, current, item[1]))
            if FENCE.match(line):
                fenced = not fenced
    return rules, items


def read_rows(text):
    """Return the section's rows as (number, table, cells), and its problems."""
    rows, problems = [], []
    inside, table, previous = False, None, ""
    for number, line in enumerate(text.splitlines(), 1):
        if line.startswith("## "):
            inside = line.strip() == SECTION
        elif inside and line.startswith("|"):
            cells = tuple(cell.strip() for cell in line.strip().strip("|").split("|"))
            if not previous.startswith("|"):
                table = HEADERS.get(cells)
                if table is None:
                    problems.append((number, f"no table of the catalog: {line[:80]}"))
            elif table and not all(re.fullmatch(r":?-+:?", cell) for cell in cells):
                rows.append((number, table, cells))
        previous = line
    return rows, problems


def split_rules(cell):
    """Return the rules of this repository that `cell` cites, or None."""
    local, _, core = cell.partition("core ")
    if core and not all(CORE_LINK.fullmatch(part) for part in core.split(", ")):
        return None
    local = local.removesuffix("; ") if core else local
    ids = local.split(", ") if local else []
    if not ids and not core or not all(re.fullmatch(ID, part) for part in ids):
        return None
    return ids


def check(chapter, documents):
    """Return the number of rows read and the problems as (name, line, text)."""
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
        ids = split_rules(cells[-2])
        if ids is None:
            problem(f"{code}: no list of rules: {cells[-2]}")
            continue
        cited.setdefault(code, set()).update(ids)
        for rule in ids:
            if rule not in rules:
                problem(f"{code}: {rule} has no head")
            elif f"`{code}`" not in rules[rule]:
                problem(f"{code}: {rule} does not name the code")
        status = STATUS.fullmatch(cells[-1])
        if not status:
            problem(f"{code}: no status: {cells[-1]}")
        elif status[1] and status[1] not in ids:
            problem(f"{code}: {status[1]} is proposed and not cited")
        elif status[1] and not rules.get(status[1], "").startswith("Proposed:"):
            problem(f"{code}: {status[1]} is no proposal")

    for name, number, rule, code in items:
        if rule not in cited.get(code, ()):
            problems.append((name, number, f"{code}: no row cites {rule} for it"))
    for table in HEADERS.values():
        if not any(row[1] == table for row in rows):
            problems.append((chapter_name, 0, f"no rows of the {table} table"))
    return len(rows), problems


def main(argv):
    spec = Path(argv[0]) if argv else SPEC
    try:
        documents = [
            (file, file.read_text(encoding="utf-8"))
            for file in sorted(spec.rglob("*.md"))
        ]
        chapter = (spec / CHAPTER, (spec / CHAPTER).read_text(encoding="utf-8"))
    except (OSError, UnicodeError) as error:
        print(f"check_catalog: {error}", file=sys.stderr)
        return 2
    count, problems = check(chapter, documents)
    for name, number, text in problems:
        print(f"{name}:{number}: {text}")
    print(f"check_catalog: checked {count} rows")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
