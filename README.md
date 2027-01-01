# HGL specification

The language specification and runtime concepts for HGL, a language for temporal
computation. This repository contains specifications and explanations only.

- [Foundation charter](spec/foundation.md)
- [Specification rules](spec/specification-rules.md)
- [Base language structure](spec/language-structure.md)
- [Language chapters](spec/language/README.md)
- [Testing and eval boundary](spec/testing-and-eval.md)
- [Mandatory core contract](https://github.com/hhenson/hgl_core)
- [Open decisions](https://github.com/hhenson/hgl_spec/issues/2)

Specifications contain rules, illustrative code/APIs, and useful diagrams.
Explanations are added under `explanations/` when a concept needs justification.
Executable HGL, native declarations, and conformance code live in the core or
library that owns them. Read this repository independently of any implementation.

Status: initial language baseline across fourteen chapters. Authoring conventions
and chapter order are agreed. Chapters preserve agreed rules and explicitly label
proposed extensions. Executable conformance remains planned in core.

## Validation

Run `python3 -B scripts/check_rule_heads.py` to require the `- **ID.**` rule-head
form of WRITE-3 in `spec/`. The check scans raw lines and fails a rule ID that
stands in a bold span anywhere but its head, including bold links and bold code
spans (matching the compiler's Markdown-based reader). An example of a head
writes the placeholder `ID`. Run `python3 -B scripts/test_check_rule_heads.py`
for the in-process unit suite and
`python3 -B scripts/test_check_rule_heads_integration.py` for the CLI
integration suite.

Run `python3 -B scripts/check_catalog.py` to require that the diagnostic catalog
is an index: each row gives a code, its category, rules and status, and each
rule it cites names the code. Rules of `hgl_core` are checked for the form of
their link, and with `--core DIR`, the `spec` directory of a checkout of
`hgl_core`, for naming the code too. The workflow `check-rule-heads.yml` gives
it. `python3 -B scripts/test_check_catalog.py` tests the check.
