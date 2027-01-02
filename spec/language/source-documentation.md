# Source documentation

Status: agreed documentation-comment and declaration-formatting contracts.
SDOC-11 proposes a diagnostic code.
This is source-language documentation, distinct from specification authoring.

## Rules

- **SDOC-1.** `/** ... */` immediately before a module, an application
  (UNIT-14), function/native function, operator, dispatch (GEN-39a), mesh
  (MESH-1), constant, struct, field, enum, enum member, native type, a
  native type's property, a code in a module's `errors` block (ERR-16), an
  interface, an adaptor, a native adaptor (SVC-2, SVC-10, SVC-30), or
  test documents that declaration. HINT-5 proposes the same of a hint. Only
  whitespace may intervene. Ordinary comments remain comments.
  Repeated/unattached documentation or a body comment claiming a later
  declaration is rejected.

  Codes, each with its primary location:

  - `doc.unattached`: a documentation comment that documents no declaration;
    the comment.
  - `doc.repeated`: a documentation comment before the one that a declaration
    has; the earlier comment.

- **SDOC-2.** Write a short summary followed by structured sections. Their
  text is Markdown (SDOC-7). Remove delimiters, outer blank lines, and common
  indentation; preserve internal spacing, Unicode, escapes, and relative
  indentation. Normalize each line break (LEX-15) to LF. A same-line summary
  does not set subsequent indentation. Do not decorate every source line with
  `*`.
- **SDOC-3.** Section headings start at column zero after common-indent removal;
  contents are indented four spaces. Unknown headings remain prose. Structured
  keys must name real parameters, generics, requirements, or properties. A
  `Requires:` key is the requirement's text as written, and a `Properties:`
  key is the declared name of a property the operator's clauses record
  (GEN-9). The `Args:` of a dispatch name its selector, its other
  parameters and its options, and those of a mesh its key and its options.
  HINT-5 proposes that those of a hint name its settings.
  A struct field is documented by its own comment only (SDOC-1).
  Missing descriptions are permitted. Documentation declares no new type,
  capability, property, constraint, or runtime behavior.
- **SDOC-4.** The public declaration owns public behavior. Selected implementations
  and parts may have their own documentation but cannot replace the interface's
  text. Preserve canonical identity, signature, source association, part, and
  text across checking and documentation extraction; overloads remain distinct.
  A declaration's `expect` lines (FN-20) are kept with its signature.
- **SDOC-5.** A formatting change preserves parsed meaning, attachment, literal
  content, and comments. Separate definitions by one blank line. One-line
  definitions without a documentation comment may stand together. Keep imports
  together. Requires/properties/expect clauses stay attached to their declaration,
  each indented four spaces without intervening blank lines. Keep each line
  break in its written form (LEX-15); an added line break takes the form of
  the source's first line break, or LF when the source has none. Formatting
  twice has the same result.
- **SDOC-6.** Documentation-only changes do not affect execution, overload
  resolution, or provider semantics. Tools may expose math and diagrams but
  must preserve authoritative markup rather than silently reinterpret it.
  An example that runs (SDOC-9) is a test of the program and nothing else
  of it: a change to one changes what the program's tests are, and no more.
- **SDOC-7.** A comment's text is Markdown: CommonMark, with tables. The
  summary and the prose outside a section are Markdown as written. A
  section's contents are Markdown once the section's four spaces are
  removed (SDOC-3), and an entry's description once its key is. A fenced
  block whose info string is `math` holds a formula, written in LaTeX, and
  one whose info string is `mermaid` a diagram, written in mermaid. A tool
  that presents documentation renders both, or shows their text as
  written; it changes neither (SDOC-6). A formula within a line is a
  code span between dollar signs, `` $`a^2 + b^2`$ ``, so that a dollar
  sign in prose is never taken to open one. HTML written in a comment is
  text, shown as written.
- **SDOC-8.** A code span that is a name refers to the declaration the
  name resolves to where the comment stands (UNIT-10): `` `tripled` ``, a
  name with its module, `` `examples.documented.tripled` ``, or a field or
  a member through its owner, `` `Side.buy` ``. A tool that presents
  documentation links it to that declaration. A name that a value and a
  temporal function share (FN-4) refers to both, and the tool links it to
  each. A code span that names no
  declaration is code, and no error: an expression, `` `value + 1` ``, a
  parameter of the declaration documented, or a name nothing declares.
- **SDOC-9.** In an `Examples:` section a fenced block whose info string
  is `hgl` is an example that runs. It is a named test of the comment's
  module, as if a `test` block of that module held its lines (TST-3):
  whatever a named test's block holds it holds, declarations of its
  own among them (TST-1), and nothing else. It imports nothing: what it
  names is what a named test of its module sees. It is checked and run
  with its module's tests, where those are a run's cases (TST-14), and
  its failure is a test's (TST-15). It is known by the declaration it documents and its
  place among that comment's examples, counted from 1. A fenced `hgl` block
  anywhere else in a comment is shown, and is neither checked nor run.
  So is one in `Examples:` whose info string is `hgl no-run`.
