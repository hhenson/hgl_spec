# Expressions and bindings

Status: agreed expression/binding baseline. EXPR-16, a range, and EXPR-17,
a list made by a loop, are agreed. EXPR-18, a compound assignment, is
agreed. EXPR-19, a symbol as the call of its identity, and EXPR-20, the
Boolean forms and their chains, are agreed. EXPR-21, `x in c`, is agreed.
EXPR-34, `x is S` and `x as S`, is agreed. EXPR-35, a slice, `x[a:b:c]`,
is agreed.
EXPR-33, a set and a dictionary written with connections as the calls of
`make_set_` and `make_dict_`, is agreed.
EXPR-22, the code of a set's duplicate member, is proposed. EXPR-23,
EXPR-24 and EXPR-32, of a compound assignment on `out`, are proposed:
EXPR-23 that a place with no endpoint of its own rejects, EXPR-24 how
the place is read, and EXPR-32 that an output of arrivals alone
rejects. EXPR-25 to EXPR-28 and EXPR-30 to EXPR-31, the sparse-field
rules of structural delta construction, are proposed: EXPR-25 their
syntax, EXPR-26 what a key may be, EXPR-27 the shape entries keep,
EXPR-28 key, member and position types and a key or a member given
twice, EXPR-30 the order of construction and evaluation, and EXPR-31
that values stay independent.

## Grammar

```ebnf
expression = or_expr ;
or_expr = and_expr, { "||", [ operator_configuration ], and_expr } ;
and_expr = equality_expr, { "&&", [ operator_configuration ], equality_expr } ;
equality_expr = comparison_expr,
                { ( "==" | "!=" ), [ operator_configuration ], comparison_expr } ;
comparison_expr = additive_expr,
                  { ( "<" | "<=" | ">" | ">=" | "<=>" | "in" ),
                    [ operator_configuration ], additive_expr
                  | ( "is" | "as" ), type
                  | "has", required_fields } ;
additive_expr = multiplicative_expr,
                { ( "+" | "-" ), [ operator_configuration ], multiplicative_expr } ;
multiplicative_expr = unary_expr,
                      { ( "*" | "/" | "//" | "%" ),
                        [ operator_configuration ], unary_expr } ;
unary_expr = ( "-" | "!" ), [ operator_configuration ], unary_expr | postfix_expr ;
operator_configuration = "{", configuration_argument,
                         { ",", configuration_argument }, [ "," ], "}" ;
configuration_argument = member_name, ":", expression ;
postfix_expr = primary_expr, { call_suffix | index_suffix | member_suffix } ;
call_suffix = [ operator_configuration ], "(", [ arguments ], ")" ;
index_suffix = "[", ( expression | slice ), "]" ;
slice = [ expression ], ":", [ expression ], [ ":", [ expression ] ]
      | [ expression ], "::", [ expression ] ;
member_suffix = ".", member_name ;
primary_expr = literal | IDENTIFIER | qualified_name | implied_member
             | "(", expression, ")" | tuple_literal | sequence_literal
             | set_literal | keyed_literal | struct_literal
             | typed_constructor | delta_constructor | error_constructor | type_of
             | pack_loop
             | function_reference | interface_reference | function_expr
             | if_expression
             | eval_expression | run_expression | block ;
arguments = argument, { ",", argument }, [ "," ] ;
argument = [ member_name, ":" ], expression | "...", expression ;
tuple_literal = "(", [ expression, ",", [ expression, { ",", expression }, [ "," ] ] ], ")" ;
set_literal = "{", ( "," | expression, ",", [ expression, { ",", expression }, [ "," ] ] ), "}" ;
keyed_literal = "{", ( ":" | keyed_entry, { ",", keyed_entry }, [ "," ] ), "}" ;
keyed_entry = ( expression | member_name ), ":", expression ;
struct_literal = "{", struct_entry, { ",", struct_entry }, [ "," ], "}" ;
struct_entry = field_entry | "...", expression | entry_loop ;
field_entry = field_name, ":", expression ;
entry_loop = "for", IDENTIFIER, "in", expression, entry_branch ;
entry_branch = "{", [ pass_entry, { ",", pass_entry }, [ "," ] ], "}" ;
pass_entry = field_entry | entry_choice ;
entry_choice = "if", expression, entry_branch,
               [ "else", ( entry_branch | entry_choice ) ] ;
sequence_literal = "[", [ sequence_entries | loop_entries ], "]" ;
loop_entries = "for", iteration_pattern, "in", iterable, ":", expression ;
pack_loop = "{", "for", IDENTIFIER, "in", iterable, ":", expression, "}" ;
iterable = range | expression ;
range = additive_expr, "..<", additive_expr ;
sequence_entries = sequence_values | sequence_pairs ;
sequence_values = sequence_item, { ",", sequence_item }, [ "," ] ;
sequence_pairs = sequence_pair, { ",", sequence_pair }, [ "," ] ;
sequence_pair = sequence_item, ":", sequence_item ;
sequence_item = expression | "_" ;
typed_constructor = ( IDENTIFIER | qualified_name ), generic_arguments,
                    [ operator_configuration ], "(", [ arguments ], ")" ;
function_reference = ( IDENTIFIER | qualified_name ), generic_arguments ;
type_of = "type", "(", expression, ")" ;
implied_member = ".", member_name ;
local_decl = ( "let" | "var" ), IDENTIFIER, [ ":", type ], "=", expression
           | "var", IDENTIFIER, ":", type ;
assignment = place, ( "=" | compound_operator, [ operator_configuration ] ),
             expression ;
place = IDENTIFIER, { "[", expression, "]" | member_suffix } ;
compound_operator = "+=" | "-=" | "*=" | "/=" | "//=" | "%=" ;
const_expression = expression ;
```

