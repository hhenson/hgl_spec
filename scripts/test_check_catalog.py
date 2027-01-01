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
    def problems(self, **parts):
        text = chapter(**parts)
        return [p[2] for p in check_catalog.check(("c.md", text), [("c.md", text)])[1]]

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

    def test_a_status_is_known(self):
        self.one("no status", execution="| `value.null` | AA-3 | reviewed |")

    def test_a_partly_proposed_status_cites_a_proposal(self):
        row = "| `name.unknown` | name | {} | agreed; {} proposed |"
        self.assertEqual(self.problems(source=row.format("AA-1, AA-2", "AA-2")), [])
        self.one("AA-2 is proposed and not cited", source=row.format("AA-1", "AA-2"))
        self.one("AA-1 is no proposal", source=row.format("AA-1", "AA-1"))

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

    def test_this_repository(self):
        sink = io.StringIO()
        with contextlib.redirect_stdout(sink):
            result = check_catalog.main([])
        self.assertEqual(result, 0, sink.getvalue())


if __name__ == "__main__":
    unittest.main()