- **SDOC-10.** A module's documented interface is the declarations it
  exports (UNIT-3), each with its comment. A tool that presents
  documentation presents those, and the rest where it is asked to.
- **SDOC-11.** Proposed: a key of a documentation comment's `Args:` or `Type
  Args:` section that names no parameter, or no generic parameter, of the
  declaration it documents (SDOC-3) has the code `doc.unknown_key`, in the
  category `name`. Its primary location is the key.

| Section | Contents |
| --- | --- |
| `Args:` / `Type Args:` | Descriptions keyed by declared parameter/generic names |
| `Returns:` / `Raises:` | Result meaning and required failure conditions |
| `Ticks:` / `Validity:` | Publication/admission observations |
| `Properties:` / `Requires:` | Explanations keyed by declared contracts |
| `Options:` | What each option of the declaration does, as a list |
| `Rules:` / `Status:` | The rules a declaration or a case rests on, and a case's standing |
| `Notes:` / `Examples:` | Additional prose, examples, math, and diagrams |

Accepted illustration, complete module:

```hgl
module examples.documented

/**
Double a value, as `tripled` triples one.

Args:
    value: Input value.

Returns:
    Twice the input, $`2v`$.

Examples:
    ~~~hgl
    assert doubled(2) == 4
    assert doubled(tripled(1)) == 6
    ~~~
*/
const fn doubled(value: i64) -> i64 => value * 2

/** Triple a value. */
const fn tripled(value: i64) -> i64 => value * 3

/**
Apply a function to a value twice.

Examples:
    ~~~hgl
    const fn add_one(x: i64) -> i64 => x + 1
    assert twice(add_one, 1) == 3
    ~~~
*/
const fn twice(f: const fn(i64) -> i64, value: i64) -> i64 => f(f(value))

/** The deepest level a book is kept to. */
export const depth: i64 = 10

/** A side of the order book. */
export enum Side {
    /** The bid side. */
    buy,
    /** The offer side. */
    sell,
}
```

The comments document doubled, tripled, twice, depth, Side, and each
member of Side. A property of a native type takes its comment as a
struct's field does: in `export native type Handle { ... }`,
`/** Its size. */` on the line before `size: i64` documents that property. The example of `twice` begins with a helper of its own, `add_one`,
as a named test may (TST-1), which nothing else in the module names. In
the comment of `doubled`, `` `tripled` `` refers to that function (SDOC-8),
`` $`2v`$ `` is a formula (SDOC-7), and the block under `Examples:` is a
test of the module with two assertions, known as the first example of
`doubled` (SDOC-9); its fence is of tildes, which Markdown admits as it
does backticks. Deliberate rejection: `Args:` names a parameter absent
from that declaration. Conformance planned.

Accepted illustration, complete module, a dispatch and a mesh (SDOC-1).
Conformance planned:

```hgl
module examples.documented_choice

export abstract struct Instrument { id: str }

export struct Share : Instrument {}

export struct Option : Instrument { strike: f64 }

/**
What an instrument is worth.

Args:
    what: The instrument. Its struct chooses the rule.
    spot: The price of the share.

Examples:
    ~~~hgl
    assert eval worth(what: [Share(id: "a")], spot: [5.0]) == [5.0]
    ~~~
*/
export dispatch worth(what: atomic<Instrument>, spot: f64) -> f64 { return spot }

/** An option is worth what the share costs above the strike. */
impl fn worth(what: atomic<Option>, spot: f64) -> f64 => spot - what.strike

const fn plus(n: i64, rest: result<i64, error>) -> result<i64, error> => ok(n + rest)

/**
The sum of the whole numbers from 1 to a last one.

Args:
    n: The last number. Below 1 the sum is 0.
*/
export mesh sum_to(n: i64) -> result<i64, error> {
    return if n < 1 { ok(0) } else { plus(n, sum_to(n - 1)) }
}
```

The module's interface has `worth` and `sum_to`, each with its comment
(SDOC-10). The comment before the `impl fn` documents that candidate, and
takes nothing from that of `worth` (SDOC-4). A key `who` in the `Args:` of
`worth` or of `sum_to` rejects (SDOC-3), as neither has a parameter of that
name.

Accepted illustration, complete module, the spacing of one-line definitions
(SDOC-5). Conformance planned:

```hgl
module examples.one_line_definitions

const fn doubled(value: i64) -> i64 => value * 2
const fn tripled(value: i64) -> i64 => value * 3

/** Add one to a value. */
const fn add_one(value: i64) -> i64 => value + 1

const fn squared(value: i64) -> i64 => value * value
```

`doubled` and `tripled` may stand together, or have one blank line between
them. `add_one` has a documentation comment, so one blank line separates it
from the definition on each side.

Accepted illustration, complete application:

```hgl
/** Runs `started`. */
application examples.documented_run

fn started() -> i64 => 1

run started()
```

The comment documents the application, as one before a `module` line
documents the module (SDOC-1), and `` `started` `` in it refers to the
function (SDOC-8). Conformance planned.

## Core boundary

Documentation has no runtime effect. Core declarations use the same comment
contract; documentation extraction and rendering are tool responsibilities.