Block/control/function/eval forms are defined in their owning chapters.
`required_fields` is the [generic chapter's](generics-and-operators.md), and
`T has S` is GEN-59's.
`iteration_pattern` is the [control-flow chapter's](control-flow-and-sources.md),
and `error_constructor` is the [errors chapter's](errors-and-diagnostics.md).
The sequence grammar admits contextual forms; semantic rules restrict their use.
`const(name)` uses ordinary call syntax and lookup, as specified by FN-5.
GEN-14 resolves generic construction versus comparison using declaration lookup.
EXPR-35 says whether `a::b` in brackets is a `qualified_name` or a slice.
`field_name` is the [types chapter's](types-and-values.md). TYPE-28 says when
braces are a `struct_literal`; one that holds only `field_entry`s is TYPE-5a's.
`typed_constructor` is also the form of a call that supplies generic arguments
(GEN-8). `interface_reference` is the
[services chapter's](services-and-adaptors.md), and is written only as an
argument for a parameter that takes a function (SVC-3a).

## Rules

- **EXPR-1.** The grammar gives precedence from low `||` to high postfix forms.
  Repeated binary forms associate left, but for a chain of `&&` or of `||`
  (EXPR-20); unary forms associate right. A chained
  comparison is not implicit mathematical conjunction. Parentheses select
  grouping; every nonempty tuple literal has a comma. Newline constraints follow source-text rules.
- **EXPR-2.** Evaluate ordinary call/constructor arguments once in written
  order. Positional arguments precede named ones; reject duplicates, unknown
  names, missing required arguments, and wrong types. Named arguments use
  the selected public callable's parameter names; a named argument may
  also give a generic value parameter of the callee (GEN-8), and a call of
  an operator an option its candidates declare (GEN-6). Positional arguments
  fill the parameters from the first and stop where they stop; named
  arguments come in any order, and a parameter that may be omitted may be
  left out. A parameter that may be omitted, one with a default or a type
  written `T?` that is no `var` parameter, follows every parameter that may
  not (UNIT-8). A struct's
  constructor takes named arguments only (TYPE-5). An enum's takes one
  argument, by position (TYPE-7). An argument of a `var` parameter is a
  place, which the call assigns (FN-15).
  The parts of any other expression are evaluated so too, each once, in
  written order, and before the operation that takes them: the entries of a
  tuple, a list, a set or a dictionary, a key before its value; what an index
  is read from before the index; and the bounds of a range. A form whose rule
  gives another order keeps it, as `&&` and `||` (EXPR-6), an assignment
  (GEN-20) and a compound one (EXPR-18) do. Of two operations that would
  fail, the first in this order is the one that fails (ERR-17).

  Codes, each with its primary location:

  - `argument.order`: an argument with no name after a named one; the
    argument.
  - `argument.unexpected`: a positional argument that no parameter is left to
    take, any given to a struct's constructor (TYPE-5), or a second given to
    an enum's (TYPE-7); the argument.
  - `argument.unknown`: a named argument that names no parameter or field; the
    name.
  - `argument.duplicate`: a parameter or a field given twice; the later name.
  - `argument.missing`: a parameter or a field that may not be left out and is
    given nothing (TYPE-5); the callee's name. For a struct written in braces
    with no name, TYPE-33 proposes the location.

- **EXPR-3.** Initialization fixes a binding's value/connection category and
  type; an annotation checks that category rather than changing it. `let` is
  immutable, and so is a parameter that is not `var` (FN-15); `var` may be
  assigned within the same category/type. An uninitialized
  typed var supplies no value or connection; reaching assignments must resolve
  consistently and every path reaching a read must assign it. In a value
  function, one whose type is written `T?` is null instead, and is assigned
  from its declaration (CTRL-11). An inner
  declaration remains local. A compound assignment reads its existing target.
  An assignment may name a place inside a value, at any depth: a field,
  `point.x = 1`, or an element, `row[0] = 1`, `book["a"] = 1`. Such
  an assignment binds `setattr_` or `setitem_` (GEN-20). The place's
  root is a `var`, a `var` parameter, a `state`, a `cache`, or, in a
  `when`, `out` (TIME-7). A `let`, any other parameter, and an iteration
  binding are read-only all the way down. The value is of the field's type;
  of a list's element type, under an `i64` index; of a dictionary's value
  type, under a key of its key type; or of a tuple's position, under a
  constant index. In a `when`, an assignment with `=` to a temporal child
  endpoint in `out` (TIME-9, GEN-20b) takes what TIME-7d gives for that
  child's temporal type, a complete value or its delta:
  `out.quote = delta_value(q)` publishes `q`'s delta to `out.quote`. A place
  inside an `atomic` or assigned through a program's ordinary-value
  candidate (GEN-20e) is no child endpoint and takes an ordinary value
  alone. A key
  the dictionary has not is added; given to a `var`
  parameter in value code, the entry of such a key fails the call
  instead (FN-15). An
  index is EXPR-7's, and one below zero counts from the end: an
  assignment grows no ordinary list, and
  GEN-21 says what one into a connection does. An option of `setitem_`, which its call by name gives, makes
  the assignment write nothing when the write would otherwise fail
  (GEN-20).
  A set has no place to assign, and an element of a `str` or of a
  `bytes` is read and never assigned (GEN-20b). A compound assignment reads the place,
  `total.count += 1`, after its right operand is evaluated, and binds as
  EXPR-18 says. `+=` on a `var` of type `str` or `bytes` appends to it
  in place (TYPE-1).
  The assignment of a served interface's output in an adaptor's body,
  `ticks = x`, is none of this rule's: its name is no binding and no
  place, and SVC-10 gives it.

  Codes, each with its primary location:

  - `binding.unassigned`: a `var` read on a path that gives it no value; the
    read.
  - `binding.immutable`: an assignment to what is read-only, or one given to a
    `var` parameter, a temporal input given to a `var` endpoint parameter and
    a read-only list of a fixed size given to a `list<T>` among them (FN-15,
    FN-15a); the target. Read-only are a `let`, a parameter that is
    not `var`, an iteration binding, and a field or an element of one; a date
    or clock property (TYPE-2); `is_contiguous` of a `bytes` (TYPE-24); an
    element of a `str`, of a `bytes` or, in composition, of a window
    (GEN-20b); a property of a capability (TIME-8), of a native type
    (NATIVE-6) or of a delta (TYPE-16); a field of an `error` (ERR-4);
    `.value` or `.error` of a result or a capture, and a member or an index
    read through a result (GEN-20, GEN-20g); a part of `out` of a `ref`
    result, `out.bid = x` (FN-16); and, in a `when`, a value that a window in
    `out` holds, at any depth and with any assignment operator (TYPE-11,
    GEN-20b).

- **EXPR-4.** Ordinary values and temporal connections remain distinct. A graph
  binding denotes a connection without reading a payload. Reassigning a graph
  var changes the described connection; it creates neither mutable per-tick
  scalar storage nor feedback. Earlier aliases/consumers keep their original
  connection. Scalar/connection reassignment across categories rejects.
  Persistent runtime history uses state/cache.

  Codes, each with its primary location:

  - `binding.category`: an assignment of a connection to a `var` that holds an
    ordinary value, or the reverse; the value.

- **EXPR-5.** An expected type contextualizes literals, constructors, a
  child of a type with children read where that is checked when it runs
  (ERR-14), and
  a result (ERR-5, ERR-15), but
  cannot erase structural/atomic boundaries or nominal identity. An integer
  literal is an `f64` where one is expected: `let x: f64 = 1` binds `1.0`
  (UNIT-13). A value that
  has a type is not converted by its place: an `i64` binding where an `f64`
  is expected rejects, and its conversion is written with core's
  `convert<T>(value)`. Two ordinary values are the exception, read by
  the place and not converted: a `result<T, error>`, a call's or a binding's, takes its
  form from the place (ERR-15), as a `result<T, E>` of another E does
  where its T is expected in a function that gives a `result<U, E>`
  (ERR-5); and a `T?` where a T is expected is read (ERR-12). A
  connection is not read by its place, which takes it as ERR-15's table
  says or rejects. A const
  expression
  uses the same syntax with required-constant semantic restrictions; it
  cannot inspect temporal values. An argument that takes its type from
  its place is judged once for each candidate that may take it (GEN-5),
  and where such arguments are nested in one statement, as in
  `wrap([wrap([wrap([1])])])` for a `wrap` with a candidate for a
  `list<i64>` and one for a `list<f64>`, what is judged grows with each
  level. An implementation has a bound on what it judges so for one
  statement, and rejects a statement that passes it, with the code
  `reading.limit`, at the statement, whatever the statements before it
  are. Written as smaller statements, each `let` its own, it is judged.
  A node's `state` or `cache` declaration is a statement here. The bound
  holds too of the expressions of one declaration that no statement
  holds: a body written as one expression after `=>`, a constant's
  initializer, the default of a parameter or of a field. A declaration
  whose expressions pass it rejects with the same code at its name, the
  function's for a body or a parameter's default and the struct's for a
  field's default: `const fn deep() -> i64 => wrap([wrap([wrap([1])])])`,
  nested far enough, at `deep`.

  Codes, each with its primary location:

  - `type.mismatch`: a value that is not of the type its place expects, where
    no rule admits it there; the value. The place is an annotation, a `var`, a
    result, an operand, an element or an argument. Admitted are a T where a
    `T?` is expected (TYPE-14), a `T?` that the place reads (ERR-12), a result
    whose form the place takes (ERR-5, ERR-15), a connection that ERR-15's
    table does not reject, and what another rule says fits a type that is not
    its own. Among the cases of the code are these. A
    connection that ERR-15's table rejects, its T not nullable, where no
    operator's candidates are selected among (GEN-5); a `result<T, error>`
    given to a `result<T, error>?` is taken whole and is no such one. A `null`
    where the type has no `?` (TYPE-14), but as the default of a `signal`
    input (TYPE-12, UNIT-8) and as the argument of an optional one, which is
    omission (UNIT-8). A `return` that does not fit its function (FN-7), a
    value among them where a `ref` result takes an endpoint (FN-16). A list of
    another length than the size expected (TYPE-10). A list, a set or a
    dictionary written out where another of the three is expected (EXPR-9). In
    a trace given to a parameter or a pack entry of `signal`, a cell that is
    not `true` or `_`, and such a trace itself where it is not written out
    (TST-5). A `for` or a loop form with the wrong number of names, or whose
    value after `in` is of no iterable type (CTRL-12, EXPR-16, EXPR-17). A
    test `x is S` or a cast `x as S` that can never hold (EXPR-34). A value
    required, a test or a cast of a node's endpoint whose type has a plain
    abstract struct in it (TIME-9a), and a cell written as a value, `null`
    aside, where a result of such a type is expected (TST-5).

- **EXPR-6.** In value/runtime contexts, Boolean connectives short-circuit left
  to right, a link and a chain alike. A link that carries a configuration
  does not: it evaluates both its operands (EXPR-20). The operands of
  `&&`, `||`, and `!` are bools.
  A valid or tag guard must precede the protected payload read; a nullable
  one is read as ERR-12 says.
  Composition forms describe dependencies and select core identities; they do
  not read current payloads or inherit scalar execution order as topology.
- **EXPR-7.** Structural projection selects a child connection. Atomic
  projection computes from a whole payload. A date or clock property
  (TYPE-2) is such a projection, and so are `is_contiguous` of a `bytes`
  (TYPE-24) and an element of a `str`, a `bytes` or a window, none of
  which has a child. A read of `trade.month` on a `date`
  connection lifts the value candidate (GEN-19a, FN-6). It selects no
  child. It ticks each time the date ticks, even twice with the same
  month. Temporal dictionary key selection,
  and a list's by an index that is a connection (GEN-21),
  may give a reference, a designation of the selected child (TIME-10);
  strict/safe ordinary dictionary reads follow
  [lookup rules](errors-and-diagnostics.md). A structural projection of a
  `ref` parameter selects its child and reads no payload, whatever the
  member's name; an atomic projection of one, `quote.bid` of
  `ref quote: atomic<Quote>`, reads its payload and rejects (FN-16).
  Brackets read, by an `i64` index, an element of each type whose
  elements stand in an order: a list, a tuple, a `str`, a `bytes` and a
  window. Of a dictionary they read the value it has for a key. Of an
  `atomic` collection or tuple too, an entry or a position has the type
  that it holds: of an `atomic<dict<str, Leg>>` it is a `Leg`. A field
  differs. Read in composition, a field of an `atomic` struct is an
  `atomic` of the type it declares: `what.lead`, declared `lead: Leg`, is
  an `atomic<Leg>`, and a field of an `f64` is an `f64` (TYPE-9). A field
  whose declared type is no ordinary value type (TYPE-12), since an
  `atomic` stands in it, already has that type: `what.legs`, declared
  `legs: dict<str, atomic<Leg>>`, is that dictionary, whose entries are
  children. Where such a field is optional and is null in the value, the
  read holds that null, as a connection of a `V?` does (TYPE-9): of
  `spare: atomic<Leg>?`, `what.spare == null` is then true, and of a
  `dict<str, atomic<Leg>>?` no child is valid. With a `:` in them, brackets
  take a slice (EXPR-35). An
  element of a `str` is a `str` of one character, a Unicode scalar
  value, and one of a `bytes` is its octet, an `i64` from 0 to 255. A
  window's elements are those of its list, oldest first (TYPE-11).
  An index, read or assigned (EXPR-3), counts from 0, and one below zero
  counts from the end: of n > 0 elements, `row[-1]` is the last and
  `row[-n]` the first. A dictionary has no end to count from: `d[-1]`
  reads the key -1. An index outside an ordinary list, a `str` or a
  `bytes`, at or past n or
  below -n, fails as the program runs, at the read or the write of the
  element, with code
  `value.index_out_of_range`; in an assignment, `setitem_`'s option under
  which a failing write writes nothing instead (GEN-20c) leaves the row
  as it was. The index expression is evaluated in written order
  (EXPR-2), and the element of a place given to a `var` parameter is
  read when FN-15 says: once every argument of the call is evaluated. A constant index outside a `list<T, N>` or
  the payload of an `atomic<list<T, N>>` does not run: it rejects where
  it is compiled (GEN-33, proposed: `list.index`), whatever option the
  call gives and whether or not it is reached as the program runs; a
  branch that a constant `if` does not compose is not checked (CTRL-16).
  One outside a `str` or a `bytes`, whose type says no length, fails as
  any other index does.
  A constant index computed from a `zoned_datetime` written without an
  offset is not known when compiling: outside the list, it fails as the
  program runs (LEX-12).
  Where the index is a connection, GEN-21b says where the read fails. A tuple's
  index is a compile-time constant, since each position has a type of its
  own: `pair[-1]` has the last one's. One outside the tuple, as every
  index of `()` is, rejects (`tuple.index`).

  Codes, each with its primary location:

  - `member.unknown`: a name that the type read or assigned does not have: no
    field of a struct or of an `error`, no date or clock property (TYPE-2), no
    property of a `bytes` (TYPE-24), of a native type (NATIVE-6) or of a delta
    that is a type of its own (TYPE-16c), and no member of an enum, the
    constant number or name that an enum is constructed from among them
    (TYPE-7); a constant name in `removed` of a struct's delta (TYPE-16) or a
    part of a key (TYPE-25) that is no field of the struct; and a member, by
    the dot or by a written call with a constant name, of a language type that
    has none, where no candidate of `getattr_` or `setattr_` takes it (GEN-19,
    GEN-19b, GEN-20); the name or the constant.
  - `tuple.index`: an index of a tuple that is no compile-time constant
    (LEX-12), or is outside the tuple, counted from either end; the index. A
    connection given as one is `connection.as_constant` (FN-3).
  - `value.index_out_of_range`: also an index outside a window's values. In a
    graph, of a structural list that grows, only a write before its first
    position has this code: a write past its end extends it, and a read
    outside it is not valid. A write into an atomic list is of its ordinary
    payload and fails outside it (GEN-21). No write under the option of
    `setitem_` that makes a failing write nothing has this code, into an
    atomic list among them (GEN-20c). A write that TYPE-16 fails for a
    position of a list's delta or of a tuple's `removed` fails so where the
    delta is published: a position made as the program runs that is below zero
    or outside a fixed list or a tuple, and, where the compiler rejects none
    (`delta.index_bounds`), an `updated` position, constant or not, at or past
    the size that a `size_modified` of the same delta gives.

- **EXPR-8.** Ordinary tuples may contain runtime payload expressions.
  `()` is the empty tuple of type `tuple<>`, `(a,)` is a singleton tuple,
  and `(a)` groups an expression. A call `f(())` supplies one empty tuple;
  `f()` supplies zero arguments. A value function returning `()` produces one tuple value.
  Harness
  `_` and timed cells exist only in test traces; outside them a sequence is
  ordinary data and a placeholder is not a value. In composition a
  tuple written with an entry that is a connection is a connection of
  its tuple, by the rule of a struct's constructor so given (TYPE-5):
  each position is what its entry gives, a connection or the constant an
  ordinary value is (FN-3), no node is made, and where an `atomic` of
  the tuple is expected it rejects (`type.mismatch`, EXPR-5). With
  `bid` and `ask` connections of `f64`, `(bid, ask)` is a connection of
  `tuple<f64, f64>`, and `(bid, ask)[1]` is `ask` (EXPR-7). Its type is
  the tuple of the types its entries carry. Where its place expects a
  `tuple<...>`, each entry is taken as its position's type, as a field
  takes what it is given, and rejects where a field would
  (TYPE-5, EXPR-5): in `let t: tuple<f64?, f64> = (bid, ask)` the first
  position is `bid` as an `f64?`, and its delta is a `delta<f64?>`
  (TYPE-16). An entry that is a connection of `signal` or of `signal?`
  rejects: a signal is part of no other type (TYPE-12). Where the entry
  would be its position's type it rejects with `signal.position`, in an
  instance of a generic declaration that binds the entry's type to one
  too (GEN-7, I11). Where the place expects another type of that
  position, it rejects as a value of another type does
  (`type.mismatch`). A tuple with no entry that is a connection is an
  ordinary value there, as anywhere.

  Codes, each with its primary location:

  - `trace.placeholder`: a `_` outside a trace of a test; the `_`.
  - `signal.position`: the entry. TYPE-12 has the code's other places.

- **EXPR-9.** Brackets write a list, and braces a set or a dictionary.
  What is written says which of the three it is, and no place makes one
  of another: a set or a dictionary is written in braces also where one
  is expected.

  `[a, b]`, `[a]` and `[]` are lists. `{a, b}` and `{a,}` are sets, and
  `{,}` is the empty set. `{a: b}` is a dictionary, and `{:}` the empty
  one. `{}` and `{a}` are blocks (CTRL-10). Where the expected type
  determines a concrete struct schema, `{field: value}` constructs that
  struct (TYPE-5), and so do braces with `...x` or a loop that gives
  fields (TYPE-28). In a dictionary literal, both sides of each colon are
  expressions.

  Entries are either all values or all colon-separated pairs; mixing
  these forms is a source error. In brackets a pair is a tuple:
  `[a: b, c: d]` is shorthand for the list `[(a, b), (c, d)]` and follows
  the same typing rules. Each entry contributes one tuple in written
  order, including entries whose first elements compare equal.

  A trace is written in brackets too, as the list of its cells (TST-5)
  or, timed, of its (time, value) pairs (TST-7). What a cell holds is
  written as anywhere else: a set or a dictionary stands in braces, and
  so does a delta's property that is one (TYPE-16c). A trace of a
  `set<i64>` is `[{1, 2}, delta<set<i64>>(added: {3,})]`.

  A literal rejects where its place expects another of the three
  (`type.mismatch`), an empty one too: `let s: set<i64> = [8, 13]`,
  `let s: set<i64> = []`, `let d: dict<str, i64> = ["a": 1]` and
  `let xs: list<i64> = {8, 13}`. So does `[8, 13]` given to a parameter
  or a field `values: set<T>`, whether or not `T` is bound. A candidate
  of an operator that has such a parameter does not fit (GEN-5, A5). A
  type variable that nothing has resolved, `values: C`, and an `any`
  take each literal as what it is.

  The expected type and the use site constrain element types, keys,
  ordering, uniqueness, and placeholder admission. `_` is not an ordinary
  value and remains restricted by EXPR-8 and the trace profile.

  The entries say what the type variables of a parameter or a field are
  (GEN-2): `{8, 13}` given to `values: set<T>` makes `T` an `i64`, and
  `{"a": 1}` given to `values: dict<K, V>` makes `K` a `str` and `V` an
  `i64`. Entries that give no type say nothing of them, and an empty
  literal has no entry. Its types come from its place, as in
  `let xs: list<tuple<str, i64>> = []`, `let members: set<i64> = {,}` and
  `let prices: dict<str, f64> = {:}`, or from another argument (GEN-2),
  as in `set_then({,}, 0)`, for
  `const fn set_then<T>(values: set<T>, fallback: T)`. Where nothing
  gives them, a function's call or a constructor rejects as with no
  expected type (`sequence.context_type`), and an operator's candidate
  does not fit (GEN-5, A5).

  With no expected type, the entries of a list have one type:
  `[1, 2.5]` is a `list<f64>`, its integer literal an `f64` (EXPR-5),
  and `[1, null]` a `list<i64?>`. So have a set's entries, a dictionary's
  keys and its values. Entries of two types reject, and so do entries
  that give no type: `[]`, `[null]`.

  Two keys of a dictionary that are the same constant (UNIT-13), or
  constants of one key (TYPE-25), reject: `{"a": 1, "a": 2}`
  (`dict.duplicate_key`). Where the compiler does not see that two keys
  are one, the value written last for a key is the one held:
  `{k: 1, "a": 2}`, for a parameter `k` that is `"a"`, holds 2 under
  `"a"`. Two entries of a set that are the same constant (UNIT-13)
  reject too, as what a slip of the hand writes: `{1, 2, 1}` (EXPR-22,
  proposed: `set.duplicate_member`); an entry read from a local or a
  parameter is never one, whatever its type, a `Type` included
  (TYPE-18). Where the compiler does not see that two are one, the set
  holds the member once.

  In composition a list written out with an entry that is a connection,
  `[bid, ask]`, is a connection of `list<T, N>`, N the number of its
  entries, by the rule of a struct's constructor so given (TYPE-5), as a
  loop whose count is known when compiling is (EXPR-17): each entry is
  the connection
  given, an entry that is an ordinary value being the constant it is
  wherever a connection is expected (FN-3), and no node is made. T is
  the one type the entries carry, or the element type its place
  expects, which each entry is then taken as, as a tuple's entry is
  taken as its position's (EXPR-8). An entry that is a connection of
  `signal` or of `signal?` rejects as a tuple's does: `[tick, tick]`
  (`signal.position`).
  In composition a set written out with an entry that is a connection,
  `{bid, ask}`, is the call of core's `make_set_` (EXPR-33). Core's
  candidate is lifted, as a value helper's call is (FN-6): its connections are the node's inputs,
  its ordinary entries configuration. Each evaluation, admitted as FN-11
  says, writes the set of the entries' values whole. Two entries of one
  value, or of one key (TYPE-25), are one member. The set is published as
  its change from what the node holds (TIME-7): an evaluation whose entries
  make the set already held is no tick. A dictionary written out with a key
  that is a connection, `{name: bid}`, is the call of core's
  `make_dict_` (EXPR-33), lifted the same way, and writes the
  dictionary whole when a key or a value ticks. A dictionary written out
  whose keys are all ordinary values, with a value that is a connection,
  is a connection of its dictionary by the rule of a struct's constructor
  so given (TYPE-5): no node is made. Its keys are constants,
  `{"bid": bid, "ask": ask}`, or values evaluated where the graph is
  built, as an all-scalar call is (FN-3), `{feed_name(): bid}`. Each key
  is present from when the graph starts, and its child is the connection
  given, valid and ticking as it does, or the constant an ordinary value
  is (FN-3). In either dictionary two keys of one value hold the value
  written last, as above. Each value is taken as the value type its
  place expects, as a list's entry is. Where an `atomic` of the
  structural dictionary is expected it rejects (`type.mismatch`,
  EXPR-5). In each of these an entry, a key or a value that is a
  connection of `signal` or of `signal?` rejects as a list's entry does:
  `{tick, tick}`, `{"a": tick}` (`signal.position`). A set or a
  dictionary with no entry that is a connection is an ordinary value
  there, as anywhere.

  Codes, each with its primary location:

  - `sequence.context_type`: a list, a set or a dictionary written out whose
    entries give no type, `[]`, `{,}` and `{:}` among them, where none is
    expected, a part of an argument that decides no generic parameter among
    them (GEN-2b); the literal.
  - `dict.duplicate_key`: the later key.

- **EXPR-10.** A symbol operator may carry named configuration immediately
  after its token: `a /{zero: .ieee} b`. The brace is the next token; spaces
  may stand between. Bind these arguments to the same core identity as the
  named arguments of a call of it: to the operator's parameters and the
  options its candidates declare (GEN-6), with their roles, defaults,
  and ordinary argument checks. An entry finds what it names as a named
  argument does (GEN-8): the candidate's generic value parameter of that
  name, or else its parameter of that name. Configuration changes neither
  precedence nor associativity and creates no ambient policy. A link of `&&`
  or `||` that has one joins no chain, though, and evaluates both its
  operands (EXPR-20). A named-entry
  brace in this position is configuration. Parentheses put a keyed literal
  in the right operand, as in `p == ({x: 3})` when the operand type is known.
  `{}` there is
  configuration only when an operand follows it on its line; otherwise it is
  the operand's empty block. Reject empty configuration, duplicate
  options, incompatible types, and an option that no candidate for the
  operands declares. Intrinsic harness and constraint forms retain their own
  rules.
  A call of a named operator carries the same configuration after its
  name, or after the generic arguments written with it (GEN-14), before
  its arguments: `ratio{zero: .error}(a, b)` is
  `ratio(a, b, zero: .error)`. The brace follows as a symbol's does, the
  next token with spaces between or none, and the `(` directly follows
  the `}` (LEX-27): `ratio {zero: .error}(a, b)` is that call, and
  `ratio{zero: .error} (a, b)` is none. It binds as a symbol's does, and the
  arguments in the parentheses are then the call's others. A function's
  call carries its configuration the same way. An entry names a
  configuration parameter of the callee (FN-18) before any other: only
  the configuration gives one. In the header of an `if`, `for`, `switch`,
  `when`, or `while` such a call stands in parentheses, since the first
  `{` there opens the body (CTRL-9).
- **EXPR-11.** `<=>` is full comparison at the comparison precedence tier.
  It returns core's `CmpResult`, an ordinary enum, rather than a bool; `==`,
  `!=`, `<`, `<=`, `>`, and `>=` return a bool. A program defines all seven
  for its type with a candidate of `compare_` alone (GEN-43), which can
  state that the type has no order (GEN-44). The core
  [numeric contract](https://github.com/hhenson/hgl_core/blob/main/spec/numeric-operators.md)
  defines outcomes, numeric policies, and their relationship to Boolean
  comparisons. Source checking and required-constant failures follow ERR-9;
  choosing an error-producing policy does not introduce exception syntax.
- **EXPR-12.** Resolve configuration that selects an expression's source
  result type during source checking. A runtime-varying selector cannot change
  that type. In particular, core division's `zero` policy selects f64 or
  `result<f64, error>` as defined by its numeric contract; it must be known
  before checking uses of the result. The operator's candidates state which
  values of the option each is for (GEN-6), and the value at the call
  selects among them. Such an option is a generic value parameter of its
  candidates, so the value a call gives it is a compile-time constant
  (GEN-8). An expected type cannot change that policy. Where the
  selected policy gives no candidate whose result can supply the
  requested type, the call rejects (GEN-5, ERR-15).
- **EXPR-13.** Evaluate a configured binary expression in written order:
  left operand, configuration entries in their written order, then right
  operand, each once. That holds of `&&` and `||` too, which skip no
  operand where they carry a configuration (EXPR-20). Unary configuration
  precedes its operand. Reject unsupported configuration under EXPR-10.
  An escaping error prevents later evaluation steps; an ordinary Err value
  follows its result contract. Lowering must preserve this order. A named call
  instead follows EXPR-2's written argument order, the entries of its
  configuration before the arguments in its parentheses: shared parameter
  binding does not imply identical effect order for differently written
  expressions. EXPR-18 gives the order of a compound assignment.
- **EXPR-14.** Where a value function, a value candidate of an operator
  among them, declares an option says what a graph may give it. One it
  declares as a configuration parameter, in its braces (FN-18), is
  configuration: in temporal composition it is bound when the graph is
  built, and a connection given to it rejects (`connection.as_constant`);
  in a value function or runtime hook it is evaluated for the current
  invocation. One it declares among its parameters, in its parentheses, is
  a parameter as any other: a connection given to it in composition is an
  input of the lifted call (FN-6). What the callee declares decides, in
  either spelling of the call (EXPR-10), and not where the call writes the
  entry. So configuration introduces no temporal input, and a value
  function admits one by declaring a parameter. A temporal function's
  configuration parameter is what it declares: a connection or, marked
  `const`, what is fixed when the graph is built (FN-18). EXPR-12 still
  requires result-type selectors to resolve during checking. Configuration
  grants no purity or phase exemption.
- **EXPR-15.** In a graph, an assignment into a place of a `var` that
  denotes a connection (EXPR-4) is copy on write. A field of a
  connection is no storage: `point.x = price` rebinds `point` to a new
  connection, which is `point` with its `x` from `price`. Nothing is
  changed in place: what read `point` before the assignment keeps the
  connection it had. The place, the type of its value, and a compound
  assignment are as EXPR-3 has them. A graph's `var` that holds an
  ordinary value, one fixed where the graph is built (FN-3), denotes no
  connection: an assignment into a place of it assigns in place, as in
  value code (GEN-20, EXPR-18).
- **EXPR-16.** `a..<b` is a range: the `i64` values from `a` up
  to and not including `b`, in order, and none where `b` is not more than
  `a`. It is written as what a `for` iterates, in a statement and in a
  loop form (EXPR-17, FN-19), binding one name per pass (two names over
  a range reject with `type.mismatch`, CTRL-12), and is no value of its
  own: nothing binds
  one, and no parameter takes one: a list of its values is made by a
  loop, `[for i in 0..<n: i]` (EXPR-17). Its bounds are `i64`, evaluated
  once, the start and then the end, before the first pass, as what any
  `for` iterates is (CTRL-17). In composition they are
  ordinary values, fixed when the graph is built, a local or a `const`
  parameter among them, and the loop is unrolled (CTRL-15). A bound that
  is a connection rejects (`connection.as_constant`, FN-3). In
  composition, where both bounds are compile-time constants (GEN-8c), the
  loop's name is a constant in each pass (CTRL-16) and the number of
  passes is known when the program is compiled (EXPR-17). Where one is
  not, the name is an ordinary value and the number is known only when
  the graph is built.
- **EXPR-17.** A list is made by a loop:
  `[for i in 0..<n: i * i]` has one entry for each pass—in order for a
  list or a range, while a list made from a set or a dictionary promises
  no order (CTRL-12)—the value of the expression after the `:` with the
  loop's name or names bound: one name over a list, set, or range,
  two names over a dictionary, and one or two over a struct, as `for`
  does (CTRL-12), with the wrong
  number of names rejecting with `type.mismatch`. In
  value code it is a `list<T>`, T the expression's type, or, where its
  place expects a `list<T, N>` and the number of passes is the constant N,
  that fixed-size list (EXPR-5). Over a struct it has one entry for each
  field, in the order a `for` takes them (CTRL-15), so the number of
  passes is the number of fields the struct's type gives, a constant. The
  expression is typed in each pass, the name being the constant it is
  there (CTRL-16), so `getattr_(quote, name)` has that pass's field's
  type. The entries have one type, as those of a sequence written out
  have (EXPR-9), and passes of two types reject (`type.mismatch`):
  `[for name in quote: name]` is a list of `str`. A struct with no fields
  gives no pass, so nothing types the entries: the form is as `[]` is, and
  takes its type from its place or rejects (`sequence.context_type`,
  EXPR-9). In composition
  the loop is unrolled: its iterable is a range (EXPR-16), a
  connection of a fixed-size list, a struct, whether an
  ordinary value or a connection, or an ordinary list, set,
  or dictionary as CTRL-15 iterates them, once for each element or entry
  present before the first pass (CTRL-17). Where the iterable is a
  connection, or an entry is one, each entry is a connection, an entry
  that is an ordinary value being the constant it is wherever a
  connection is expected (FN-3). The number of passes N is known when
  the program is compiled where the iterable is a range whose bounds are
  compile-time constants (GEN-8c); a list whose type is `list<V, N>`, a
  connection or an ordinary value (TYPE-10); a struct, whose type gives
  its fields (CTRL-15); or a list, set, or
  dictionary that is a compile-time constant (GEN-8c), a generic value
  parameter among them. It is known in the declaration or, where the
  iterable names a generic parameter, in the instance (GEN-7 I6), and
  the connected result is a connection of `list<T, N>`. Any other
  ordinary iterable has a count known only when the graph is built, among
  them a range with a bound that is no compile-time constant, a `const`
  parameter of `list<T>`, `set<T>`, or `dict<K, V>` and a call of a value
  function that gives one but is no compile-time constant (GEN-8c,
  condition 3). The connected result is
  a connection of `list<T>` with no size: the loop works, and a consumer
  that requires a fixed size when compiling (`list<T, N>`) rejects
  (`type.mismatch`). Where the iterable
  is an ordinary value—a range, list, set, dictionary, or struct—and the
  expression is an ordinary value in every pass, the result is the
  ordinary value the same entries written out are,
  `[for i in 2..<4: i]` as `[2, 3]` (keeping `list<T, N>` where its place
  expects one and the count is known when compiling, or `list<T>`
  otherwise): nothing in it changes while the program runs, and a `const`
  parameter takes it (FN-1). What it iterates
  is what a `for` statement iterates in that phase (CTRL-12, CTRL-15),
  evaluated once and held as a statement's is (CTRL-17).

  Accepted illustration, bounded declarations. The call is constant,
  so the graph has two passes even though `items` declares no size.
  Conformance planned.

  ```hgl
  const fn items() -> list<i64> => [1, 2]
  fn plus(x: i64) -> list<i64, 2> => [for n in items(): x + n]
  ```
- **EXPR-18.** A compound assignment binds a core identity of its own, as
  a symbol binds one (EXPR-19): the place on its left is given to that
  identity's first parameter, a `var` (FN-15), and the expression on its
  right to the second. The identities are `iadd_` for `+=`,
  `isub_` for `-=`, `imul_` for `*=`, `idiv_` for `/=`, `ifloordiv_` for
  `//=`, and `imod_` for `%=`, so `count += by` is `iadd_(count, by)`. The
  candidate selected says what the place holds afterwards; core owns the
  candidates of the language's own types. A place reached through a
  `T?`, `o.x += 1` for a `var o: P?`, is given as the T's is, and a null
  fails the statement with `value.null` (GEN-20g). FN-25 proposes how
  one that itself holds a `T?` is given, `o += 1` for a `var o: i64?`. It gives no result: a compound
  assignment is a statement. It may carry configuration after its token,
  `count //={zero: .fail} step`, bound as a symbol's is (EXPR-10).
  In composition, where the place is a connection (EXPR-4), a compound
  assignment selects no such candidate (FN-15, GEN-5b):
  `a += b` there is `a = a + b`, the rebinding EXPR-15 gives, and its
  configuration is that of `+`. Into a place in a connection,
  `next[k] += v`, the read and the write are GEN-21's. Where the place holds an ordinary value
  there, the candidate is selected as in value code (FN-15), so text
  built while the graph is built still grows in place (TYPE-1).
  Where the root of the place is `out`, in a `when` (TIME-7), the place is
  given as its endpoint, and selection continues among the candidates
  whose first parameter is a `var` `endpoint<T>` (FN-15, TIME-9). The
  statement's configuration is then that of the candidate T has for a
  `var`, and no option of the endpoint candidate's, which need declare
  none: the statement is admitted where the same compound assignment
  with the same configuration is on a `var` of T, and each option it
  gives or omits is given on to that candidate as there, a default
  included. An option that candidate does not declare, or one it
  requires and the statement omits, rejects as on the `var`
  (`operator.no_candidate`, GEN-6). So every
  candidate of a compound identity takes a `var` first, a place or an
  output, and the identity's declaration marks it (GEN-6). Elsewhere than
  in a `when` it rejects, as a write of `out` does (`out.lifecycle`,
  TIME-7), and so does one on `out` of a `ref` result, which takes a
  designation and no value (`binding.immutable`, FN-16). EXPR-23 and
  EXPR-32 each propose one more place that rejects there, and EXPR-24
  how the place is read.
  A compound assignment evaluates what its place names, an index among
  them, then its configuration entries in written order, then its right
  operand, each once, and then calls the candidate (EXPR-13), which reads
  the place: the candidate's `var` starts with what the place holds once
  the right operand is evaluated (FN-15). So `count += helper(count)` is
  `let a = helper(count)` and then `count += a`. For `var count = 1` and
  a `helper` that sets its `var` to 10 and gives 2, it leaves `count` 12. A brace after the token is
  read as one after a symbol is (EXPR-10): `point += ({x: 1.0})` puts a
  keyed literal on the right.

  Accepted illustration, a fragment; core's contract gives the candidates:

  ```hgl
  const fn tally(words: list<str>, step: i64) -> str {
      var count = 0
      var text = ""
      for word in words {
          count += 1                      # iadd_(count, 1)
          count //={zero: .fail} step     # ifloordiv_{zero: .fail}(count, step)
          text += word                    # in place (TYPE-1)
      }
      return text
  }

  fn running(price: f64) -> f64 {
      inject out
      when {
          if valid(out) { out += price }  # the candidate for a `var` endpoint
          else { out = price }
      }
  }

  fn doubled(price: f64) -> f64 {
      var total = price
      total += price                      # a connection: total = total + price
      return total
  }
  ```

  Deliberate source rejections, each where it is written: `fixed += 1`
  for `let fixed = 0` (`binding.immutable`); `out += price` in `stop`
  (`out.lifecycle`); `price += 1.0` in a hook, for a parameter `price`
  (`binding.immutable`). Conformance planned.

  Accepted illustration, a fragment: one payload type in a `var` and in
  an output, its candidate requiring `mode`.

  ```hgl
  enum Mode { fast, exact }
  struct Meter { total: f64 }

  impl const fn iadd_(var lhs: Meter, rhs: Meter, mode: Mode) {
      lhs.total = lhs.total + rhs.total
  }

  const fn summed(a: Meter, b: Meter) -> Meter {
      var total = a
      total +={mode: .fast} b             # iadd_{mode: .fast}(total, b)
      return total
  }

  fn metered(reading: Meter) -> Meter {
      inject out
      when all_valid(reading) {           # += reads each Meter whole (TIME-4)
          if all_valid(out) { out +={mode: .fast} reading }  # `.fast` to the same candidate
          else { out = reading }
      }
  }
  ```

  Deliberate source rejections, in `summed` and in `metered` alike
  (`operator.no_candidate`): `total += b` and `out += reading`, which
  omit `mode`; `total +={mode: .fast, scale: 2} b` and
  `out +={mode: .fast, scale: 2} reading`, as the candidate declares no
  `scale`. Conformance planned.
- **EXPR-19.** A symbol is the call of its identity, an operator of core
  (GEN-4), whatever binding of that name is in scope (UNIT-12). Its
  operands are read as that call's arguments are, the type its place
  expects is requested of the candidates (GEN-5), and its configuration
  gives the call's named arguments (EXPR-10): operator configuration uses
  the same identity. `n + 1` is core's `add_(n, 1)` wherever it stands.
  The rules of the written form hold for it, among them EXPR-13 for the
  order in which a configured symbol's operands and entries are
  evaluated, which is not a named call's, EXPR-10 for a keyed literal in
  parentheses as an operand, and LEX-7 for the literal under a unary
  minus. EXPR-20 has the Boolean forms.

  | Syntax | Identity |
  | --- | --- |
  | `+`, binary `-`, `*`, `/` | `add_`, `sub_`, `mul_`, `div_` |
  | `//`, `%`, unary `-` | `floordiv_`, `mod_`, `neg_` |
  | `==`, `!=`, `<`, `<=`, `>`, `>=` | `eq_`, `ne_`, `lt_`, `le_`, `gt_`, `ge_` |
  | `<=>` | `compare_`, the core full-comparison identity (EXPR-11) |
  | `x in c` | `in_` as EXPR-21 says |
  | `{a, b}`, a set written out with an entry that is a connection | `make_set_` as EXPR-33 says |
  | `{k: v}`, a dictionary written out with a key that is a connection | `make_dict_` as EXPR-33 says |
  | `+=`, `-=`, `*=`, `/=`, `//=`, `%=` | The compound identities of EXPR-18, each taking a `var` first |
  | `x[k]`, `x.name` | `getitem_`, `getattr_` as GEN-19 says |
  | `x[k] = v`, `x.name = v` | `setitem_`, `setattr_` as GEN-20 says |

  The core [numeric contract](https://github.com/hhenson/hgl_core/blob/main/spec/numeric-operators.md)
  owns default and configured numeric behavior, including full
  comparison. Harness comparison, null presence checks, `x is S` and
  `x as S` (EXPR-34), `T has S` (GEN-59), and constraint predicates have their own language rules;
  token shape alone does not make them extensible candidate calls.
- **EXPR-20.** Boolean forms `&&`, `||`, and `!` bind `and_`, `or_`, and
  `not_` respectively (EXPR-19). A chain of three or more operands joined by `&&` alone,
  with no parentheses among them, is one call of `all_` over its operands
  in order: `ready && open && live` is `all_(ready, open, live)`. One
  joined by `||` alone is one call of `any_`. This is the one exception
  to EXPR-1's left association. The candidate selected for the operands'
  types (GEN-5) takes the chain whole. `(ready && open) && live` is no
  chain: it is `and_` twice. A link that carries a configuration (EXPR-10)
  is a call of its own and joins no chain: `a &&{x: true} b && c` is
  `and_{x: true}(a, b)`, and then `and_` of that and `c`. Its left operand
  is all that `&&` joins before it, and with what follows it is one
  operand. So links without a configuration still make a chain beside it,
  where they join three or more: `a && b && c &&{x: true} d` is
  `and_{x: true}` of `all_(a, b, c)` and `d`, and
  `a &&{x: true} b && c && d` is `all_` of `and_{x: true}(a, b)`, `c` and
  `d`. The same holds of `||` with `any_`. Written as a symbol without a
  configuration, a link or a chain short-circuits where EXPR-6 says,
  unlike a call by name, which evaluates every argument (EXPR-2):
  `and_(a, b)` evaluates both. A link that carries a configuration
  evaluates both too, in value code as in a graph, in the order of
  EXPR-13: only the candidate says what its options make of the left
  operand. So such a link guards nothing, and neither does a call by
  name. What its left operand tests is not proved in its right one, and
  what either tests is proved neither where the link is true nor where it
  is false (ERR-3, ERR-12, EXPR-34, TIME-4). A guard is written with a
  plain `&&` or `||`, or with an `if`. The core
  [scalar operator contract](https://github.com/hhenson/hgl_core/blob/main/spec/scalar-operators.md)
  owns the default candidates of the five identities. The operands are
  bools (EXPR-6), so a candidate of `and_` or `or_` names no type of a
  program's, and only core can give a link an option (GEN-4d).

  Accepted illustration and deliberate rejections, a fragment as it would
  stand in core, with an option `flip` that is supposed here and that core
  need not have: the grouping, and such a link in value code. Declared
  outside core, its candidate rejects (GEN-4d). Conformance planned:

  ```hgl
  impl const fn and_{flip: bool}(lhs: bool, rhs: bool) -> bool {
      if flip { return !(lhs && rhs) }
      return lhs && rhs
  }

  fn first(a: bool, b: bool, c: bool) -> bool => a &&{flip: true} b && c

  fn last(a: bool, b: bool, c: bool) -> bool => a && b &&{flip: true} c

  fn both(a: bool, b: bool, c: bool) -> bool => a &&{flip: true} b &&{flip: true} c

  test configured_links {
      assert eval first(a: [true], b: [true, false, true], c: [true, _, false])
          == [false, true, false]
      assert eval last(a: [true, _, false], b: [true], c: [false, true])
          == [true, false, true]
      assert eval both(a: [true], b: [true, false, true], c: [true, _, false])
          == [true, false, true]
  }

  const fn linked(a: bool, d: i64) -> bool => a &&{flip: true} (10 // d > 1)

  const fn guarded(a: bool, d: i64) -> bool => d != 0 && (a &&{flip: true} (10 // d > 1))

  const fn above(r: result<i64, error>) -> bool => is_ok(r) && r.value > 1

  const fn unproved(r: result<i64, error>) -> bool {
      # expect-error(type, "result.required_variant")
      return is_ok(r) &&{flip: true} r.value > 1
  }

  const fn unproved_after(r: result<i64, error>, wanted: bool) -> i64 {
      if is_ok(r) &&{flip: false} wanted {
          # expect-error(type, "result.required_variant")
          return r.value
      }
      return 0
  }

  test configured_values {
      assert linked(true, 5) == false
      assert linked(false, 5)
      assert raises("numeric.division_by_zero") { linked(false, 0) }
      assert guarded(true, 0) == false
      assert guarded(false, 5)
      assert above(ok(2))
  }
  ```

  In `both` the second link flips the `&&` of what the first one gives and
  `c`: with three times `true` the first gives `false`, and so the second
  gives `true`. The third value of each trace shows the grouping from the
  left. Grouped from the right, `a &&{flip: true} (b && c)` and its like,
  each would be the other `bool`.

  `linked(false, 5)` is true, where a plain `&&` would give false without
  reading its right operand. So `linked(false, 0)` divides, and fails. In
  `guarded` the plain `&&` skips the whole link where `d` is 0. In
  `unproved` the right operand is read whatever `is_ok(r)` gives, and in
  `unproved_after` the checker follows no option's value, `false` here.
- **EXPR-21.** `x in c` is whether `c` holds `x`, a `bool`. It is the
  call `in_(x, c)` of a core identity, as a symbol is the call of its
  own, and its candidate is selected as any call's is (GEN-5). It stands
  at the tier of a comparison (EXPR-1): `a + 1 in members` tests
  `a + 1`, and `!x in c` negates `x` first. Core owns its candidates for
  the language's own collections: a list's entries, searched with `==`;
  a set's members; a dictionary's keys; and an entry candidate whose
  operands have types `tuple<K, V>` and `dict<K, V>`. For `d: dict<K, V>`,
  an operand `entry: tuple<K, V>` tests an entry: `entry in d` is true
  when `d` contains the entry's key with a value equal to the entry's
  value by `==`. `(k, v) in d`, for `k: K` and `v: V`, and `pair in d`,
  for `pair: tuple<K, V>`, are this form; GEN-5 decides from the operand
  types whether a tuple is an entry or itself a key. A candidate of `in_`
  gives the form to another type. Brackets on its right are a list, as
  anywhere (EXPR-9): `n in [1, 2]` searches a list, and
  `name in ["a": 1]`, for a `str`, finds no candidate
  (`operator.no_candidate`), as a list of pairs holds no `str`. A brace after `in` is read as one after a
  symbol is (EXPR-10): `n in {1, 2}` is a set and `name in {"a": 1}` a
  dictionary. A named-entry brace there is configuration, so a keyed
  literal whose keys are names stands in parentheses,
  `name in ({key: 1})`. In the header of an `if`, `for`, `switch`,
  `when`, or `while` every brace of an operand stands in parentheses
  (CTRL-9): `if n in ({1, 2}) { ... }`. `in` is the membership word
  only where an operand precedes it on its line (LEX-10). A line break
  ignored inside parentheses, brackets, an angle-bracketed list or a
  list's braces (LEX-5), or continued by `\` (LEX-26), begins no line
  for this: `(day` and then a line `in closed)` is the test. Elsewhere
  `in` first on its line is no membership word (LEX-5). After a
  declaration or statement that can end it is a name and begins the
  next. After an incomplete one it is none either: a header `if day`
  and then a line `in closed { ... }` rejects. A line may break after
  it. It has no negated form: `!(x in c)`. The `in` of a `for` (CTRL-12,
  CTRL-15), of a loop form (EXPR-17, FN-19), of a `requires` (GEN-3) and
  before `arg_keys(Ps)` (GEN-17) is that rule's own and no call of
  `in_`, and so is the one before `field_names(S)` (TYPE-29).

  Accepted illustration, a fragment; core's contract gives the
  candidates:

  ```hgl
  const fn closed_on(closed: set<date>, day: date) -> bool => day in closed
  const fn known(limits: dict<str, i64>, name: str) -> bool => name in limits
  const fn has_limit(limits: dict<str, i64>, name: str, n: i64) -> bool => (name, n) in limits
  const fn listed(names: list<str>, name: str) -> bool => name in names
  const fn small(n: i64) -> bool => n in {1, 2, 3}
  const fn sized(n: i64) -> str {
      if n in ({1, 2, 3}) { return "small" }
      return "large"
  }

  fn open_today(day: date, closed: set<date>) -> bool => !(day in closed)
  ```

  `small(2)` is true and `small(7)` false. `n in [1, 2, 3]` there gives
  the same, of a list. `known({"a": 1}, "a")` is true and
  `known({"a": 1}, "b")` false: a key is tested, and no value.
  `has_limit({"a": 1}, "a", 1)` is true, while
  `has_limit({"a": 1}, "a", 2)` and `has_limit({"a": 1}, "b", 1)` are
  false: the key and value are tested together. In
  `open_today`, a graph, the candidate is lifted (FN-6): it is evaluated
  when `day` or `closed` ticks. Deliberate source rejections: `n in 7`,
  which no candidate takes (`operator.no_candidate`); and, after the
  line `let found = day`, a line `in closed`, which begins a statement
  (LEX-5) and is none. Conformance planned.
- **EXPR-34.** `x is S` asks whether the value that `x` holds is an S: a
  value of the type S, or of a struct that inherits from it. `T is S`
  asks the same of a type, which is a type parameter, a struct's name
  with its generic arguments, a pack's member, `Ps[k]` (GEN-17), or the
  type of a struct's field, `R[name]` (TYPE-26b). Each is a `bool`. The
  cast `x as S` gives an `S?`: the value of `x` where `x is S` holds, and else `null`.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.is_test

  abstract struct Shape { name: str }

  abstract struct Flat : Shape { sides: i64 }

  struct Round : Shape { radius: f64 }

  struct Square : Flat { side: f64 }

  struct Recent : Shape { prices: rolling_window<i64, 2> }

  const fn area(shape: Shape) -> f64 {
      if shape is Round { return 3.0 * shape.radius * shape.radius }
      if shape is Square { return shape.side * shape.side }
      return 0.0
  }

  const fn large(shape: Shape?) -> bool => shape is Round && shape.radius > 1.0

  const fn radius(shape: Shape) -> f64 {
      if !(shape is Round) { return 0.0 }
      return shape.radius
  }

  const fn cast_radius(shape: Shape) -> f64 {
      let round: Round? = shape as Round
      return if round == null { 0.0 } else { round.radius }
  }

  const fn sides(shape: Shape) -> i64 {
      if !(shape is Flat) { return 0 }
      var extra = 0
      if shape is Square { if shape.side > 2.0 { extra = 1 } }
      return shape.sides + extra
  }

  const fn only<S>(shape: Shape) -> S? requires S is Shape {
      if shape is S { return shape }
      return null
  }

  const fn size_of<T>(x: T) -> f64 {
      if T is Round { return x.radius }
      if T is Square { return x.side }
      return 0.0
  }

  const fn title<T>(x: T) -> str requires T is Shape => x.name

  const fn shown<T>(x: T) -> str {
      if T is Shape { return title(x) }
      return ""
  }

  fn rounds(shape: atomic<Shape>) -> bool => shape is Round

  fn round_or_null(shape: atomic<Shape>) -> atomic<Round?> => shape as Round

  fn cast_radii(shape: atomic<Shape>) -> f64 {
      when modified(shape) {
          let round: Round? = shape as Round
          if round != null { return round.radius }
          return 0.0
      }
  }

  fn radii(shape: atomic<Shape>) -> f64 {
      when {
          if shape is Round { return shape.radius }
      }
  }

  const fn counted(n: i64) -> bool {
      # expect-error(type, "type.mismatch")
      return n is Shape
  }

  const fn no_round(square: Square) -> Round? {
      # expect-error(type, "type.mismatch")
      return square as Round
  }

  fn no_recent(shape: atomic<Shape>) -> bool {
      # expect-error(type, "type.not_ordinary")
      return (shape as Recent) == null
  }

  const fn unproved(shape: Shape) -> f64 {
      if shape is Flat { return 0.0 }
      # expect-error(name, "member.unknown")
      return shape.radius
  }

  fn round_first(shapes: list<Shape, 2>) -> bool {
      when all_valid(shapes[0]) {
          # expect-error(type, "type.mismatch")
          return shapes[0] is Round
      }
  }

  test is_test {
      let round = Round(name: "a", radius: 2.0)
      let square = Square(name: "b", sides: 4, side: 3.0)
      let shapes: list<Shape> = [round, square]
      assert area(round) == 12.0
      assert area(shapes[1]) == 9.0
      assert large(round)
      assert !large(null)
      assert radius(square) == 0.0
      assert cast_radius(round) == 2.0
      assert cast_radius(square) == 0.0
      assert sides(square) == 5
      assert sides(round) == 0
      assert only<Round>(round) != null
      assert only<Flat>(round) == null
      assert size_of(square) == 3.0
      assert size_of(7) == 0.0
      assert shown(round) == "a"
      assert shown(7) == ""
      assert eval rounds(shape: [round, square]) == [true, false]
      assert eval round_or_null(shape: [round, square]) == [round, null]
      assert eval cast_radii(shape: [round, square]) == [2.0, 0.0]
      assert eval radii(shape: [square, round]) == [_, 2.0]
  }
  ```

  In `area` each branch reads a field that a `Shape` has not. `large`
  is false for a null, and its right operand runs only where `shape` is
  a `Round`. In `radius` the first `if` returns for every other shape,
  so what follows has a `Round`. In `sides` a path through the test for
  a `Square` meets one without it, and `shape` is a `Flat` on both.
  `only` gives a shape back as the struct that its caller names.
  `size_of` composes one branch in each instance, and none for an `i64`.
  `shown` states no `requires`: whether `title` takes its `x` is judged
  in the instance (condition 6). With `requires T is Round` on `title`,
  `shown` is still accepted, and `shown(square)` rejects at that call
  (`requires.unmet`). `rounds`, a graph, gives a connection of `bool`;
  `radii`, a node, reads the radius of each round, and `cast_radii` casts
  the value that its input holds. No `i64` is a `Shape`, so `counted`
  rejects, and no `Square` a `Round`, so `no_round` does. A `Recent` has a
  window, so there is no `Recent?` for `no_recent` to give (condition 9).
  In `unproved` a `Shape` that is no `Flat` may still be no `Round`.
  In `round_first` a node has a plain `Shape`, which is no `Round` there
  (TIME-9a).

  1. **Of a value.** The test holds where `x` holds a value and the type
     of that value is S or inherits from S, as GEN-3e has it of types. A
     place of an abstract struct's type holds a value of a concrete one,
     and that one decides: a `Round` given as a `Shape`, in an argument,
     a field or an entry, is still a `Round`. A value of any other type
     has the type of its place. A null is no S.
  2. The test requires the value of `x` (ERR-14, TIME-1) and takes it as
     it is: neither a nullable (ERR-12) nor a result (ERR-15) is read
     for it.
  3. **One that can never hold** rejects (`type.mismatch`). V is the
     type of the value that `x` gives there, its `?` aside: `Shape`, of a
     `Shape?` and of an `atomic<Shape>`. The test is admitted where V is S
     or inherits from it, where S inherits from V, and where both are
     abstract structs, as one struct may inherit from the two. So
     `shape is Round?` rejects, and `r is Round` of a
     `result<Round, error>`. Where V or S names a generic parameter
     nothing rejects, and in an instance in which it can never hold the
     test is false.
  4. **What it proves.** An immutable binding, a parameter, a `let` or an
     iteration binding, tested by its name, is an S where the test
     holds. Its fields are those of S there, and it is given there as an
     S. That is so where S is V or inherits from V; of an S that is a
     type parameter the `requires` states that, as in `only` (GEN-3e). A
     test for any other S leaves the binding the type it had. The proof
     is followed along paths as ERR-3 follows a tag. Where paths meet,
     the binding is after them the struct that one of them has proved and
     each other has proved too, as that struct or as one that inherits
     from it. Where there is none, as for a `Round` and a `Square`, it
     has the type it had before they parted. Where the test does not
     hold it proves nothing.

     Whatever S is, a test that holds proves a nullable binding not
     null, where a null test proves that (ERR-12), and that proof is
     followed on its own.
  5. It proves no struct of a binding whose type is a type parameter.
     Under `requires T is Shape`, `let shape: Shape = x` gives one whose
     test does.
  6. **Of a type.** Where the left side names a type, the test is
     GEN-3e's `T is S`, and a compile-time `bool`. An `if` on it
     composes the branch it selects, and that branch alone is checked,
     for the type the instance has (CTRL-16), what it calls included
     (GEN-7j). What follows the `if` is checked for every type.
  7. **The form.** The test and the cast stand at the tier of a comparison
     (EXPR-1). S is a type written with its generic arguments,
     `x is Base<i64>`, and may name a generic parameter. Both are the
     language's own: they name no identity, take no option, and a program
     adds no candidate for them. The test has no negated form:
     `!(x is S)`.
  8. **In a graph** a connection whose type is a struct, with no `atomic`
     and no `?`, has its struct where the graph is built (TIME-9a).
     Its test is an ordinary `bool`, so an `if` on it composes one branch
     (CTRL-1), and proves as condition 4 has it. The test of
     any other connection is a lifted call (FN-6): it gives a connection
     of `bool` and proves nothing.
  9. **The cast** of a value or a connection is admitted, and rejects,
     where its test is and does. A type is not cast. S is an ordinary
     value type: any other, as a struct with a window in a field (TYPE-12),
     leaves no `S?` to give (TYPE-14) and rejects (`type.not_ordinary`), in
     an instance too (GEN-1a). The test takes such an S, and in a graph
     proves a `Recent` of a plain `shape`.

     | `x` | `x as S` |
     | --- | --- |
     | A value: in a value function or a hook, or an ordinary one in a graph | An `S?` |
     | A connection whose struct the graph has (condition 8) | A connection of `S?`: `x` itself where its struct is an S, and else one that holds a null |
     | Any other connection | A connection of `atomic<S?>`: at each tick the value where it is an S, and else null |

     A connection of `S?` rejects where one of S is expected, a cast as any
     other (ERR-12). A null test of a cast in the second row, by itself,
     `(x as S) == null`, or of a `let` that holds it, asks the
     struct alone. It is an ordinary `bool`, as the test in condition 8 is,
     and the `let` is a connection of S where it proves one. A `var` that
     holds the cast is tested as any connection of `S?`.

     The third row's `atomic` stays whatever type is expected (EXPR-5). With
     `held: atomic<Shape>` in a graph, `let round: Round? = held as Round`
     rejects (`type.mismatch`): its type is written `atomic<Round?>`, or
     not at all. In a node's `when` the same line is accepted, as in
     `cast_radii`: there `held` is read for its value, the first row.

  Conformance planned.
- **EXPR-35.** `x[a:b:c]` is a slice of `x`: the elements from position
  `a` up to and not including position `b`, every `c`-th of them. `x` is
  of a type whose elements an index reads (EXPR-7), and its slice is of
  the same kind: of a `str` a `str`, of a list a list.

  Accepted illustration and deliberate rejections, complete module.
  Conformance planned:

  ```hgl
  module examples.slices

  const fn head(text: str, n: i64) -> str => text[:n]

  const fn every(xs: list<i64>, first: i64, by: i64) -> list<i64> => xs[first::by]

  const fn rest(row: tuple<i64, str, f64>) -> tuple<str, f64> => row[1:]

  const fn turned(row: tuple<i64, str>) -> tuple<str, i64> => row[::-1]

  const fn two(xs: list<i64, 3>) -> list<i64, 2> => xs[:2]

  const fn total(values: ...i64) -> i64 {
      var sum = 0
      for value in values { sum += value }
      return sum
  }

  const fn after_first(values: ...i64) -> i64 => total(...values[1:])

  const fn still(row: tuple<i64, str>) -> tuple<> {
      # expect-error(type, "slice.step")
      return row[::0]
  }

  const fn upto(row: tuple<i64, str>, n: i64) -> tuple<i64> {
      # expect-error(type, "tuple.index")
      return row[:n]
  }

  test slices {
      let row = [0, 1, 2, 3, 4, 5]
      assert row[1:3] == [1, 2]
      assert row[-2:] == [4, 5]
      assert row[4:99] == [4, 5]
      assert row[3:1] == []
      assert row[::-1] == [5, 4, 3, 2, 1, 0]
      assert row[10::-2] == [5, 3, 1]
      assert every(row, 1, 2) == [1, 3, 5]
      assert head("née", 2) == "né"
      assert convert<bytes>("PING")[1:3] == convert<bytes>("IN")
      assert rest((1, "a", 2.0)) == ("a", 2.0)
      assert turned((1, "a")) == ("a", 1)
      assert two([1, 2, 3]) == [1, 2]
      assert after_first(1, 2, 3) == 5
      assert raises("numeric.out_of_range") { let lost = every(row, 0, 0) }
  }
  ```

  Each slice takes the elements that Python's does. `row[4:99]` ends
  with the row, and nothing lies between 3 and 1 on the way up. In
  `row[10::-2]` the walk begins at the nearest position, 5. In `every`,
  `first` is a parameter, so `first::by` is no name (condition 9).

  Conditions 2 to 4 hold of a pack and of each type whose slice is
  core's (GEN-19f, condition 1). For any other type, its candidate of
  `slice` decides.

  1. **What is written.** Each of `a`, `b` and `c` may be left out, and
     the second `:` with `c`. `a` and `b` are of `i64` or of `i64?`, and
     a null is as one left out. `c` is an `i64`. They are evaluated once
     each, in the order written, after `x`.
  2. **The walk.** It begins at `a`, and goes on by `c` positions at a
     time until it reaches or passes `b`, or leaves the row. With a `c`
     below zero it goes back. `a` and `b` count from the end where they
     are below zero, as an index does. Left out, `c` is 1, `a` is the
     first position, or the last for a `c` below zero, and `b` is beyond
     the row's other end.
  3. **Outside the row.** An end never fails. What lies outside adds
     nothing, and a walk that would begin before the first element on
     its way begins at that one. So a slice of an empty row is empty,
     and any `i64` is an end, and any but 0 a step.
  4. **A step of 0.** A compile-time constant 0 (GEN-8c) rejects
     (`slice.step`). Any other step of 0 fails with
     `numeric.out_of_range`, for an empty row too.
  5. **The type** is the table's. A type that turns on a generic
     parameter, that of `xs[1:]` for a `tuple<...Ts>` or a `list<T, N>`,
     is judged in the instance (GEN-7j, condition 5).

  | `x` | `x[a:b:c]` |
  | --- | --- |
  | `str`, `bytes` | A `str`, a `bytes` |
  | `list<T>` | A `list<T>` |
  | `list<T, N>` | A `list<T>`. Where its place expects a `list<T, M>`, and `a`, `b`, `c` and, in a call by name, `closed` are compile-time constants that take M elements, it is that |
  | A tuple | The tuple of the types at the positions taken, in the order of the walk. `a`, `b`, `c` and, in a call by name, `closed` (GEN-19f, condition 4) are compile-time constants, and one that is not rejects as such an index does (`tuple.index`; EXPR-7) |
  | A window's value | As of the list it is read as (TYPE-11) |
  | A pack declared by position | A pack (FN-19d) |
  | A type of a program's own | What its candidate of `slice` gives (GEN-19f) |
  | A connection | GEN-21h |

  6. A constant end outside a tuple or a fixed-size list cuts the slice
     short and rejects nothing, where an index would. A slice may so be
     `()`, or a `list<T, 0>`.
  7. **A slice is no place.** `xs[1:3] = ys` and `xs[1:3] += ys` are no
     syntax (`syntax.expected_token`). The grammar of `place` admits
     `a::b` as a name, so where `a` is a value (condition 9),
     `xs[a::b] = ys` rejects with that code too, at the `::`. A slice
     given to a `var` parameter rejects (`argument.place`, FN-15).
  8. **In a hook** a slice of an input is a value and no endpoint, so
     `valid(xs[1:3])` and `modified(xs[1:3])` reject
     (`endpoint.argument`). It reads the input whole (TIME-1): of a
     tuple or a fixed-size list it needs `all_valid(xs)`, and of a `ref`
     parameter it rejects (`ref.read`, FN-16).
     `[for i in 1..<3: xs[i]]` needs only the children it reads.
  9. **`xs[a::b]`.** `a::b` is also how `b` of the module `a` is named
     (UNIT-2). In brackets, outside any parentheses, brackets or braces
     within them, what `a` names decides:

  | `a` is | `xs[a::b]` is |
  | --- | --- |
  | A value: a parameter, a generic value parameter, a local, an iteration binding or a constant, one that hides an alias included (UNIT-12) | The slice from `a` on, every `b`-th |
  | An import alias | The element at `b` of that module |
  | Any other name, or none | Rejected, as anywhere (`alias.unknown`) |

  An alias is no value and a value qualifies no name, so no program
  means both. Where a name does not stand on each side of the `::`, as
  in `xs[::b]`, `xs[2::b]` and `xs[a::-1]`, or the one before it is a
  member's, `xs[p.a::b]`, it is a slice.
  `xs[a: :b]` and `xs[(a)::b]` are always the slice, and `xs[(a::b)]`
  always the name.

  Codes, each with its primary location:

  - `slice.step`: a constant step of 0, in brackets or in a written call of
    `slice`, for a pack or a type whose slice is core's (GEN-19f); the step.
  - `tuple.index`: an end, the step or the `closed` of a tuple's slice that is
    no compile-time constant, a connection aside, as for an index (EXPR-7);
    the end, the step or the value given for `closed`.

- **EXPR-22.** Proposed: two entries that make a set and are the same
  constant, or constants of one key (TYPE-25), reject with the code
  `set.duplicate_member` (EXPR-9), at the later entry.
- **EXPR-23.** Proposed: of a compound assignment whose place has `out`
  as its root (EXPR-18), a place that is no endpoint of its own, a field
  of an `atomic<S>` output, rejects.
- **EXPR-24.** Proposed: in a compound assignment whose place has `out`
  as its root (EXPR-18), the place is read (EXPR-3) as any read of `out`
  is: one no guard admits rejects (`payload.unguarded`), and one checked
  when it runs fails where the place is not valid (`value.unset_read`).
- **EXPR-32.** Proposed: of a compound assignment whose place has `out`
  as its root (EXPR-18), an output that takes arrivals alone, a
  `rolling_window` (TIME-7), rejects.
- **EXPR-33.** A set or a dictionary written out that EXPR-9 lifts is
  the call of its identity, an operator of core, as a symbol is the call
  of its own (EXPR-19), whatever binding of that name is in scope
  (UNIT-12):

  ```hgl
  operator make_set_<T>(members: ...T) -> set<T>
  operator make_dict_<K, V>(entries: ...tuple<K, V>) -> dict<K, V>
  ```

  A set written out with an entry that is a connection, `{bid, ask}`,
  is `make_set_(bid, ask)`: each entry is one argument, in written
  order. A dictionary written out with a key that is a connection, `{name: bid}`, is
  `make_dict_((name, bid))`: each pair is one argument, the tuple of its
  key and its value, as a pair in a list is (EXPR-9), in written order.
  Its candidate is selected as any call's is, the type its place
  expects requested (GEN-5). Where a struct is expected, `{field: value}`
  constructs that struct and is no dictionary (EXPR-9, TYPE-5).

  Where GEN-5 selects core's, the call is lifted (FN-6), as EXPR-9
  says. A candidate that a program adds (GEN-4a) and GEN-5 selects
  gives the form what it gives, as one of `add_` gives `+` (EXPR-19).

  EXPR-9's rules of the written form hold for the form and are not the
  call's: an entry of another type than its place's rejects
  (`type.mismatch`), and so do two entries, or two keys, that are the
  same constant. Lifted, a pair is supplied as its tuple is (FN-11):
  where its key and its value would each be as arguments of their own.
  Each identity is a prelude name (UNIT-11) that a program may call:
  `make_set_(1, 2, 1)` is the set `{1, 2}`.

  A set or a dictionary with no entry that is a connection is EXPR-9's
  ordinary value. A struct, a tuple, a list, and a dictionary whose keys
  are all ordinary values make no node of the connections given
  (TYPE-5, EXPR-8, EXPR-9).

  The core [collection contract](https://github.com/hhenson/hgl_core/blob/main/spec/collection-operations.md)
  owns core's candidates of the two identities (COLL-7).

Accepted declaration fragments, bounded (EXPR-33), each the call its
literal is:

```hgl
fn members(bid: i64, ask: i64) -> set<i64> => make_set_(bid, ask)
fn named(name: str, bid: f64) -> dict<str, f64> => make_dict_((name, bid))
fn mixed(name: str, bid: f64, ask: f64) -> dict<str, f64> =>
    make_dict_(("bid", bid), (name, ask))
```

`members` is `{bid, ask}`, `named` is `{name: bid}` and `mixed` is
`{"bid": bid, name: ask}`. The types chapter has the first two's
traces. `eval mixed(name: ["a", _, "bid"], bid: [1.0, _, _], ask: [_, 2.0, _])`
is `[_, {"bid": 1.0, "a": 2.0}, {"bid": 2.0}]`: nothing until `ask` is
valid, and in the third cycle two pairs with one key, the later held.
Called with values, `make_dict_(("a", 2.0), ("a", 1.0))` holds 1.0
under `"a"`, where `{"a": 2.0, "a": 1.0}` rejects
(`dict.duplicate_key`). Conformance planned.

Accepted declaration fragment, bounded (EXPR-33), a pair whose value is
a struct:

```hgl
struct Quote {
    bid: f64
    ask: f64
}

fn quoted(key: str, quote: Quote) -> dict<str, Quote> => {key: quote}
```

`eval quoted(key: ["a"], quote: [delta<Quote>(bid: 1.0), delta<Quote>(ask: 3.0)])`
is `[_, {"a": Quote(bid: 1.0, ask: 3.0)}]`. In the first cycle `quote`
is valid and not all valid, so nothing is written, as a lifted helper
given `key` and `quote` as two arguments writes nothing (FN-11). The
tuple of the two is all valid in that cycle, its two elements being
valid (TIME-9), and is not supplied while `quote`, its child, is not
all valid (FN-11). Where a program
adds a candidate of `make_set_` for entries of a struct `Tag` of its own
(GEN-4d) and GEN-5 selects it, `{bid, ask}` over two connections of `Tag`
is that candidate's call, and `{name, other}` over two of `str` is still
core's, lifted.
Conformance planned.

Accepted illustration, complete module:

```hgl
module examples.bindings

const fn doubled(value: i64) -> i64 {
    var total: i64 = value
    total += value
    return total
}

test arithmetic { assert doubled(3) == 6 }
```

Deliberate rejection: reading `var total: i64` before assignment. Conformance
is planned; the shown test is an illustration, not an execution report.

Accepted illustration of a place assigned (EXPR-3), complete module:

```hgl
module examples.places

struct Point {
    x: f64
    y: f64
}

const fn moved(origin: Point, by: f64) -> Point {
    var point = origin
    point.x += by
    return point
}

const fn counted(words: list<str>) -> dict<str, i64> {
    var counts: dict<str, i64> = {:}
    for word in words {
        counts[word] = 1
    }
    return counts
}

fn shifted(first: Point, price: f64) -> Point {
    var point = first
    point.x = price
    return point
}
```

`moved` returns a point `by` to the right and leaves `origin` as it was: a
parameter that is not `var` is read-only all the way down. `counts[word] = 1` adds a key the
dictionary has not. In `shifted`, a graph, `point.x = price` makes `point`
a new connection, `first` with its `x` from `price` (EXPR-15); `first` is
the connection it was. Deliberate source rejections: `origin.x = by`, a field of
a parameter (`binding.immutable`); `point.x = "a"`, a `str` for an `f64`
field (`type.mismatch`). With `var row = [1, 2]`, `row[2] = 0` and a read
of `row[2]` each fail as they run, with `value.index_out_of_range`: the
list's positions are 0 and 1. `row[-1] = 0` assigns position 1, and
`row[-3] = 0` fails so too. Conformance is planned.

Accepted illustration and deliberate rejections of an element read and
assigned (EXPR-3, EXPR-7), complete module. Conformance planned:

```hgl
module examples.elements

const fn first(text: str) -> str => text[0]

const fn last(text: str) -> str => text[-1]

const fn last_octet(data: bytes) -> i64 => data[-1]

const fn label(pair: tuple<i64, str>) -> str => pair[-1]

const fn relabelled(pair: tuple<i64, str>) -> tuple<i64, str> {
    var next = pair
    next[-2] += 1
    next[-1] = "b"
    return next
}

const fn latest(values: ...i64) -> i64 => values[-1]

const fn before(pair: tuple<i64, str>) -> i64 {
    # expect-error(type, "tuple.index")
    return pair[-3]
}

const fn none() -> i64 {
    # expect-error(type, "tuple.index")
    return ()[-1]
}

const fn no_latest() -> i64 {
    # expect-error(type, "pack.name")
    return latest()
}

const fn capital(text: str) -> str {
    var next = text
    # expect-error(name, "binding.immutable")
    next[0] = "A"
    return next
}

test elements {
    assert first("né") == "n"
    assert last("né") == "é"
    assert last_octet(convert<bytes>("PING")) == 71
    assert label((1, "a")) == "a"
    assert relabelled((1, "a")) == (2, "b")
    assert raises("value.index_out_of_range") { let lost = last("") }
    assert raises("value.index_out_of_range") { let lost = "abc"[3] }
    assert latest(4, 5) == 5
}
```

`é` is one character and two octets, so `last("né")` is `"é"`. In a
tuple of two, -1 is position 1 and -2 position 0, read and assigned, and
-3 is outside. `latest` reads the last entry of its pack (GEN-17a), and a
call that gives it none has no such entry. An empty text has no last
character, and `"abc"[3]` fails though both are written out: the length
of a `str` is no part of its type.

Accepted illustration and deliberate rejections of a field read from an
`atomic` struct (EXPR-7), complete module. Conformance planned:

```hgl
module examples.atomic_fields

struct Leg { id: str }

struct Held {
    lead: Leg
    legs: dict<str, atomic<Leg>> = {:}
    row: list<atomic<Leg>> = []
    book: atomic<dict<str, Leg>> = {:}
    spare: atomic<Leg>? = null
}

fn whole(leg: atomic<Leg>) -> str => leg.id

fn by_field(leg: Leg) -> str => leg.id

fn lead(what: atomic<Held>) -> str => whole(what.lead)

fn names(what: atomic<Held>) -> dict<str, str> =>
    map(fn(leg: atomic<Leg>) => whole(leg), what.legs)

fn second(what: atomic<Held>) -> str => whole(what.row[1])

fn unspared(what: atomic<Held>) -> bool => what.spare == null

fn lead_by_field(what: atomic<Held>) -> str {
    # expect-error(type, "type.mismatch")
    return by_field(what.lead)
}

fn entry(what: atomic<Held>) -> str {
    # expect-error(type, "type.mismatch")
    return whole(what.book["x"])
}

test atomic_fields {
    let a = Leg(id: "a")
    let b = Leg(id: "b")
    let one = Held(lead: a, legs: {"x": a, "y": b})
    let two = Held(lead: b, legs: {"x": a}, row: [a, b], spare: a)
    assert eval lead(what: [one, one, two]) == ["a", "a", "b"]
    assert eval names(what: [one, one, two]) == [
        {"x": "a", "y": "b"}, {"x": "a", "y": "b"},
        delta<dict<str, str>>(updated: {"x": "a"}, removed: {"y",})
    ]
    assert eval second(what: [one, one, two]) == [_, _, "b"]
    assert eval unspared(what: [one, two]) == [true, false]
}
```

`what.lead` is an `atomic<Leg>`, which `by_field` does not take, and an
entry of `what.book` is a `Leg`, which `whole` does not take. `what.legs`
is published whole each time `what` ticks, so each entry ticks again and
the one it leaves out is removed (TIME-7). `what.row` has no position 1 at
first. That is no failure: the read is not valid until the list has it
(GEN-21a, condition 5).

Accepted syntax fragments, with suitable ordinary expressions `a`, `b`, `c`,
and `d`; use-site admission is checked separately:

```hgl
[a, b, c]
[a: b, c: d]
[a]
[1s: 7]
[]
{a, b}
{a,}
{a: b}
{,}
{:}
```

The fourth fragment is ordinarily a list containing the tuple `(1s, 7)`.
At a timed-trace use site it supplies the tick at offset `1s` (TST-7).
An ordinary binding `let entries = ["bid": 4, "ask": 7, "bid": 9]`
has three tuples. At positions 0 and 2 the first element is `"bid"`
and the second elements are 4 and 9 respectively. Deliberate syntax rejection under EXPR-9:
`[a, b: c]`. Executable conformance is planned.

Accepted expression fragments, with numeric operands `a`/`b` in scope; core's
`zero` option is an enum with members `ieee` and `nan` (TYPE-7):

```hgl
a =={abs: 1e-9, rel: 1e-6} b
a / b
a /{zero: .ieee} b
a /{zero: .nan} b
a <=> b
```

The division forms select the core default or an explicit policy. Full comparison
produces a core outcome that ordinary bindings and control flow can inspect.
With the public core operator in scope, `a /{zero: .ieee} b` binds the same
operands and configuration as `div_(a, b, zero: .ieee)`.
Deliberate source rejection under EXPR-10: duplicate `zero` configuration or
an option that no candidate for the operands declares. Runtime observations belong
to core; executable conformance is planned.

Accepted expression fragment, with zoned datetimes `a`/`b` in scope:

```hgl
a =={utc: true} b
```

It compares the two as UTC: they are equal when their instants are, in
whichever zones (TYPE-2).

Accepted value-expression fragments, with admitted f64 helpers `left`, `right`,
and `tolerance` that record their own invocation names:

```hgl
left() =={abs: tolerance()} right()
eq_{abs: tolerance()}(left(), right())
```

The symbolic form calls `left`, `tolerance`, `right`; the named form calls
`tolerance`, `left`, `right`. Each call occurs once. In temporal composition,
the scalar tolerance is bound during graph construction; runtime payload reads
are unavailable there. Deliberate source rejection under EXPR-14: binding a
time-series tolerance to the built-in scalar `abs` option, a configuration
parameter (`connection.as_constant`). Core owns executable
observations; conformance is planned.

Accepted value-function fragments for EXPR-12; `error` is a member of the
`zero` option's enum:

```hgl
const fn ieee_ratio(a: f64, b: f64) -> f64 => a / b
const fn checked_ratio(a: f64, b: f64) -> result<f64, error> =>
    a /{zero: .error} b
const fn unchecked_ratio(a: f64, b: f64) -> f64 =>
    a /{zero: .error} b
```

The configuration selects the candidate, and with it the result type; the
return's place then takes that result's form (ERR-15). `checked_ratio`
gives the result, an `err` for a zero divisor. `unchecked_ratio` gives the
`f64`, and a zero divisor raises that error: an execution failure with
`numeric.division_by_zero`, as `unchecked_ratio` declares no result. No
expected output type silently changes the policy: the place chooses only
the form of the selected candidate's result.

Deliberate source rejection under EXPR-12, a bounded expression in a value
function where `a`/`b` are f64 and `selected_zero` is a runtime policy value
chosen between `.ieee` and `.error`:

```hgl
a /{zero: selected_zero} b
```

The selector cannot determine the source result type during checking: it is
no compile-time constant (`generic.argument_constant`).
Executable conformance is planned. The [error examples](errors-and-diagnostics.md#checked-division-propagation)
distinguish returning Err data from raising it as node failure.

## Structural delta construction

Agreed: the constructor of a delta that is a type of its own, by its
properties (TYPE-16). The constructor's names and its omitted
properties are as TYPE-16d says, a list's positions as TYPE-16f says,
and an overlap as TYPE-16h says.

```ebnf
delta_constructor = "delta", "<", type, ">", "(", [ delta_arguments ], ")" ;
delta_arguments = delta_argument, { ",", delta_argument }, [ "," ] ;
delta_argument = member_name, ":", expression ;
```

- **EXPR-25.** Proposed: a sparse field is written as a value of its type
  is (TYPE-16c): a dictionary `updated: {0: 5}`, a set `removed: {3,}`, an
  empty one `{:}` or `{,}`.
- **EXPR-26.** Proposed: in a sparse field (EXPR-25), a key, a member or
  a position is any expression of its type.
- **EXPR-27.** Proposed: the entries of a sparse field (EXPR-25) retain
  exact originating shape.
- **EXPR-28.** Proposed: in a delta's constructor, key, member and
  position types are checked where the constructor is compiled. A key or
  a member has no check where the delta is published: one given twice is
  held as EXPR-9 says.

  Codes, each with its primary location:

  - `delta.entry_type`: a key of `updated` or a member of `removed` or `added`
    that does not fit the type the field has for it: an `i64` for a position
    of a list or a tuple, the K of a `set<K>` or a `dict<K, V>`, and a `str`
    for the name of a struct's field (TYPE-16c); the entry. In
    `delta<list<i64>>(updated: {0: 4})` the key `0` is an `i64` and fits. An
    entry's value is no part of this: it is `type.mismatch` (EXPR-5).
  - `delta.duplicate_entry`: two entries of one sparse field that are the same
    constant, or constants of one key (TYPE-25); the later entry. Part
    of this proposal is which code goes first. For a repeated key of a
    written `updated`, this code is given and not `dict.duplicate_key`
    (EXPR-9), which it has until this is agreed. For a repeated member of a
    written `added` or `removed`, this code is given and not
    `set.duplicate_member`, which EXPR-22 proposes.

- **EXPR-30.** Proposed: in a delta's constructor, construction and
  payload evaluation follow written order.
- **EXPR-31.** Proposed: in a delta's constructor, construction and
  payload evaluation retain independent values.

## Core boundary

Core supplies syntax-bound operation behavior and temporal projection/mutation.
The language supplies binding, contextual typing, and expression evaluation.
