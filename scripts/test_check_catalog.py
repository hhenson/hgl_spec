#!/usr/bin/env python3
"""Tests of check_catalog.py on small chapters, and on this repository's."""

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_catalog

CORE = "https://github.com/hhenson/hgl_core/blob/main/spec/numeric-operators.md"
RULES = """# Chapter

## Rules

- **AA-1.** A name that nothing binds rejects.

  Codes, each with its primary location:

  - `name.unknown`: the name.
- **AA-2.** Proposed: a second case of `name.unknown`.
- **AA-3.** A null read fails with `value.null`.
"""
SOURCE = "| `name.unknown` | name | AA-1 | agreed |"
EXECUTION = "| `value.null` | AA-3 | agreed |"


def chapter(source=SOURCE, execution=EXECUTION, more="", rules=RULES):
    return (
        f"{rules}\n## Diagnostic catalog\n\n"
        f"| Code | Category | Rule | Status |\n| --- | --- | --- | --- |\n{source}\n\n"
        f"| Execution code | Rule | Status |\n| --- | --- | --- |\n{execution}\n{more}\n"
        "## Next\n\n| Other | Table |\n| --- | --- |\n| a | b |\n"
    )


class CatalogTest(unittest.TestCase):
    def problems(self, core=None, **parts):
        text = chapter(**parts)
        found = check_catalog.check(("c.md", text), [("c.md", text)], core)[1]
        return [p[2] for p in found]

    def one(self, expected, **parts):
        found = self.problems(**parts)
        self.assertEqual(len(found), 1, found)
        self.assertIn(expected, found[0])

    def test_an_index_passes(self):
        self.assertEqual(self.problems(), [])

    def test_a_cited_rule_names_the_code(self):
        self.one("AA-3 does not name the code",
                 source="| `name.unknown` | name | AA-1, AA-3 | agreed |")

    def test_the_catalog_itself_names_no_code_for_a_rule(self):
        rules = RULES.replace("fails with `value.null`", "fails")
        self.one("AA-3 does not name the code", rules=rules)

    def test_a_fenced_example_names_no_code_for_its_rule(self):
        rules = RULES.replace(
            "fails with `value.null`.",
            "fails.\n\n  ```hgl\n  # `value.null`\n  ```")
        self.one("AA-3 does not name the code", rules=rules)

    def test_text_after_a_rule_names_no_code_for_it(self):
        bare = RULES.replace("fails with `value.null`.", "fails.")
        for more in ("Its code is `value.null`.\n",
                     "| Case | Code |\n| --- | --- |\n| A null | `value.null` |\n",
                     "Deliberate rejection:\n\n  `value.null`\n"):
            with self.subTest(more):
                self.one("AA-3 does not name the code", rules=f"{bare}\n{more}")
        self.assertEqual(self.problems(rules=f"{bare}\n  Its code is `value.null`.\n"), [])

    def test_a_fence_ends_at_its_own_marker(self):
        for start, inner, end, own in (
                ("````md", "```", "````", False), ("~~~", "```", "~~~", False),
                ("```", "```hgl", "```", False), ("```", "x", "`````", True)):
            with self.subTest((start, inner, end)):
                block = [start, inner, "x" if own else "`value.null`", end]
                text = "fails.\n\n" + "\n".join(f"  {line}" for line in block)
                text += "\n\n  The code is `value.null`." if own else ""
                found = self.problems(rules=RULES.replace("fails with `value.null`.", text))
                self.assertEqual(found, [] if own else ["value.null: AA-3 does not name the code"])

    def test_text_after_a_fence_is_the_rules_own(self):
        rules = RULES.replace(
            "fails with `value.null`.",
            "fails.\n\n  ```hgl\n  let x = y\n  ```\n\n  The code is `value.null`.")
        self.assertEqual(self.problems(rules=rules), [])

    def test_a_row_without_outer_pipes_is_a_row(self):
        for row in ("`name.other` | name | AA-9 | agreed",
                    "`name.other` | name | AA-9 | agreed |",
                    "| `name.other` | name | AA-9 | agreed"):
            with self.subTest(row):
                self.one("AA-9 has no head", source=f"{SOURCE}\n{row}")
        self.one("AA-9 has no head",
                 execution=f"{EXECUTION}\n`value.other` | AA-9 | agreed")

    def test_a_line_of_a_table_with_no_pipe_is_a_row(self):
        self.one("another number of columns", source=f"{SOURCE}\nname.other")

    def test_a_table_without_outer_pipes_is_a_table(self):
        self.one("no table of the catalog", more=(
            "\nCode | Condition\n--- | ---\n`name.other` | A name\n"))

    def test_a_second_delimiter_is_a_row(self):
        self.one("no code: ---", execution=f"{EXECUTION}\n| --- | --- | --- |")
        self.one("no code: ---", source=f"| --- | --- | --- | --- |\n{SOURCE}")

    def test_a_row_outside_a_table_is_refused(self):
        self.one("a row outside a table", more="\n| `name.other` | AA-3 | agreed |\n")

    def test_a_cited_rule_has_a_head(self):
        self.one("AA-9 has no head",
                 source="| `name.unknown` | name | AA-1, AA-9 | agreed |")

    def test_a_row_cites_a_rule(self):
        self.one("no list of rules", execution="| `value.null` |  | agreed |")

    def test_a_sub_rule_is_no_citation(self):
        self.one("no list of rules", execution="| `value.null` | AA-3b | agreed |")

    def test_a_core_rule_is_a_link(self):
        row = "| `value.null` | {} | agreed |"
        self.assertEqual(self.problems(execution=row.format(f"core [NUM-3]({CORE})")), [])
        self.assertEqual(
            self.problems(execution=row.format(f"AA-3; core [NUM-3]({CORE})")), [])
        self.one("no list of rules", execution=row.format("core NUM-3"))
        for cell in (f"AA-3core [NUM-3]({CORE})", f"AA-3 core [NUM-3]({CORE})",
                     f"AA-3, core [NUM-3]({CORE})", f"; core [NUM-3]({CORE})", "core "):
            with self.subTest(cell):
                self.one("no list of rules", execution=row.format(cell))

    def test_a_core_rule_names_the_code_where_core_is_given(self):
        row = f"| `value.null` | core [NUM-3]({CORE}) | agreed |"
        name = "numeric-operators.md"
        head = "\n\n## Table\n\n| A | B |\n| --- | --- |\n"
        for text in ("- **NUM-3.** Fails with `value.null`.\n",
                     f"- **NUM-3.** Fails.{head}| Null (NUM-3) | `value.null` |\n"):
            with self.subTest(text):
                self.assertEqual(self.problems(core={name: text}, execution=row), [])
        for text, expected in (
                ("- **NUM-3.** Fails.\n", "NUM-3 does not name the code"),
                (f"- **NUM-3.** Fails.{head}| Null (NUM-30) | `value.null` |\n",
                 "NUM-3 does not name the code"),
                ("- **NUM-4.** Fails with `value.null`.\n", "NUM-3 has no head in core")):
            with self.subTest(text):
                self.one(expected, core={name: text}, execution=row)
        self.one("core has no chapter", core={"other.md": ""}, execution=row)

    def test_only_a_row_of_a_table_in_core_names_the_code_for_a_rule(self):
        row = f"| `value.null` | core [NUM-3]({CORE}) | agreed |"
        line = "| Null (NUM-3) | `value.null` |"
        table = f"| A | B |\n| --- | --- |\n{line}"
        for more in (f"```text\n{table}\n```", f"```text\n{line}\n```", line,
                     f"````text\n```\n{table}\n````",
                     f"~~~text\n```\n{table}\n~~~",
                     f"```text\n```text\n{table}\n```",
                     f"```text\n    ```\n{table}\n```",
                     f"| A | B |\n| --- | --- |\n```text\nx\n```\n{line}",
                     f"{line}\n| --- | --- |\n| A | B |"):
            with self.subTest(more):
                text = f"- **NUM-3.** Fails.\n\n## Values\n\n{more}\n"
                self.one("NUM-3 does not name the code",
                         core={"numeric-operators.md": text}, execution=row)

    def test_a_table_with_conditions_is_refused(self):
        self.one("no table of the catalog", more=(
            "\n| Category | Code | Condition |\n| --- | --- | --- |\n"
            "| name | `name.other` | A name |\n"))

    def test_a_row_has_its_columns(self):
        self.one("another number of columns",
                 execution="| `value.null` | A null | AA-3 | agreed |")

    def test_a_category_is_known(self):
        self.one("no source category",
                 source="| `name.unknown` | names | AA-1 | agreed |")
        self.assertEqual(
            self.problems(source="| `name.unknown` | build | AA-1 | agreed |"), [])

    def test_a_status_is_known(self):
        self.one("no status", execution="| `value.null` | AA-3 | reviewed |")

    def test_a_partly_proposed_status_cites_a_proposal(self):
        row = "| `name.unknown` | name | {} | agreed; {} proposed |"
        self.assertEqual(self.problems(source=row.format("AA-1, AA-2", "AA-2")), [])
        self.one("AA-2 is proposed and not cited", source=row.format("AA-1", "AA-2"))
        self.one("AA-1 is no proposal", source=row.format("AA-1", "AA-1"))
        rules = RULES + "- **AA-4.** Proposed: a third case of `name.unknown`.\n"
        self.assertEqual(self.problems(
            rules=rules, source=row.format("AA-1, AA-2, AA-4", "AA-2, AA-4")), [])
        self.one("AA-4 is proposed and not cited",
                 rules=rules, source=row.format("AA-1, AA-2", "AA-2, AA-4"))

    def test_a_code_has_one_row_in_a_table(self):
        self.one("has a row already", execution=f"{EXECUTION}\n{EXECUTION}")

    def test_a_code_may_stand_in_both_tables(self):
        both = EXECUTION + "\n| `name.unknown` | AA-1 | agreed |"
        self.assertEqual(self.problems(execution=both), [])

    def test_a_listed_code_has_a_row_that_cites_the_rule(self):
        rules = RULES + "\n  - `name.other`: the name.\n"
        self.one("no row cites AA-3 for it", rules=rules)

    def test_a_list_in_a_fence_is_no_list_of_codes(self):
        rules = RULES + "\n  ```text\n  - `name.other`: the name.\n  ```\n"
        self.assertEqual(self.problems(rules=rules), [])

    def test_an_empty_table_is_refused(self):
        self.one("no rows of the execution table", execution="")

    def test_exit_codes(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / check_catalog.CHAPTER
            target.parent.mkdir()
            sink = io.StringIO()
            with contextlib.redirect_stdout(sink), contextlib.redirect_stderr(sink):
                self.assertEqual(check_catalog.main([directory]), 2)
                target.write_text(chapter(), encoding="utf-8")
                self.assertEqual(check_catalog.main([directory]), 0)
                target.write_text(chapter(source=SOURCE.replace("AA-1", "AA-3")),
                                  encoding="utf-8")
                self.assertEqual(check_catalog.main([directory]), 1)
                target.write_text(chapter(), encoding="utf-8")
                core = Path(directory) / "core"
                self.assertEqual(check_catalog.main([directory, "--core", str(core)]), 2)
                core.mkdir()
                (core / "numeric-operators.md").write_text("# Numbers\n", encoding="utf-8")
                self.assertEqual(check_catalog.main([directory, "--core", str(core)]), 0)
                target.write_text(chapter(
                    execution=f"| `value.null` | core [NUM-3]({CORE}) | agreed |"),
                    encoding="utf-8")
                self.assertEqual(check_catalog.main([directory, "--core", str(core)]), 1)

    def test_this_repository(self):
        sink = io.StringIO()
        with contextlib.redirect_stdout(sink):
            result = check_catalog.main([])
        self.assertEqual(result, 0, sink.getvalue())


if __name__ == "__main__":
    unittest.main()
