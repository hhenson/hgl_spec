# Source text

Status: agreed lexical baseline carried forward. Literal-domain and contextual
admission rules are completed by the linked chapters. That `final` is a
contextual name (LEX-10) is proposed (GEN-53), and so is `hint` (HINT-5).
LEX-30, that a `zoned_datetime` which a computation makes is not known where
the program is compiled, is proposed.

## Grammar

```ebnf
IDENTIFIER = ( ascii_letter | "_" ), identifier_tail ;
identifier_tail = { ascii_letter | digit | "_" } ;
ascii_letter = ? ASCII A through Z or a through z ? ;
digit = "0" | "1" | "2" | "3" | "4"
      | "5" | "6" | "7" | "8" | "9" ;
digits = digit, { [ "_" ], digit } ;
hex_digit = digit | ? ASCII A through F or a through f ? ;
hex_digits = hex_digit, { [ "_" ], hex_digit } ;
binary_digit = "0" | "1" ;
binary_digits = binary_digit, { [ "_" ], binary_digit } ;
INTEGER_LITERAL = digits | "0x", hex_digits | "0b", binary_digits ;
FLOAT_LITERAL = digits, ".", digits, [ exponent ] | digits, exponent ;
exponent = ( "e" | "E" ), [ "+" | "-" ], digits ;
STRING_LITERAL = "\"", { string_character | escape }, "\"" | text_block ;
string_character = ? Unicode scalar other than quote, backslash, line feed, or carriage return ? ;
escape = "\\", ( "\"" | "\\" | "n" | "r" | "t"
               | "u", "{", hex_digit, { hex_digit }, "}" ) ;
text_block = "\"\"\"", line_break, { text_line, line_break },
             { whitespace_character }, "\"\"\"" ;
text_line = { text_character | escape } ;
text_character = ? Unicode scalar other than backslash, line feed, carriage return,
                   or the first of three quotes in a row ? ;
line_break = line_feed | carriage_return, [ line_feed ] ;
line_feed = ? U+000A ? ;
carriage_return = ? U+000D ? ;
NL = ? one or more significant line breaks after continuation handling ? ;
EOF = ? end of the source file ? ;
literal = INTEGER_LITERAL | FLOAT_LITERAL | STRING_LITERAL
        | TEMPORAL_LITERAL | "true" | "false" | "null" ;
```

A lone `_` is classified as a placeholder token, not an identifier.

## Rules

- **LEX-1.** Source is UTF-8. Identifiers match an ASCII letter or underscore
  followed by zero or more ASCII letters, digits, or underscores. Reserved
  words and the lone placeholder are classified separately.
- **LEX-2.** Strings use double quotes. Their contents may be Unicode. Unknown
  escapes, unclosed strings, and unclosed comments are source errors.

  Codes, each with its primary location:

  - `string.unclosed`: a string that reaches a line break or the end of the
    file; the literal. LEX-25 has a text block's.
  - `string.unknown_escape`: an escape outside the admitted set; the escape.
  - `comment.unclosed`: a block or documentation comment that reaches the end
    of the file; the comment.

- **LEX-3.** `#` starts a line comment; `/* ... */` is a non-nesting block
  comment. `//` is floor division. Comment contents do not become tokens;
  source locations and significant line breaks remain meaningful.
- **LEX-4.** Braces delimit blocks. Indentation is non-semantic. A semicolon is
  not an ordinary statement terminator. Native hook markers are a separate
  [declaration form](native-boundaries.md).
- **LEX-5.** A newline separates declarations or statements only where one
  can end. Ignore it inside parentheses, brackets, and angle-bracketed lists,
  and inside braces that hold a list rather than statements or members:
  set and dictionary literals and struct values (EXPR-9), the braces of a
  loop in a struct value (TYPE-28) among them, import sets,
  constraint sets and `each` constraints, the fields written after
  `has struct` (GEN-59), operator property lists, pack
  types, operator configuration (EXPR-10), and the option of a
  `capture` (ERR-8). The braces of a struct type without a name hold
  members wherever they stand, inside parentheses or angle brackets too, and
  a newline separates those (TYPE-27). Elsewhere, ignore
  the one line break between two tokens where the declaration or statement
  before it is incomplete, or where the token after it cannot begin a
  declaration or statement and continues the one before. A `properties`
  clause continues its operator declaration. After a declaration or
  statement that can end, a token that can begin one does: `!`, `(`, and
  `[` start a new statement there, so a prefix `!`, a call, and an index do
  not continue a line. `-` there is the binary operator and continues the
  line: a statement that began with it would have no effect. `.` there
  reaches into what the line before ended with and continues it likewise:
  `.member` (TYPE-7) begins no statement after another. Where no statement
  precedes it in its block it is an expression, and may be the block's
  value (CTRL-10): `{ .buy }`. `in` after a declaration or statement
  that can end is a name and begins the next, as any name does. The
  membership word (EXPR-21) continues onto a new line only inside the
  parentheses, brackets, lists and braces above, or after `\` (LEX-26):
  after an incomplete declaration or statement too, `in` first on its
  line is none. So it is with the relation word `has` (GEN-59). Two or
  more line breaks between two tokens, as around a blank line, always
  separate. A body's opening brace continues its header across one line
  break: the header is incomplete without its body.
- **LEX-6.** Inside blocks, indentation alone cannot join statements. Two
  ordinary statements on one physical line are rejected. An inject list may
  continue after a comma when the next line begins with a name.
- **LEX-7.** Minus is an operator, not part of a numeric literal. Required
  literal range checks use the i64/f64 domains. The literal 2^63 is in the
  i64 domain only as the direct operand of a unary minus, the signed minimum,
  which enum numbering admits too. Runtime overflow policy is not supplied
  by lexing.

  Codes, each with its primary location:

  - `number.integer_range`: an integer literal outside its required domain;
    the literal.

- **LEX-8.** Nested generic closers use separate `>` tokens. A digit run
  immediately followed by letters is a duration or tenor candidate; an
  unknown unit is rejected rather than split into a number and identifier. A
  valid exponent without a following unit remains a float: `1e5` is valid,
  `1e5m` is not.
- **LEX-15.** A line break is a line feed, a carriage return immediately
  followed by a line feed, or a carriage return alone. A carriage return and
  the line feed directly after it are one line break, not two. The three forms
  are equivalent in every rule: ending a line comment, bounding a string,
  significant newlines, and counting physical lines. A source may mix them;
  none is preferred. An ordinary string with no closing quote on its line
  ends before the line break: a `\` directly before the break belongs to the
  string, and the break stays a newline of its own, under LEX-5, from which
  recovery resumes. The string is still unclosed (LEX-2). Breaks in a text
  block are LEX-25's.

Hard reserved words:

```text
module part use as export abstract impl instantiate operator fn struct enum
requires is let var state cache inject return if else switch start when stop
for while yield test assert raises eval run true false null bool i64 f64 str
bytes any date time datetime duration tenor civil_datetime zoned_datetime
zoned_time timezone atomic tuple list set dict rolling_window result ref signal
endpoint delta error
```

- **LEX-9.** A member name is any word of identifier form (LEX-1), a hard
  reserved word included: the name of a struct field or enum member, a member
  reached with `.`, and a named-argument label cannot be taken for what the
  word reserves: `quote.time`, `ranges.list`, `.error`, `order.if`. A
  reserved word names no parameter, local, function, or type: written
  where a name is expected it is no identifier, and rejects as any token
  out of its place does (`syntax.expected_token`), `fn if()`. `const` is a
  modifier only in positions that admit it; elsewhere it is an ordinary
  identifier, including callable and imported names (FN-5).
- **LEX-10.** The contextual names are `const`, `native`, `type`, and `Type` (TYPE-18);
  `application`, at the head of a file (UNIT-14), `integration_test`,
  before a test's name (TST-17), `errors`, before the `{` of a
  module's block of error codes (ERR-16), and `expect`, at the head of a
  clause after a declaration's signature (FN-20);
  `final`, directly before the `impl` of a candidate (GEN-53, proposed);
  `case`, `default`, `in`, `each`, `without`, `unbounded`, `properties`,
  `associative`, `commutative`, `identity`, `suppress_warning`, and
  `timeout`;
  `restart`, as the name in the option of a `capture` (ERR-8);
  `ordered`, before `: false` or `: requires` in the braces of GEN-45
  (proposed);
  `with` and `key`, together and before a `{`, after a type that stands in
  a key (TYPE-25, condition 9), after the type of the key of a `subscribe`
  or of a `mesh` (MESH-1), after the type of a struct's field or a type
  inside it at a place that condition 9 names,
  `legs: list<Leg with key {.id}>` with the `Leg` of
  [`examples.field_hints`](types-and-values.md#hints-on-a-structs-field), or
  in a generic argument;
  `with` alone, after the type of a struct's field and on the line on which
  that type ends, before a name (HINT-1), so that a `with` that begins a line
  there is a field's name;
  `hint`, where a top-level item of a file begins, after `export` there too,
  and only where a name follows the word (HINT-5, proposed);
  `dispatch` and `mesh`, each where a top-level item of a file or a
  declaration of a test begins, after `export` there too, and only where a
  name follows the word (GEN-39, MESH-1);
  `feed`, `subscribe`, `request`, `publish`, `channel`, and `adaptor`,
  each where a top-level item of a file begins, after `export` and,
  for `adaptor`,
  after `native` there too, and `adaptor` where a declaration of a test
  begins, after `export` there too (TST-1), and only where a name
  follows the word,
  `serves`, after an adaptor's name, generic parameters and options,
  `bind`, where a top-level item of a file or a statement of a test
  begins, and only where a name follows the word, at once or after the
  braces of its own options, and `at`, after what a `bind` names
  (SVC-2, SVC-11): each of these tests is of the tokens that follow and
  of no declaration, so `feed(1)` and `bind{limit: 1}(x)` are calls of
  ordinary names, and `bind unknown` is a `bind`;
  `burst` and `conflate`, as the callee of a call in an adaptor's body
  (SVC-16);
  `arg_keys`, as the pack's keys written `arg_keys(Ps)` after `in` (GEN-17),
  and `strip_null`, as the type `strip_null(T)` in a `requires` (GEN-3d);
  `field_names`, as the names of a struct's fields written
  `field_names(S)` after `in` (proposed, TYPE-29);
  `has`, directly after a complete operand on its line, whatever the
  operand is, a line break that LEX-5 ignores inside delimiters or that
  LEX-26 continues beginning no line (GEN-59): `has(d, key)`, which
  follows none, is a call of an ordinary name;
  the capability names (TIME-8); and the result forms `ok`, `err`, `is_ok`,
  `is_err`, and `capture` (ERR-13). Each acquires its special meaning only in
  its defined positions. A contextual spelling is not globally reserved.
  `error(message: text)` is a constructor despite `error` being reserved in
  ordinary name positions. No other reserved type name is called
  directly: `str(value)`, `bytes(value)`, and `any(value)` are no
  expressions, and each rejects as a token that begins none does
  (`syntax.expected_token`); a conversion is written `convert<str>(value)` or
  `convert<bytes>(value)`. `delta<T>(...)` is the constructor TYPE-16
  gives.

  Accepted illustration, fragment: outside their positions `strip_null`
  and `arg_keys` are ordinary names, a function and a local:

  ```hgl
  fn strip_null(x: i64) -> i64 => x

  fn count(n: i64) -> i64 {
      let arg_keys = n + 1
      return strip_null(arg_keys)
  }
  ```

## Temporal literals

```ebnf
TEMPORAL_LITERAL = "@", temporal_body | duration_literal | tenor_literal ;
temporal_body = calendar_date, [ "T", clock_time,
                                 [ utc_offset, [ zone_annotation ] | zone_annotation ] ]
              | clock_time, [ zone_annotation ] | zone_annotation ;
calendar_date = digit4, "-", digit2, "-", digit2 ;
clock_time = digit2, ":", digit2, [ ":", digit2, [ ".", fraction ] ] ;
utc_offset = "Z" | ( "+" | "-" ), digit2, [ ":", digit2 ] ;
zone_annotation = "[", zone_component, { "/", zone_component }, "]" ;
zone_component = zone_character, { zone_character } ;
zone_character = ascii_letter | digit | "_" | "-" | "+" | "." ;
digit2 = digit, digit ;
digit4 = digit2, digit2 ;
fraction = digit, [ digit, [ digit, [ digit, [ digit, [ digit ] ] ] ] ] ;
duration_literal = duration_part, { duration_part } ;
duration_part = digits, [ ".", digits ], duration_unit ;
duration_unit = "d" | "h" | "m" | "s" | "ms" | "us" ;
tenor_literal = tenor_part, { tenor_part } ;
tenor_part = digits, tenor_unit ;
tenor_unit = "Y" | "M" | "W" | "D" | "B" ;
```

- **LEX-11.** `T`/`Z` are uppercase. Seconds and offset minutes default to
  zero. Fractional seconds have one to six digits. Calendar fields must exist;
  time excludes `24:00:00` and leap seconds. Date/time with no offset and no
  zone is civil, not an implicit UTC instant. A zoned datetime may leave out
  its offset, which its zone then gives (LEX-12).
  A literal has the type of the parts it writes: a date is a `date`; a time
  a `time`, and with a zone a `zoned_time`; a date and time a
  `civil_datetime`, with an offset a `datetime`, and with a zone, with an
  offset or without one, a `zoned_datetime`; a zone alone a `timezone`.

  Codes, each with its primary location:

  - `date_time.invalid_field`: a date or time field that breaks this rule, but
    for the number of fraction digits, which is `date_time.malformed`
    (LEX-18); the literal.

- **LEX-12.** Zone components are nonempty, neither `.` nor `..`, with no
  leading/trailing/repeated slash; the name is at most 255 bytes. A bracketed
  name that breaks this form, an empty one included, is an invalid zone and
  not a malformed literal: `@[]`, `@[/Europe]`, `@[Europe//London]`. The
  source rejection is `date_time.invalid_zone`. At execution, when the
  literal is evaluated, the selected provider checks the exact name. For a
  `zoned_datetime` it also checks the written offset at the instant the date,
  time and offset give (LEX-19). A name outside the provider's catalog or an
  offset that differs from the zone's at that instant fails with
  `date_time.zone_resolution`.

  A `zoned_datetime` written without an offset takes it from its zone, which
  the provider finds where the literal is evaluated. Where a zone's clocks go
  back, a local time occurs twice, and where they go forward, some do not
  occur. In both cases the offset in force before the change is used. So the
  first of two equal local times is taken, and a time that does not occur is
  moved forward by the length of the gap. Each such choice is warned of
  (`date_time.offset_chosen`, ERR-10). A written offset is checked and never
  replaced. A literal with no offset whose instant is outside the years 1 to
  9999 (TYPE-2) fails with `date_time.zone_resolution`. After the last change
  the provider's data lists, a zone keeps the rule it then has, its yearly
  changes included.

  A value that is, or holds, a `zoned_datetime` written without an offset is
  not known where the program is compiled. LEX-30 proposes the same of one that
  a computation makes. Neither such a value nor a constant
  computed from one is a compile-time constant. Where one is required it
  rejects with that place's code: for a generic value parameter (GEN-8c,
  `generic.argument_constant`) or its default (GEN-2d, the same code), a
  `switch` label (CTRL-12, proposed: `switch.label_constant`), an enum's
  number (TYPE-7, `enum.value`), a tuple's index (EXPR-7, `tuple.index`), a
  list's size (TYPE-10, `list.size`), a window's size (TYPE-11,
  `rolling_window.size_kind`) or the `path` of an interface (SVC-3). Where
  none is required, it is an ordinary
  value that is not known when compiling, as a `const` parameter is: an index
  outside a list fails where it is evaluated (EXPR-7), a `const` argument's
  failure is an execution failure (FN-1), and an `if` on it in an unrolled
  pass checks both its branches (CTRL-16). A `requires` whose answer needs
  such a value does not hold (GEN-3), unless a default gives the value, where
  GEN-2d decides. Such a value is not seen to be the same
  as another key or member (EXPR-9), and a condition that reads it is a guard
  as the program runs (FN-20). A constant, or the default of a parameter or of
  a field, computed from it is worked out as the program runs, and a failure
  there is an execution failure.

  A constant or a default keeps the name, and the offset where one is
  written, and forming the constant or default makes no provider check, so none
  of these failures is a `constant.failure` (UNIT-13, UNIT-8, ERR-9). The
  same selected provider serves a test or application and its runs (TST-3,
  UNIT-14). It checks a literal when evaluated, a constant when read and a
  default when used, even in a statement before the first run or in a test
  with no run. A default that is not used needs no check. Zone aliases retain
  their names.

  The compiler warns, at the literal, where its own zone data shows a choice.
  The warning fixes nothing: the run's provider decides, and its data may be
  newer. The compiler does not report a zone that its data does not have. The
  run's log warns of a choice that the compiler did not report, or that
  differs from the one it reported: once for each literal while a program
  executes, however often it is evaluated and in however many runs.

  Codes, each with its primary location:

  - `date_time.invalid_zone`: the literal.

- **LEX-13.** Duration units occur once each, in descending order. Only the
  final part may have a fraction. Exact decimal scaling must yield whole
  microseconds in the duration domain. No exponent or internal whitespace is
  admitted. One day is exactly 86,400 seconds.
- **LEX-28.** A tenor's units are uppercase: `Y` years, `M` months, `W`
  weeks, `D` days, and `B` business days. `Y`, `M`, `W`, and `D` occur once
  each, in that order; `B` is written alone. Each part is a whole number: no
  fraction, exponent, or internal whitespace is admitted. A year is twelve
  months and a week seven days, so the literal denotes a count of months and
  a count of days, or a count of business days (TYPE-17), each in the i64
  domain. Case tells a tenor from a duration: `3M` is three months and `3m`
  three minutes.
- **LEX-14.** `<=>` is one full-comparison operator token, not `<` followed
  by `=>` or `<=` followed by `>`. It continues a line as the other binary
  operators do (LEX-5). Operator configuration uses ordinary brace/colon
  tokens.
- **LEX-29.** `..<` is one token, the range's (EXPR-16). A digit
  run directly followed by `..<` is an integer, and its `.` begins no
  fraction: `0..<n` is a range from 0.
- **LEX-30.** Proposed: a `zoned_datetime` that a computation makes, as by
  adding a duration to one, is not known where the program is compiled,
  though each literal in the computation writes its offset. The run's provider
  finds the offset of the zone at the new instant (TYPE-2), and its data may
  be newer than the compiler's. What LEX-12 and UNIT-13 say of a value or a
  constant that is, holds or is computed from a `zoned_datetime` written
  without an offset holds of it too: it is no compile-time constant, it is
  worked out as the program runs, and a failure there is an execution failure.

  This goes by what is written, and not by the result: a value plus `0s` is
  one that a computation makes, though its instant and offset stay as they
  were. To name one, to
  hold one in another value, to take it out again or to choose one by an `if`
  makes none: a literal with its offset stays as known as it was.

  Proposed illustration and deliberate rejection, bounded fragment.
  Conformance planned:

  ```hgl
  const LATER: zoned_datetime = @2026-03-28T12:00+00:00[Europe/London] + 1d
  const LATER_HOUR: i64 = LATER.hour
  const SAME_HOUR: i64 = (@2026-03-28T12:00+00:00[Europe/London] + 0s).hour
  const WRITTEN_HOUR: i64 = @2026-03-28T12:00+00:00[Europe/London].hour

  const fn sized(values: list<f64, WRITTEN_HOUR>) -> f64 => values[0]
  # expect-error(type, "list.size")
  const fn unsized(values: list<f64, LATER_HOUR>) -> f64 => values[0]
  ```

  The constants are accepted. `LATER_HOUR` is 13 where the provider gives
  London `+01:00` at that instant, and 12 where it gives `+00:00`.
  `WRITTEN_HOUR` is 12, and may be a size. `SAME_HOUR` is 12 too wherever it
  is evaluated, but may not be a size: in place of `LATER_HOUR` it rejects as
  well.

Accepted illustrations, lexical fragments:

| Source | Observation |
| --- | --- |
| `1h30m` | One duration token, ninety minutes |
| `-250ms` | Minus followed by a duration token |
| `1Y6M` | One tenor token, eighteen months |
| `2W` | One tenor token, fourteen days |
| `2B` | One tenor token, two business days |
| `@09:30` | Time, seconds zero |
| `@2026-09-03T09:30Z` | UTC instant |
| `@[Europe/London]` | Named zone, subject to provider validation |
| `@0001-01-01T01:00+01` | The first instant, `@0001-01-01T00:00Z` |
| `@9999-12-31T22:59:59.999999-01` | The last instant, `@9999-12-31T23:59:59.999999Z` |

Deliberate source rejections (LEX-19), `date_time.instant_range`.
`@0001-01-01T00:59:59.999999+01` is one microsecond too early and
`@9999-12-31T23:00-01[UTC]` one microsecond too late.

Accepted source, execution failure (LEX-12). With London's summer offset
of `+01:00`, evaluating `@2026-09-03T08:30Z[Europe/London]` fails with
`date_time.zone_resolution`. Evaluating `@[Nowhere/Atlantis]` fails with
the same code where that name is absent from the provider's catalog.
`const home: timezone = @[Nowhere/Atlantis]` is accepted. A run that reads
`home` fails with that code, and so does a test whose own statement reads
it, with no `eval`.

Accepted source, a zone with its offset left out or written (LEX-12).
London's clocks go forward an hour at 01:00 UTC on 29 March 2026 and back at
01:00 UTC on 25 October 2026. New York's went back by 3 minutes and 58 seconds
on 18 November 1883, from the offset `-04:56:02` to `-05:00`:

| Source | Result when evaluated |
| --- | --- |
| `@2026-09-03T09:30[Europe/London]` | The same value as `@2026-09-03T09:30+01:00[Europe/London]` |
| `@2026-10-25T01:30[Europe/London]` | Occurs twice: the first, `+01:00`, with the warning `date_time.offset_chosen` |
| `@2026-10-25T01:30+00:00[Europe/London]` | The second of the two |
| `@2026-03-29T01:30[Europe/London]` | Does not occur: `@2026-03-29T02:30+01:00[Europe/London]`, with the warning `date_time.offset_chosen` |
| `@2026-03-29T01:30+00:00[Europe/London]`, or with `+01:00` | Fails with `date_time.zone_resolution` |
| `@1883-11-18T12:01[America/New_York]` | Occurs twice: the first, `-04:56:02`, with the warning `date_time.offset_chosen`. No literal can write that offset (LEX-19) |

Accepted declaration fragments, constants computed from such a value (LEX-12):

```hgl
const opens: zoned_datetime = @2026-09-03T09:30[Europe/London]
const hour: i64 = opens.hour
const share: i64 = 1 // (opens.hour - 9)
```

A run that reads `hour` reads 9. One that reads `share` fails with
`numeric.division_by_zero`, and the compiler reports no `constant.failure`.

Accepted source, such a value where no compile-time constant is required
(LEX-12). `pick` takes a `const n: i64`, and `xs` is a `list<f64, 3>`:

| Source, in a value function | Result |
| --- | --- |
| `pick(1 // (opens.hour - 9))` | Fails as it runs with `numeric.division_by_zero`, and is no `constant.failure` |
| `xs[hour]` | Fails as it runs with `value.index_out_of_range`, and is no `list.index` |
| `if hour == 9 { ... } else { ... }`, in a loop over a struct's fields | Both branches are checked, and the first runs |

Deliberate rejections, `hour` where a compile-time constant is required
(LEX-12): `sized<f64, hour>(1.0)`, with `sized` of
[GEN-8c](generics-and-operators.md#rules) (`generic.argument_constant`);
`case hour:` (proposed: `switch.label_constant`); `pair[hour - 8]` for a
tuple `pair` (`tuple.index`); the types `list<f64, hour>` (`list.size`) and
`rolling_window<f64, hour>` (`rolling_window.size_kind`); and
`enum Level { low = hour, high }` (`enum.value`), at `hour` alone. GEN-2d has
the defaults. With `requires a == hour` on a function that declares
`<const a: i64>`, a call that gives `a` as 9 rejects (`requires.unmet`). With
`requires a == 9 || a == hour` it is accepted, since the answer does not need
`hour`.

Deliberate rejections: `30m1h`, `0.5us`, `6M1Y`, `1M2B`, `1.5M`,
`@2026-02-29`, and an unclosed string violate the corresponding
lexical/literal rules. Conformance is planned.

Accepted illustration, line breaks, with LF and CR naming the two characters:
the source `a` LF `b` CR LF `c` CR `d` has four physical lines and `d` begins
line 4. CR CR LF is two line breaks, as is LF CR. A source rewritten from one
form to another keeps its tokens, their lines and columns, and its meaning.

## Tokens and literals

```ebnf
WHITESPACE = whitespace_character, { whitespace_character } ;
whitespace_character = ? U+0020 or U+0009 ? ;
LINE_CONTINUATION = "\\", { whitespace_character }, line_break ;
PUNCTUATION = "..." | "..<" | "<=>" | "//="
            | "::" | "->" | "=>" | "==" | "!=" | "<=" | ">=" | "&&" | "||"
            | "//" | "+=" | "-=" | "*=" | "/=" | "%="
            | "(" | ")" | "[" | "]" | "{" | "}" | "," | ";" | ":" | "." | "@"
            | "?" | "!" | "+" | "-" | "*" | "/" | "%" | "=" | "<" | ">" ;
```

- **LEX-16.** Source that is not well-formed UTF-8 is a source error. One
  U+FEFF at the start of a source is ignored. Outside strings and comments,
  WHITESPACE separates tokens and has no other meaning; any other character
  that begins no token is a source error.

  Codes, each with its primary location:

  - `syntax.invalid_encoding`: source that is not well-formed UTF-8; the first
    offending byte.
  - `syntax.unexpected_character`: a character that begins no token; the
    character.

- **LEX-17.** Each PUNCTUATION alternative is one token. At every position
  the longest matching token is taken, whatever the context; LEX-14 is an
  instance. No token joins `>` to a following `>`, which gives LEX-8's separate
  closers. `>` directly followed by `=` is `>=` even after generic arguments:
  write `list<i64> = value`.
- **LEX-18.** A numeric, duration, tenor, or temporal literal is never split
  into a literal and a name. It can end only where the next character is not an
  ASCII letter, digit, or underscore; when the text up to there is not one
  valid literal, all of it is rejected. `12abc` is one malformed literal, not
  `12` followed by `abc`; so are `1.5x`, `1e`, `1_`, and `1h_`. `@` directly
  followed by a digit or `[` begins a temporal literal and is rejected when
  none matches. A fraction of more than six digits matches no temporal form:
  `@09:30:00.1234567` rejects with `date_time.malformed`. A run in which
  every part is a digit run (LEX-22), with
  a fraction that is a digit run or without one, followed by a unit, the
  units all a duration's or all a tenor's, has the form of a duration or
  of a tenor: where it breaks LEX-13 it rejects with `duration.invalid`,
  `1m1h`, `1.5h30m`, `1_000m1_000h`, and where it breaks LEX-28 with
  `tenor.invalid`, `1M1M`, `1.5D`, `1_000.5D`. Any other run that begins
  with a digit and has the form of no literal rejects with
  `number.malformed`: `1e5m` (LEX-8), `5q`, `1hh`, `1_s`, `1__0s`, `1h1D`.

  Codes, each with its primary location:

  - `number.malformed`: the run.
  - `duration.invalid`: the literal.
  - `tenor.invalid`: the literal.
  - `date_time.malformed`: an `@` run that matches no temporal form; the run.

- **LEX-19.** A UTC offset has hours `00` to `23` and minutes `00` to `59`.
  Where a literal writes an offset, subtract it from the written date and
  time to get the UTC instant. If its year is outside 1 to 9999 (TYPE-2),
  reject the literal with `date_time.instant_range`, with or without a zone
  name. This check uses only the source, even in a branch that never runs.
  LEX-12 has the instant of a literal that leaves its offset out.

  Codes, each with its primary location:

  - `date_time.invalid_field`: offset hours or minutes outside those of this
    rule; the literal.
  - `date_time.instant_range`: the literal.

- **LEX-20.** A float literal denotes the f64 nearest its exact decimal value,
  ties to even. One that rounds to infinity is rejected under LEX-7. A nonzero
  literal that rounds to zero or to a subnormal is accepted.

  Codes, each with its primary location:

  - `number.float_range`: a float literal that rounds to infinity; the
    literal.

- **LEX-21.** A block or documentation comment separates tokens as whitespace
  does. One that contains a line break also counts as one line break at its
  position. A line comment ends before its line break, which remains. `/**/`
  is an empty block comment, not a documentation comment.
- **LEX-22.** One `_` may stand between two digits of any digit run in an
  integer, float, duration, or tenor literal: a whole part, a fraction, an
  exponent, and hexadecimal or binary digits. It does not change the value.
- **LEX-23.** `0x` directly followed by a hexadecimal digit begins a
  hexadecimal integer literal; `0b` directly followed by `0` or `1` begins a
  binary one. Neither is a duration or tenor candidate (LEX-8). The prefix
  letter is lowercase; hexadecimal digits may be of either case. The value
  is a non-negative integer under the range rule for decimal literals
  (LEX-7).

  Codes, each with its primary location:

  - `number.integer_range`: such a literal outside that range; the literal.

- **LEX-24.** `\u{...}` in a string denotes the Unicode scalar value numbered
  by its one to six hexadecimal digits. A surrogate or a number above 10FFFF
  is rejected.

  Codes, each with its primary location:

  - `string.invalid_escape`: a `\u{...}` that names no Unicode scalar value;
    the escape.

- **LEX-25.** A text block is a string literal over several lines. `"""`
  opens one and is directly followed by a line break. The block closes at
  the next `"""`, which follows only spaces and tabs on its line. Its value
  is the lines between, joined by line feeds whatever line-break form the
  source uses (LEX-15); no line feed follows the last line. The spaces and
  tabs before the closing `"""` are removed from the start of every line. A
  line of only spaces and tabs contributes an empty line; any other line
  that does not start with them is rejected. Escapes apply as in other
  strings; a `"` needs one only where it would begin `"""`. A `\` directly
  before a line break is an unknown escape, and the block continues. A block
  the file ends before closing is an unclosed string (LEX-2).

  Codes, each with its primary location:

  - `string.malformed_text_block`: a text block that breaks this layout; the
    offending delimiter or line.
  - `string.unclosed`: a text block that the file ends before it closes; the
    literal.
  - `string.unknown_escape`: a `\` directly before a line break; the escape.

- **LEX-26.** `\` followed by a line break, with only spaces or tabs between
  them, is a line continuation. It separates tokens as whitespace does, and
  its line break is not a line break: the next line continues the current
  one whatever it begins with (LEX-5). No comment follows the `\` on its
  line. A continuation stands between tokens, never inside one: a `\` that
  an unclosed ordinary string holds continues nothing (LEX-15). Outside a
  string literal or comment, any other `\` begins no token (LEX-16).
- **LEX-27.** An opening bracket directly follows what it applies to: no
  whitespace, comment, line break, or line continuation stands between
  them. This holds for the `(` of a call or a parameter list, the `[` of an
  index, the `<` of generic parameters or arguments, and the `{` of a
  cardinality: `f<T>(x)`, `rows[i]`, and `...T{2}`, never `f <T>(x)`,
  `f<T> (x)`, `rows [i]`, or `...T {2}`. A `(` or `[` on the next line is no
  call's or index's: LEX-5 says whether it begins a statement or completes
  the one before. A call here is a call suffix, the arguments of a typed or
  delta constructor, an `error(...)` constructor, `raises(...)`, a
  constraint call, and a warning or a timeout annotation. In an
  expression, a `<` that stands apart from the name before it is a
  comparison.

Accepted illustrations, lexical fragments:

| Source | Observation |
| --- | --- |
| `list<list<i64>>` | Two `>` tokens close the two argument lists |
| `1e-400` | Float zero |
| `/**/` | Empty block comment |
| `1_000_000` | Integer one million |
| `0xFF`, `0b1111_1111` | Integer 255 |
| `1_500ms` | Duration of one and a half seconds |
| `"\u{20AC}"` | String of one character, U+20AC |
| `rows[0](x)` | An index, then a call of what it selects |

Accepted illustration, text block:

```hgl
let usage = """
    Usage: run [options]
      -v  verbose
    """
```

`usage` is `Usage: run [options]`, a line feed, then `  -v  verbose`. Four
columns of indentation are removed and no line feed ends the value.

Accepted illustration, lines that continue:

```hgl
struct Quote {
    bid: f64
    ask: f64
}

fn spread(quote: Quote) -> f64
    => quote.ask - quote.bid

const fn larger<T>(a: T, b: T) -> T
    requires T in {i64, f64}
{
    if a < b { b } else { a }
}

fn low(quote: Quote, margin: f64) -> f64 {
    let sum = quote
        .bid
        + quote.ask
    let half = sum /
        2.0
    let reduced = half
        - margin
    let lowest =
        (reduced)
    return \
        lowest
}
```

`spread` is one declaration: `=>` cannot begin one. The `{` on the line
after `larger`'s `requires` opens its body: the declaration cannot end
before it. In `low`, `.bid` and
`+ quote.ask` continue `let sum`, and `- margin` continues `let reduced`.
`2.0` completes `let half` and `(reduced)` completes `let lowest`: neither
first line can end. After a line that can end, `(reduced)` would begin a
statement of its own. Had the line after `let half = sum /` been `-2.0`, its
`-` would be the prefix operator: the line before has no operand to its
right. The `\` joins `result` to `return`: without it `return` would end
there, and `result` would begin a statement of its own.

Deliberate rejections: `12abc`, `1.5x`, `1e`, `1_`, `1h_`, `0x`, `0b102`,
and `@09:30:00.1234567` (LEX-18);
`1__000` (LEX-22); `0xFFFF_FFFF_FFFF_FFFF` (LEX-23);
`"\u{D800}"` (LEX-24); `"""text"""` on one line, a text-block line holding
`"""` after other text, a text-block line indented less than its closing
delimiter, a text-block line ending in `\`, and a text block the file ends
inside (LEX-25); `@[]` and `@[Europe/]` (LEX-12);
`@2026-09-03T09:30+24:00` (LEX-19); `1e400` (LEX-20);
`xs: list<i64>= value` (LEX-17); a form feed between tokens (LEX-16);
a blank line between `let half = sum /` and `2.0`, and one between
`larger`'s `requires` and its `{` (LEX-5); `\` followed on
its line by a comment or by any token (LEX-26); `f (x)`, `x [i]`,
`fn f <T>(x: T)`, `list <i64>`, and `...T {2}` (LEX-27).
Conformance is planned.

Deliberate rejection, parse phase: an unclosed string (LEX-2,
`string.unclosed`). The ASCII source is the two lines below, with one line
break between them in each of LEX-15's forms. Ranges are zero-based,
half-open byte ranges.

```text
"a\
x
```

| Line break | Unclosed string | Newline | Identifier `x` |
| --- | --- | --- | --- |
| LF | `[0,3)` | `[3,4)` | `[4,5)` |
| CR | `[0,3)` | `[3,4)` | `[4,5)` |
| CRLF | `[0,3)` | `[3,5)` | `[5,6)` |

Conformance is planned.

## Core boundary

Tokenization requires no running graph. Calendar domains and provider-backed
construction use the [value contracts](types-and-values.md) and core services.
