# Tests and eval

Status: a test's value code (TST-3), trace comparison (TST-4),
the eval rules, TST-5 to TST-9,
what a `const fn` is given for a trace, TST-16, and integration tests,
TST-17, are agreed, and so are which modules' tests are a run's cases
and that a case an integration test owns goes with its test (TST-14).
The scope of a candidate a test declares, and that it changes no constant
of a module (TST-1), are agreed. The error
expectation contracts retain their status below, but for the line an
annotation applies to where a declaration's documentation comment
follows it (TST-12), for the line an error inside a text block or a
comment is matched at (TST-13), for the file that an annotated `module`
or `application` line owns, left out of the surviving module and checked
alongside it (TST-18, TST-19), for what processing other than a run of
tests does with rejection cases (TST-14), for where and how often a
duplicate is reported for such a file (TST-20), for that case's kind and
identity (TST-21), and for the codes `assert raises` takes (TST-10),
which are agreed. Proposed are TST-22, the code of one rejection of
TST-3, TST-23, the source that a rejection case is checked alongside,
TST-24, the named tests in that source, TST-25, how far a failed
case rejects, and TST-26, that a test's candidate changes no default of a
module.

## Grammar

```ebnf
test_decl = "test", IDENTIFIER, test_block
          | [ timeout_annotation, NL ], "integration_test", IDENTIFIER, test_block ;
test_block = "{", [ NL ], { test_declaration, NL }, { bind_statement, NL },
             [ statement, { NL, statement }, [ NL ] ], "}" ;
test_declaration = function_decl | constant_decl | struct_decl | enum_decl
                 | operator_decl | dispatch_decl | mesh_decl | adaptor_decl ;
timeout_annotation = "@", "timeout", "(", TEMPORAL_LITERAL, ")" ;
test_context = "test", "{", [ NL ],
               [ test_item, { NL, test_item }, [ NL ] ], "}" ;
test_item = function_decl | struct_decl | enum_decl | test_decl ;
assert_statement = "assert", ( expression | raises_assertion ) ;
raises_assertion = "raises", "(", expression, ")", block ;
eval_expression = "eval", [ operator_configuration ], run_target ;
expect_error = "#", gap, "expect-error", "(", gap, error_category, gap, ",",
               gap, STRING_LITERAL, gap, ")", gap ;
gap = { ? U+0020 or U+0009 ? } ;
error_category = ? a source category of the diagnostic catalog ? ;
```

`run_target` is in [program execution](program-execution.md),
`operator_configuration` in [expressions](expressions-and-bindings.md),
`mesh_decl` in [meshes](meshes.md), and
`bind_statement` and `adaptor_decl` in
[services and adaptors](services-and-adaptors.md). The
target is a call of a function, a dispatch, a mesh or a service (TST-5),
and the configuration, where one is written, the run's (RUN-6).
`expect_error` gives the characters of one line comment, not a token sequence.

## Test scope and assertions

- **TST-1.** A named test sees module-private declarations. It may begin
  with declarations of its own, before its statements: a function, `fn`
  or `const fn`, a constant, a struct, an enum, an operator, a
  dispatch (GEN-39), a mesh (MESH-1), a
  candidate of an operator, `impl fn` or `impl const fn`, of its own
  operator or of one the test sees, one of a dispatch or of a mesh in the
  same way, each where GEN-4d and GEN-52 let the module declare it and none
  in an application's file (UNIT-14), and
  an adaptor, which the test
  binds as a stub (SVC-10, SVC-28) and which is never a native one.
  They are private to that test:
  nothing outside it names them, another test may declare one of the same
  name, and none takes a name the test already sees (TST-2). The test is
  part of the identity of a type or an operator it declares,
  `(module, test, name)`, so the same name in two tests is two
  declarations with nothing in common (GEN-4, UNIT-4). A candidate a test
  declares is a candidate of its operator, its dispatch or its mesh, for every test of
  its module,
  selected by the ordinary rules (GEN-5, GEN-39c), in a call a test writes and in
  a call inside a function or an operator a test calls; the module as
  released, an application's run, and another module do not have it.
  It takes part in the calls that a test makes while it runs, and in those
  that they reach. A constant of a module, of this one or of another, has
  the value it has without the candidates of tests, wherever it is read.
  So has everything else of a module that is worked out where it is
  declared, such as a size in a type, an enum number or a `switch` label.
  This rule does not say it of a module's defaults, nor of a const
  expression given to a parameter: TST-26 proposes what holds of those.
  A module's constant, or a size in what a module declares, that needs a
  candidate which only a test declares rejects as it does with no test:
  a call of the operator as GEN-5, condition 3, has it, and a call of a function whose requirement does
  not hold without that candidate with `requires.unmet`, at that call
  (GEN-3, condition 3). What a test
  itself declares is worked out with the candidates of tests.
  None is exported or native, and a test imports nothing. A test declares
  no error code: the `errors` block is its module's (ERR-16). Unnamed contexts
  contribute private fn/const-fn helpers, unexported struct/enum types, and
  named tests to one module-wide test scope across all parts, independent of
  order. They create no helper namespace. Nested contexts, imports, operator,
  dispatch, mesh and native declarations, instantiations, exports, and
  implementations, `impl fn` and `impl const fn`, are not admitted here.

  Codes, each with its primary location:

  - `test.export`: an exported declaration in a test context; the `export`.
  - `test.implementation`: a candidate of an operator, of a `dispatch` or of a
    `mesh` in an unnamed test context; its name.

- **TST-2.** Production cannot refer to test-only declarations. Artifacts omit
  their types, helpers, tests, and test-only lifts. A test-only helper or
  type takes no name of a production declaration or import (UNIT-12).
  Duplicate test names or roles reject.

  Codes, each with its primary location:

  - `name.test_only`: a test-only declaration used outside the tests; the use.
  - `test.duplicate_name`: two tests of a module that share a name; the later
    name.

- **TST-3.** A test is a block with assertions. Outside the call an `eval`
  or a `run` takes, which is composition (TST-5, TST-8), its statements
  are value code, as an application's are (UNIT-14): each is evaluated
  once, in the order written. They call `const fn`s only: a call of any
  other function there, a node, a graph or a source, rejects, so no
  connection is bound in a test. An operator applied there is resolved by
  GEN-5, and the candidate it selects must be a value candidate, an
  `impl const fn`: one that is temporal rejects the same way. Nothing there
  is lifted (FN-6). Those rejections have the code `call.role`.
  A test cannot itself declare state/cache, inject, lifecycle hooks, when,
  yield, or return; an integration test injects `run_config`, and no other
  capability (TST-17). A test may bind adaptors, each with a `bind`
  (SVC-11): its `bind` statements stand after its declarations and before
  its other statements, an integration test's `inject run_config` among
  those, and bind for the runs of that test alone. An option may be given
  a pool there, and each run has its own (TIME-13). The helper functions
  it begins with (TST-1) are
  declared as any function is, and a node among them has what a node
  has. An `eval` of the test, and in an integration test a `run` beside it
  (TST-17), stands among the test's own statements and in no helper's
  body (RUN-3): a helper takes a trace such a statement made (TST-16)
  and writes no eval or run of its own.
  A test may use either form of `assert` in its own statements,
  including in nested control flow and in the block of `assert raises`
  (TST-11). The declarations it begins with (TST-1) and the bodies of
  functions, including helpers and anonymous functions, are outside
  those statements. In any other block, `assert` rejects.
  An example that runs in a documentation comment is a named test
  as well (SDOC-9).
  Eval traces are test-local values. An eval of a target that has a result
  is a trace of that result's type, and source writes no type for it. A
  trace is bound with `let`, compared with `==` or `!=` against a trace
  written out or another eval, and given to a `const fn` as an argument.
  It is not a temporal argument outside an eval, is stored in no field, and
  no function returns one. Nor is it an element or an entry of another
  value, or the value of an `any`, of an `any?` or of the `any` that a
  result holds: `[seen]`, `(seen, 1)`, `let k: any = seen`,
  `let k: any? = seen` and `ok(seen)` for a `result<any, str>` reject as
  a field does (`trace.escape`). A `var` declared with a trace rejects at
  its name (`trace.variable`).

  Codes, each with its primary location:

  - `test.statement_phase`: a `state`, a `cache`, an `inject`, a `start`, a
    `when`, a `stop` or a `return` among a test's own statements; the keyword.
    An `inject run_config` is none: an integration test has it, and in another
    test it is `inject.position` (RUN-6).
  - `call.role`: the callee's name.
  - `trace.escape`: the use.
  - `trace.variable`: the `var`'s name.

- **TST-22.** Proposed: the rejection of an `assert` in a block outside a
  test's own statements (TST-3) has the code `assert.position`, in the
  category `phase`. Its primary location is the word `assert`.
- **TST-26.** Proposed: a default that a module declares, of a parameter,
  of a field or of a generic value parameter, has the value it has without
  the candidates of tests (TST-1), also where a call that a test makes
  leaves the argument out. So has a const expression that a declaration of
  the module writes for a `const` parameter in a hook or a value function
  (FN-1), or for a generic value parameter (GEN-8c).
- **TST-4.** An assert requires an ordinary `bool`. Trace comparison
  is intrinsic. No candidate a program declares changes it, even for a
  field of a recorded value. Two traces are equal when their lengths,
  times, presence at each time and present data agree. Drop trailing
  placeholders first (TST-6). Two recordings compare the instants
  in their tuples (TST-16), without subtracting either run's start.
  A mismatch identifies the first differing
  cycle or time and the expected and observed data.

  Trace `==` and `!=` admit only the options `abs` and `rel`. Any other
  name rejects there (`argument.unknown`), whatever a candidate of either
  operator or of `compare_` declares. With neither option, data compare exactly. Evaluate
  each supplied option once in
  written order (EXPR-10, EXPR-13) and check it even for empty traces.
  Use the [Core numeric contract](https://github.com/hhenson/hgl_core/blob/main/spec/numeric-operators.md)
  (NUM-4, NUM-5, NUM-11) for the options and each pair of corresponding
  numbers in the value or delta being checked (TST-5), at any depth.
  All other data and the shape must agree exactly. That includes keys,
  set membership, indices, sizes, a list delta's `size_modified` among
  them (TYPE-16), and which entries a delta updates or removes.
  A tolerance never changes a time or makes a record match `_`.
  With the same options `!=` negates the whole comparison.

  Codes, each with its primary location:

  - `argument.unknown`: the option's name.

Accepted illustration, complete module (TST-4). Conformance planned.

```hgl
module examples.trace_tolerance

fn third(value: f64) -> f64 => value / 3.0

test thirds {
    let seen = eval third(value: [1.0, _, 2.0])
    assert seen != [0.33, _, 0.67]
    assert seen =={abs: 0.01} [0.33, _, 0.67]
    assert seen !={rel: 1.0} [0.33, 0.0, 0.67]
}
```

`third` gives a third and two thirds, which differ from 0.33 and 0.67 and
are within 0.01 of them. In the last assertion every pair of numbers is
within the tolerance, and the traces still differ: the written one has a
record in the second cycle, where `seen` has none.

Deliberate rejection, in place of the last assertion:
`assert seen =={scale: 2.0} [1.0]`, whose `scale` is neither `abs` nor
`rel` (`argument.unknown`). It rejects the same way in a module that
declares a candidate of `compare_` with an option `scale`.

Accepted illustration (TST-4), bounded declarations. Each recording
matches the dense expectation at its own start. Their first ticks are
a day apart. Conformance planned.

```hgl
fn pass(x: i64) -> i64 => x
test different_starts {
    let a = eval{start: @2026-01-01T00:00:00Z} pass([7])
    let b = eval{start: @2026-01-02T00:00:00Z} pass([7])
    assert a == [7]
    assert b == [7]
    assert a != b
}
```

## Dense trace extent

- **TST-6.** Dense position i denotes the run's start plus i smallest
  steps, which core gives as a microsecond each. All input traces share that
  indexing.
  Input `_` adds no scheduled event. Leading and intervening placeholders
  locate later publications. Trailing placeholders have no effect, in an
  input and in an expectation alike: `[1, _, _]` is `[1]`. An input
  with only placeholders supplies an empty replay, just like `[]`. A dense
  result has one cell for each smallest step from run start through its last
  recorded delta (TST-16), with `_` at each step that has no tuple, whether a
  cycle ran there or not. A recorded delta that names no change is
  no placeholder, and is not dropped at the end. A recording with no tuple
  yields `[]`.

## Eval contract

- **TST-5.** Eval takes a call of a module function, or of a helper
  function of the test it stands in (TST-1), written as any call is:
  `eval target(value: [7, _, 9])`. A dispatch (GEN-39a) and a mesh
  (MESH-1), the module's or the test's own, and a service (SVC-3a) are
  targets as a function is, and their declaration gives the traces their
  types. The call of a mesh is an ask from outside (MESH-3). The call binds
  its arguments by the function's public positional/named rules, and its
  generic arguments as any call does. Temporal/value role selection follows FN-4; a
  selected value helper uses ordinary lifting. An operator is no target: a
  function wraps it, and that function's parameters give the traces their
  types. Const parameters receive configuration; temporal
  parameters receive contextually typed publication traces. A trace is an
  argument of that call and of no call inside it. The eval's configuration,
  `eval{length: 4s} target(...)`, is the run's (RUN-6). A trace written
  out is dense, `[7, _, 9]`, or timed, `[0s: 7, 2s: 9]`. Except for a
  signal, a cell other than `_` is a T or a `delta<T>` (TYPE-16), written
  as a `return` is (TIME-7). In an input T is the parameter's type, and the
  cell supplies one cycle's publication: a T, published whole, or a
  `delta<T>`, published as that change. In an expectation T is the target's
  result type, and the cell publishes nothing: it tests the tuple recorded
  at its time (TST-16). A list, a tuple, a struct and a dictionary are each
  written either way: `Quote(bid: 1.0, ask: 2.0)` or
  `delta<Quote>(ask: 3.0)`. Where T publishes whole, as a scalar does, the
  two spellings produce the same publication: for a nullable scalar a cell
  written as a value is that value, and one written `null` a published
  null, as `return null` is.
  A parameter of type `signal`, and each entry of a pack of `signal`,
  whether the type is written or a generic argument binds it (GEN-2), has
  no value (TYPE-12) and no delta (TYPE-16) for a cell to be. It takes a
  trace of ticks, written out where it is given: each cell is the literal
  `true`, a tick of the signal in that cycle, or `_`, as in
  `[true, _, true]` and `[0s: true, 2s: true]`, and `[]` never ticks. The
  eval's entry (TST-8) replays those ticks as publications of a `bool`
  and connects the signal to them, which reads nothing of them (TYPE-12).
  Any other cell rejects, `null`, a constant that is `true`, and `false`
  among them, which as a publication would tick (TST-9), and so does a
  trace that is bound and not written out (`type.mismatch`): a function
  wraps the target to give the signal such a connection. An optional
  signal takes the same trace, or is left out, or is written `null`,
  which is omission (UNIT-8) and no trace; so is `null` written for an
  optional parameter whose type is a `V?` of a V that is no ordinary value
  type.
  A write of a delta naming no change, by an input's cell or by the
  target, contributes a tick only where it makes the value valid (TIME-7).
  To a value already valid it contributes none by itself. The value can
  still tick in that cycle for another cause: where a value leaves a window
  of a duration that a dictionary holds, the dictionary ticks, with a delta
  that names no change if nothing else changed it (TYPE-11, ERR-14).
  In an input `_` is no publication. In an expectation `_` means that the
  recording has no tuple there (TST-16), whether the result ticked then or
  not. The tuple alone decides the cell, not what was written in the cycle:
  every cell other than `_` requires one, a cell that is a delta naming no
  change included. A cell written as a `delta<T>` is compared with the
  delta its tuple holds, and one written as a T with the value the result
  holds at the end of that cycle. A type that has a plain abstract struct
  in it (TIME-9a, condition 3), `Shape` or `list<Shape>`, has no such
  value: a cell expected of one is a `delta<T>`, a `null` where T takes
  it, or `_`, and any other written as a T rejects (`type.mismatch`). In an
  input, a cell `Round(...)` of a `Shape` publishes the fields of `Shape`.

  Codes, each with its primary location:

  - `eval.target`: a call, of an `eval` or of a `run` in a test (TST-17), that
    is of no function, dispatch, mesh or service, a call of an operator among
    them, or that is of a function that declares a `var` parameter (FN-15);
    the call.

- **TST-7.** A timed trace is an ordered list of (time, value) pairs, written
  `[0s: 7, 2s: 9]` as any list of pairs is (EXPR-9). It is no dictionary,
  whose entries have no order. A one-entry trace still has one pair. A
  dense trace uses one cell per smallest step (TST-6), as in `[7, _, 9]`.
  Timed entries use duration offsets from run start or absolute datetime
  keys. Keys strictly increase. No `_` occurs in timed traces.
  An input time before the resolved start (CEVAL-2) fails the eval
  during construction, even for literal times (RUN-4, TST-9).
  Within one eval all inputs and expectation use the same
  dense/timed style. A timed expectation has one entry for each tuple that
  the recording holds (TST-16), at its time, a tuple whose delta names no
  change included, and no other entry.

  Codes, each with its primary location:

  - `trace.placeholder`: a `_` in a timed trace; the `_`.
  - `trace.style`: dense and timed traces in one eval, its expectation
    included; the later trace.
  - `trace.key_order`: constant keys of a timed trace that do not strictly
    increase; the later key.

- **TST-8.** Eval is a run (RUN-4) of an entry made for it, in simulation
  (RUN-3). Core's
  [eval contract](https://github.com/hhenson/hgl_core/blob/main/spec/testing-and-eval.md)
  says what that entry wires, what a run with no start or end given
  covers, and that no import or overload replaces `replay` or `record`
  (CEVAL-1); that each eval is a fresh run whose value is its output
  (CEVAL-5); and when an eval fails or gives `[]` (CEVAL-6). The run's
  configuration (RUN-6) is the eval's own entries and, in an integration
  test that injects `run_config`, the injected configuration's for the
  fields the eval does not name. An outputless target has no recording or
  comparable result. Its eval stands as a statement and has no value:
  binding or comparing it rejects.

  Codes, each with its primary location:

  - `eval.no_result`: the value of an eval of an outputless target bound or
    compared; the eval.

- **TST-9.** Scalar false/zero/empty values are present publications. A
  structural input cell is published as TST-5 has it: a T whole, which
  replaces what the input held, and a `delta<T>` as that change. Validate
  ordinary arguments and profile admission before graph start. A
  constructor failure retains its own code; it is not renamed as a profile error.

- **TST-16.** A trace given to a `const fn` is an ordinary value there, the
  output of the eval's run (RUN-1), whose type and tuples core's
  [execution contract](https://github.com/hhenson/hgl_core/blob/main/spec/execution.md)
  gives (CRUN-8). For a result type T what a tuple holds is a `delta<T>`
  (TYPE-16), which is T itself for a scalar, V for an `atomic<V>` with a
  non-nullable V, and an optional of its own for an `atomic<W?>`: a
  `list<tuple<datetime, i64>>` for an `i64` result, and a
  `list<tuple<datetime, delta<atomic<list<i64>?>>>>` for an
  `atomic<list<i64>?>` result, whose published null is
  `delta<atomic<list<i64>?>>()`. A T published whole is held as its delta
  too, as `delta_value` reads it (TIME-9), and a published null is the
  delta that holds one. The recording has one tuple for each cycle in which
  the result has a delta, and none for any other cycle (core's CRUN-8 and
  [CEVAL-4](https://github.com/hhenson/hgl_core/blob/main/spec/testing-and-eval.md)).
  A window that ticks with no delta, at a sample or where a value only
  leaves one of a duration (TYPE-11), gives no tuple. Its trace holds only
  the arrivals that give the recorded result a delta. A result that joins a
  window in the cycle in which a value arrives samples it: the trace omits
  that value, though the window's producer published it then. A parent that
  ticks for such a child has a delta with no update for it (CTRL-2, ERR-14).
  That delta gives a tuple, even where it names no change. The trace is an eval's, bound or not. A sequence written
  where a `const fn` takes an argument is the list it is written as:
  `ticks([(@2026-01-01T00:00:00Z, 7)])` gives `ticks` one tuple. The
  parameter is written with that type, and what the function returns is
  ordinary data.
- **TST-17.** An integration test, `integration_test name { ... }`, is a
  named test that may run in real time: beside `eval` it writes
  `run call` (RUN-3), of a target that an `eval` takes (TST-5), whose
  value is the run's output as an eval's is. A target that no `eval` takes
  rejects here too (`eval.target`). It is for what a simulation
  cannot reach: the host clock, native adaptors, and outside events. Every
  other adaptor runs under `eval`,
  a channel served by an HGL adaptor included (SVC-28). `run` in a test
  that is no integration test rejects
  (`run.position`). An integration test may inject `run_config`, before
  its other statements and after its `bind` statements (TST-3): what runs
  the test supplies the configuration of
  its runs, and the braces give defaults, as an application's do (RUN-6).
  Its value code may read `run_config` then, and no other capability, but
  for the name of a pool that a `bind` gives to an option (TIME-13).
  An integration test is run only when it is
  asked for; a run of a module's tests leaves it out. A run of tests checks
  a rejection case that an integration test owns (TST-12) only when the test
  is asked for: a run that leaves the test out leaves the case out with it.
  It is time-bound: it
  runs within a time limit by the host clock, the duration `@timeout(5s)`
  gives on the line before it, or one minute where none is written. One
  still running when its limit passes is stopped, and has failed (TST-11).
  The annotation's literal is a duration, and `timeout` is a name with that
  meaning only there (LEX-10). In every other
  respect it is a test: its name is one of its module's test names (TST-2),
  and its block is a test's (TST-3, TST-4).

Accepted illustration, complete module:

```hgl
module examples.tests

fn pass_through_i64(value: i64) -> i64 {
    when { return delta_value(value) }
}

test repeated_ticks {
    assert eval pass_through_i64(value: [7, _, 7, 9]) == [7, _, 7, 9]
    assert eval pass_through_i64(value: [_, _, _]) == []
    assert eval pass_through_i64(value: [_, 7, _, _]) == [_, 7]
    assert eval pass_through_i64(value: []) == []
}

test bound_and_timed {
    let seen = eval pass_through_i64(value: [7, _, 7, 9])
    assert seen == [7, _, 7, 9]
    assert eval pass_through_i64(value: [0s: 7, 2s: 9]) == [0s: 7, 2s: 9]
}

const fn ticks(seen: list<tuple<datetime, i64>>) -> i64 {
    var count = 0
    for tick in seen { count += 1 }
    return count
}

test counted {
    assert ticks(eval pass_through_i64(value: [7, _, 7, 9])) == 3
}

struct Quote {
    bid: f64
    ask: f64
}

fn relayed(quote: Quote) -> Quote {
    when modified(quote) { return delta_value(quote) }
}

test whole_and_delta_cells {
    assert eval relayed(quote: [
        Quote(bid: 1.0, ask: 2.0),
        delta<Quote>(ask: 3.0),
    ]) == [Quote(bid: 1.0, ask: 2.0), Quote(bid: 1.0, ask: 3.0)]
}

fn beats(const every: duration) -> i64 {
    state count: i64 = 0
    while {
        count += 1
        yield every: count
    }
}

test bounded {
    assert ticks(eval{length: 4s} beats(every: 1s)) == 3
}

test with_a_helper {
    fn twice(value: i64) -> i64 {
        when { return value * 2 }
    }
    assert eval twice(value: [1, _, 3]) == [2, _, 6]
    assert eval twice(value: [1]) == [2, _, _]
}

test with_a_type {
    struct Closed {
        day: date
    }
    operator open_on<C>(calendar: C, day: date) -> bool
    impl const fn open_on(calendar: Closed, day: date) -> bool =>
        day != calendar.day
    assert !open_on(Closed(day: @2026-01-05), @2026-01-05)
}

@timeout(5s)
integration_test beats_live {
    let seen = run{length: 1s} beats(every: 10ms)
    assert ticks(seen) > 0
}
```

The target publishes its own output; a composition identity would not exercise
compute publication. `ticks` is given the trace as a list with a tuple for
each of its three publications, and none for the cycle in which nothing was
published (TST-16). In `whole_and_delta_cells` the first input cell
publishes a quote whole and the second its ask alone; `relayed` publishes
each change with `delta_value` (TIME-7), so it publishes the whole quote
and then the ask alone, and each expectation cell, written whole, is
compared with the quote the result holds after its cycle (TST-5).
`beats` never stops of itself, so each run of it is
given a length: `bounded` evaluates four seconds of it in simulation, and
`beats_live` runs it for a second of the host clock, when it is asked for
(TST-17), and has failed if it is still running after five.
`with_a_helper` declares the node it evaluates, `twice`, which no other
test names (TST-1). Its second assertion holds: the result is `[2]`, and
the expectation's trailing placeholders are dropped before the two are
compared (TST-4, TST-6); `[_, 2]` there is a mismatch at the first cycle.
`with_a_type` declares a struct, an operator and a
candidate of it for that struct, which its own call selects and nothing
outside the test sees. Conformance source is planned, not supplied by
this example.

Accepted illustration, complete module, a test's candidate and a constant
(TST-1). Conformance planned:

```hgl
module examples.lots

export operator lot<T>(item: T) -> i64
impl const fn lot<T>(item: T) -> i64 => 2

export const LOT: i64 = lot(7)

const fn lots(count: i64) -> i64 => count * lot(7)

struct Mark<T> { at: T }
impl const fn getitem_<T>(container: Mark<T>, key: i64) -> i64 => 2

const TOP: Mark<i64> = Mark(at: 7)
const fn first(values: list<f64, TOP[0]>) -> f64 => values[0]

test own_candidate {
    impl const fn lot(item: i64) -> i64 => 1
    impl const fn getitem_(container: Mark<i64>, key: i64) -> i64 => 1
    assert lot(7) == 1
    assert lots(3) == 3
    assert LOT == 2
    assert TOP[0] == 1
    assert first([1.0, 2.0]) == 1.0
}
```

The test's call of `lot`, and the one in `lots` that it reaches, select the
test's candidate, the more specific (GEN-5, R6). `LOT` stays 2. `TOP[0]`,
a call of `getitem_` (GEN-19), is 1 where the test writes it, and as the size
in the type of `values` it stays 2: with a size of 1 the list of two would
reject.

Accepted illustration and deliberate rejections, complete module, constants
that need a test's candidate (TST-1, GEN-3). Conformance planned:

```hgl
module examples.lots_of_a_test

operator lot<T>(item: T) -> i64

const fn price<T>(item: T) -> i64 requires lot(T) -> i64 => lot(item)

# expect-error(operator, "operator.no_candidate")
const DIRECT: i64 = lot(7)

# expect-error(constraint, "requires.unmet")
const THROUGH: i64 = price(7)

test own_candidate {
    impl const fn lot(item: i64) -> i64 => 1
    const WITHIN: i64 = price(7)
    assert lot(7) == 1
    assert WITHIN == 1
}

test failing_constant {
    # expect-error(type, "constant.failure")
    const BROKEN: i64 = 7 // 0
    assert BROKEN == 0
}
```

Neither constant of the module has the test's candidate. `DIRECT` calls the
operator, which has no other, and `THROUGH` a function whose requirement does
not hold. `WITHIN`, which the test declares, has it, and is 1. `BROKEN`
fails evaluation as a required constant (`constant.failure`, UNIT-13,
ERR-9).

Proposed illustration, a fragment of `examples.lots`
([eval contract](#eval-contract)), for TST-26. Conformance planned. With
`const fn taken(count: i64 = lot(7)) -> i64 => count`, `taken()` in
`own_candidate` is 2, and `taken(lot(7))` there is 1.

Deliberate source rejections, with the declarations of
[`examples.tests`](#eval-contract): `eval add_(lhs: [7], rhs: [9])`, whose
call is of an operator (`eval.target`, TST-5), and so with `run` in an
integration test (TST-17); `eval 7` and
`eval pass_through_i64`, where no call follows the word
(`syntax.expected_token`); `let seen = eval sink(value: [7])` with
an outputless `fn sink(value: i64) { when { debug_print("{}", value) } }`
(`eval.no_result`); `[0s: 7, 2s: _]` and a `_` outside
a trace (`trace.placeholder`); `eval pass_through_i64(value: [7, 9]) ==
[0s: 7]`, a dense input with a timed expectation (`trace.style`);
`[2s: 7, 1s: 9]` (`trace.key_order`); `Kept(values: seen)`, with
`struct Kept { values: list<i64> }` and the `seen` of `bound_and_timed`, a
trace stored in a field (`trace.escape`); `ticks([7, 9])`, a list of `i64`
where a list of tuples is taken (`type.mismatch`); for the `on_tick` and
`from_beat` of [`examples.signal_trace`](#eval-contract), `eval on_tick(tick: [true, false])`,
`eval on_tick(tick: [1])`, `eval on_tick(tick: [YES])` with
`const YES: bool = true`, and `eval on_tick(tick: beats)` with
`let beats = eval from_beat(beat: [true])`, each a cell that is not
`true` or a trace not written out, given to a signal (`type.mismatch`,
TST-5), and `eval on_tick(tick: null)`, a `null` for a signal that is
not optional (`type.mismatch`, TYPE-14); for the `seen` and `scaled` of
[`examples.trace_not_value`](#eval-contract), `eval seen(value: null)`, where the temporal parameter
takes a trace and `null` is no trace (`type.mismatch`, TST-5, TYPE-14: the
place expects a trace, which is no `T?`), and `eval scaled(value: [1.0, 2.0],
factor: 3.0)`, a value given to a temporal parameter where a trace is taken
(`type.mismatch`, TST-5, EXPR-5); and
`@timeout(5s)` before
a `test` that is no integration test, and `@timeout(5)`, whose argument is no
duration (`syntax.expected_token`); a declaration in a named test
after one of its statements (`syntax.expected_token`); and a helper of a
named test of `examples.tests` called `ticks`, a name that test already
sees (`name.duplicate`).

Accepted illustration, complete module, a signal's trace (TST-5):

```hgl
module examples.signal_trace

fn on_tick(tick: signal) -> bool {
    when modified(tick) {
        return true
    }
}

fn gated(tick: signal, x: i64) -> i64 {
    when modified(tick) {
        return x
    }
}

fn any_tick(ticks: ...signal) -> bool {
    when {
        return true
    }
}

fn on_opt(tick: signal = null) -> bool {
    when modified(tick) {
        return true
    }
}

fn from_beat(beat: bool) -> bool => on_tick(beat)

fn use_w(bid: f64, w: rolling_window<f64, 5>?) -> bool {
    when valid([]) {
        return valid(w)
    }
}

test a_signal_input {
    assert eval on_tick(tick: [true, _, true]) == [true, _, true]
    assert eval on_tick(tick: [0s: true, 2s: true]) == [0s: true, 2s: true]
    assert eval on_tick(tick: []) == []
    assert eval on_tick(tick: [_, _]) == []
    assert eval gated(tick: [_, true, true], x: [1, 2, _]) == [_, 2, 2]
    assert eval any_tick([true], [true, true]) == [true, true]
    assert eval on_opt(tick: [true]) == [true]
    assert eval on_opt() == []
    assert eval on_opt(tick: null) == []
    assert eval from_beat(beat: [true, _, false]) == [true, _, true]
}

test window_null_in_eval { assert eval use_w(bid: [1.0], w: null) == [false] }
test window_out_in_eval { assert eval use_w(bid: [1.0]) == [false] }
```

Each `true` ticks the signal in its cycle and nothing is read of it: in
`gated`'s third cycle only the signal ticks, and the 2 that `x` holds is
published again. A trace with no `true` never ticks, written `[]` or
`[_, _]` (TST-6). Each entry of the pack takes a trace of its own. The
optional signal takes one, and left out or written `null` it is never
valid (UNIT-8), as is the optional `rolling_window` input of `use_w`,
which takes no trace here. A `false` ticks a signal only through a connection, as
`from_beat` gives it one: written in the signal's own trace it rejects.
Conformance source is planned, not supplied by this example.

Accepted illustration, complete module, what is written in place of a value
given to a temporal parameter (TST-5):

```hgl
module examples.trace_not_value

fn seen(value: i64?) -> bool {
    when modified(value) {
        return value != null
    }
}

fn scaled(value: f64, factor: f64 = 2.0) -> f64 {
    when modified(value) {
        return value * factor
    }
}

fn wrap_null() -> bool => seen(value: null)

test a_trace_in_place_of_a_value {
    assert eval seen() == []
    assert eval seen(value: [null]) == [false]
    assert eval seen(value: [3]) == [true]
    assert eval scaled(value: [1.0, 2.0]) == [2.0, 4.0]
}
```

`eval seen(value: null)` and `eval scaled(value: [1.0, 2.0], factor: 3.0)`
reject: each gives a value where the parameter takes a trace. In their
place, `seen()` leaves the input never valid, so nothing is published;
`seen(value: [null])` publishes a null in the first cycle, a cell written
`null` being a published null (TST-5); `scaled(value: [1.0, 2.0])` leaves
`factor` its constant `2.0` (UNIT-8). For a constant that the graph gives
the input, a function wraps the target as `wrap_null` does. Conformance
source is planned, not supplied by this example.

Accepted illustration, complete module, a tuple, a struct and a fixed
list that have no child (TIME-7, TIME-9):

```hgl
module examples.no_child

struct Empty {}

fn mark(x: i64) -> tuple<> {
    when modified(x) {
        return ()
    }
}

fn count_ticks(value: tuple<>) -> i64 {
    when modified(value) {
        return 1
    }
}

fn count_empty(value: Empty) -> i64 {
    when modified(value) {
        return 1
    }
}

fn count_none(value: list<i64, 0>) -> i64 {
    when modified(value) {
        return 1
    }
}

fn left(pair: tuple<i64, tuple<>>) -> i64 {
    when all_valid(pair) {
        return pair[0]
    }
}

test a_type_with_no_child {
    assert eval mark(x: [1, 2, 3]) == [(), _, _]
    assert eval count_ticks(value: [(), _, ()]) == [1, _, _]
    assert eval count_empty(value: [Empty(), _, Empty()]) == [1, _, _]
    assert eval count_none(value: [[], _, []]) == [1, _, _]
    assert eval left(pair: [(7, ()), _, (8, ())]) == [7, _, 8]
}
```

The first `()` makes the `tuple<>` valid and ticks. Each later one is
given to a valid `tuple<>` and is no tick, so `mark` publishes once and
`count_ticks` is evaluated once (TIME-7). A struct with no field and a
`list<V, 0>` do the same. In `left` the inner `tuple<>` is valid once it
is published, so the pair is `all_valid` (TIME-9) and `left` runs, reading
`pair[0]` alone (TIME-1); its third cycle ticks for the 8, and the `()`
beside it is no tick.
Conformance source is planned, not supplied by this example.

Accepted illustration, complete module, a tick with no delta and a tick
whose delta names no change (TST-5 to TST-7, TST-16). `map` is declared in
core's
[mapping contract](https://github.com/hhenson/hgl_core/blob/main/spec/mapping.md#scope-and-api):

```hgl
module examples.recorded_deltas

fn collect(x: i64) -> rolling_window<i64, 2us, 0s> {
    when { return x }
}

fn grouped(ticks: dict<i64, i64>) -> dict<i64, rolling_window<i64, 2us, 0s>> =>
    map(collect, ticks)

fn unchanged(x: i64) -> dict<i64, i64> {
    when { return delta<dict<i64, i64>>() }
}

const fn arrivals(items: list<tuple<datetime, i64>>) -> i64 {
    var count = 0
    for item in items { count += 1 }
    return count
}

const fn entries(
    items: list<tuple<datetime, delta<dict<i64, rolling_window<i64, 2us, 0s>>>>>,
) -> i64 {
    var count = 0
    for item in items { count += 1 }
    return count
}

test a_window_with_no_delta {
    assert eval collect(x: [7]) == [7]
    assert eval collect(x: [0s: 7]) == [0s: 7]
    assert arrivals(eval collect(x: [7])) == 1
}

test a_dictionary_with_an_empty_delta {
    assert eval grouped(ticks: [{1: 7}]) == [
        delta<dict<i64, rolling_window<i64, 2us, 0s>>>(updated: {1: 7}),
        _,
        _,
        delta<dict<i64, rolling_window<i64, 2us, 0s>>>(),
    ]
    assert eval grouped(ticks: [0s: {1: 7}]) == [
        0s: delta<dict<i64, rolling_window<i64, 2us, 0s>>>(updated: {1: 7}),
        3us: delta<dict<i64, rolling_window<i64, 2us, 0s>>>(),
    ]
    assert eval grouped(ticks: [{1: 7}]) != [
        delta<dict<i64, rolling_window<i64, 2us, 0s>>>(updated: {1: 7}),
    ]
    assert entries(eval grouped(ticks: [{1: 7}])) == 2
}

test an_empty_delta_written_twice {
    assert eval unchanged(x: [1, 2]) == [delta<dict<i64, i64>>()]
    assert eval unchanged(x: [1, 2]) != []
}
```

The 7 arrives at 0us and leaves its window at 3us. The window ticks then
with no delta, so its recording has one tuple. The dictionary ticks with
it, and its delta names no updated key, so its recording has two:

| Time | Window's delta | `collect` records | Dictionary's delta | `grouped` records |
| --- | --- | --- | --- | --- |
| 0us | 7 | A tuple | `updated: {1: 7}` | A tuple |
| 3us | None | Nothing | Names no change | A tuple |

`unchanged` writes a delta naming no change in both cycles. The first makes
the dictionary valid, and is recorded. The second is no tick (TIME-7), and
is not. The dense dictionary trace has a cell at 1us and at 2us, though no
cycle need run then (TST-6). Conformance source is planned, not supplied by
this example.

Accepted illustration, complete module, an eval of a dispatch, of a mesh
and of a service (TST-5). Conformance planned:

```hgl
module examples.eval_targets

abstract struct Instrument { id: str }

struct Share : Instrument {}

struct Option : Instrument { strike: f64 }

dispatch worth(what: atomic<Instrument>, spot: f64) -> f64 { return spot }

impl fn worth(what: atomic<Option>, spot: f64) -> f64 => spot - what.strike

const fn plus(n: i64, rest: result<i64, error>) -> result<i64, error> => ok(n + rest)

mesh sum_to(n: i64) -> result<i64, error> {
    return if n < 1 { ok(0) } else { plus(n, sum_to(n - 1)) }
}

subscribe spot_of(id: str) -> f64

test a_dispatch {
    assert eval worth(
        what: [Share(id: "a"), Option(id: "b", strike: 2.0)], spot: [5.0]
    ) == [5.0, 3.0]
}

test a_mesh {
    assert eval sum_to(n: [3]) == [_, ok(6)]
}

test a_service {
    adaptor fixed serves spot_of { spot_of = {"a": 5.0} }
    bind fixed
    assert eval spot_of(id: ["a"]) == [5.0]
}

test a_dispatch_of_its_own {
    dispatch label(what: atomic<Instrument>) -> str { return what.id }
    impl fn label(what: atomic<Option>) -> str => "option"
    assert eval label(what: [Option(id: "b", strike: 2.0), Share(id: "a")]) == ["option", "a"]
}
```

No function wraps `worth`, `sum_to`, `spot_of` or `label`. The key 3
reaches the mesh one cycle after the eval asks for it (MESH-3), and the
members of 3, 2, 1 and 0 then start in one cycle.

Deliberate rejection, complete module, value code in a test (TST-3):

```hgl
module examples.test_value_code

fn pass(value: i64) -> i64 => value

const fn twice(value: i64) -> i64 => value * 2

test t {
    let a = pass(1)
    let b = twice(a)
}
```

`pass` is a graph. In `t`, outside an `eval`, `pass(1)` is a call of a
graph in value code, and rejects; `twice(a)` would be an ordinary call,
never lifted. `assert twice(2) == 4` and
`assert eval pass(value: [1]) == [1]` are admitted there, and so is
`1 + 2`. `1 +{invalid: .identity} 2`, whose one candidate that takes the
option is temporal (core's OPS-9), rejects the same way. Both reject with
`call.role`.

Deliberate rejection, complete module, an assertion in a helper (TST-3;
TST-22, proposed: `assert.position`).

```hgl
module examples.prices

test lots {
    const fn price(x: i64) -> i64 {
        assert x > 0
        x
    }
    if true { assert price(1) == 1 }
}
```

The assertion in `price` rejects at source, even if the test never
calls the helper. The assertion inside the `if` belongs to the test
and is admitted. Removing `assert x > 0` leaves an accepted test that
checks the price the helper returns. Conformance planned.

Deliberate rejection, complete module, an eval in a function body (RUN-3):

```hgl
module examples.eval_placement

fn pass(value: i64) -> i64 => value

const fn outside() -> i64 {
    let seen = eval pass(value: [7])
    return 7
}

test outer {
    const fn helper() -> i64 {
        let seen = eval pass(value: [7])
        return 7
    }
    assert helper() == 7
}
```

Each `eval` stands in a function body — `outside`'s, and `helper`'s, one
`outer` declares (TST-1) — and rejects with `run.position` where its word
stands (RUN-3); consuming or discarding the trace does not admit it. The
eval belongs among `outer`'s own statements, where
`let seen = eval pass(value: [7])` is written and `helper` may take `seen`
as an argument (TST-16).

Deliberate execution failure (TST-7), bounded declarations. The one
key is ordered but precedes the start by one second. No cycle runs.
ERR-19 proposes the code. Conformance planned.

```hgl
fn pass(x: i64) -> i64 => x
test early_input {
    eval{start: @2026-01-01T00:00:01Z} pass([@2026-01-01T00:00:00Z: 7])
}
```

## Execution-error expectations

- **TST-10.** `assert raises("code")` requires one string literal that is
  an accepted code of the test's module (ERR-16); any other argument
  rejects (`test.raises_code`). Run its block once. A matching escaping error passes only after normal
  cleanup succeeds; then continue after the assertion. Normal completion, a
  different code, or failed cleanup fails the test. Preserve earlier effects.
  Captured errors and returned Err are ordinary data, not escaping failures.

  Codes, each with its primary location:

  - `test.raises_code`: the argument.

- **TST-11.** Assertion/source/build failures, crashes, timeouts, and errors
  raised only during cleanup cannot satisfy raises. A failed nested assertion
  cannot satisfy an enclosing raises. The block has ordinary lexical test
  scope and permits no runtime declarations or special exception mechanism.

## Source-error expectations

- **TST-12.** `# expect-error(category, "code")` is a standalone annotation: a
  line comment of the form `expect_error`, alone on its line. It applies to
  the next physical source line that is not itself an annotation, so several
  may precede one line. Where the documentation comment of a declaration
  (SDOC-1) begins on that line with only spaces, tabs or comments before
  it, the annotation applies to the line the declaration begins on: it
  stands before the
  comment and never between the comment and its declaration, where it
  would leave the comment unattached. A line comment that begins
  `expect-error` after `#`
  and any spaces or tabs, without that form or not alone on its line, is
  invalid metadata (TST-14). The code is read as a string literal and, with
  its category, must be a row of the diagnostic catalog; with the category
  `constraint` it may also be any accepted code of the module (ERR-16), the
  code of a call that an `expect` rejects where it is compiled (FN-20).
  The enclosing named
  test/declaration/import owns the whole rejection case: the one whose lines
  include the annotated line, a helper or test of an unnamed context owning
  its own lines. Reliable source boundaries are required: an item that shares
  a line with another item, a module line, or a context's brace owns no case.
  A file's module line owns the file (TST-18). An unnamed context's header
  cannot own a case, nor can a blank or
  comment line. The file's last line, when no item's lines include it,
  belongs to the item that ends the file, if one does. So do the lines
  between the item's own and that one, where the end of the file cuts the
  item short (TST-13). An annotation that
  applies to a line with no owner is invalid metadata.
- **TST-13.** Exclude all rejection owners from executable source. Check each
  selected owner independently alongside the surviving module; no stubs or
  placeholder overloads are inserted. Every primary diagnostic must match one
  annotation exactly by category, code, file, and the line the annotation
  applies to (TST-12); every annotation must match once. A warning rejects
  nothing (ERR-1) and is not
  matched. Use the primary range's first character and the EOF position's line
  for EOF errors. Where that character or position is inside a text block
  (LEX-25) or a block or documentation comment (LEX-21), on a line after
  the one it begins on, use the line it begins on: no annotation can
  stand inside one. Where it is in the documentation comment of a
  declaration, on whichever line, and an annotation before the line the
  comment begins on applies to the declaration's line (TST-12), use the
  declaration's line. The end of the file is inside a text
  block or comment that it leaves unclosed.
  Notes/messages/order are not match keys. A lexical or syntax
  error belongs to the owner it is inside: within the owner's text, or
  directly after its last token for something missing there. An end-of-file
  error belongs to the item that ends the file, and to no item when an
  unnamed context or text that fits no declaration ends it. Every other
  lexical or syntax error is the surviving source's (TST-14). Text that fits
  no declaration, after a whole item on its line, is not inside the item,
  and neither is a comment after a whole item, closed or not; comments after
  an item that is itself cut short by the end of the file are. After an item
  that is not whole such text is inside it: the error at its first token is
  the item's, for what is missing there, and that the rest fits no
  declaration is no second error. Every other
  error that checking an owner alongside the surviving module reports is
  that case's, wherever it is located.
- **TST-14.** Invalid metadata, ambiguous boundaries, or surviving-source errors
  prevent execution. A rejection mismatch fails that case while other valid
  cases continue. Named selectors include rejection tests; declaration-owned
  cases always run, and a case an integration test owns goes with its test
  (TST-17). A module's named tests, the examples of its
  documentation comments among them (SDOC-9), are a run's cases where the
  run is given the module's source. Those of a module the compiler
  supplies, `core` where its source is not given, are neither checked nor
  run. A selector is a test's name, alone or as
  `module.path::name`; a bare name selects that test in every module.
  Unknown selectors reject. Report executed/rejected counts
  separately; omitted cases, empty output, crashes, and infrastructure failures
  cannot prove conformance.
  All other processing that gives source meaning, past its text and syntax,
  excludes the rejection owners of all the source compiled together
  (TST-13): to check or document it, to generate code from it, to build it
  or to run an application of it. It checks every rejection case (TST-12)
  of that source, those that integration tests own among them. An error
  that an annotation matches rejects nothing. A file fails where it holds
  invalid metadata, an annotation that no error matches, or the owner of a
  rejection case with an error that no annotation matches. A file that fails
  rejects its module or application, and every program that has the file
  among its own. Only a run of tests reports the cases as conformance
  evidence (TST-15). Processing that reads only text or syntax, such as
  formatting, reads an annotation as a comment.
- **TST-15.** Success requires every selected executable and required rejection
  case to pass. A rejection-only run is valid. A run with no cases succeeds
  and supplies no conformance evidence. Report each selected case's identity,
  kind, and outcome;
  declaration-owned identities include original file and owner-start line.
- **TST-18.** An annotation that applies to a file's `module` line (TST-12)
  makes the file the owner of one rejection case. Every
  line of the file is the owner's, and every annotation in the file belongs
  to that case: no item of the file owns a case of its own. The file is left
  out of the surviving module and checked alongside it (TST-13). The
  file's whole text is the owner's, so every lexical or syntax error in
  the file is that case's, an end-of-file error among them, whatever ends
  the file. TST-13 gives such an error to an item, to no item or to the
  surviving source only in a file that owns no case.
- **TST-19.** An application's `application` line (UNIT-14) is a
  module line in TST-12 and TST-18. Annotated, it makes the application's
  file the owner of one case.
- **TST-20.** Where a file that owns a case (TST-18) is checked
  alongside the surviving source, an error that the diagnostic catalog
  locates in every such file but one (`module.duplicate_unnamed`,
  `module.duplicate_part`, `application.duplicate_path`) is reported
  once, at its place in the owner's file, however many surviving files
  it collides with. No surviving file reports it: the surviving source is
  accepted without the owner, so none of its files is one too many.
- **TST-21.** A case that a file owns (TST-18) is declaration-owned. It
  always runs (TST-14), and its identity is the file and the line of its
  module line, the owner-start line (TST-15).
- **TST-23.** Proposed: the surviving module that a rejection case is
  checked alongside (TST-13, TST-18), which is the surviving source of
  TST-14 and TST-20, is all the source compiled together, less every
  rejection owner: each module and application, whether or not a `use`
  connects it to the owner's. Each application is still a program of its
  own there (UNIT-14), and which modules a program has is unchanged
  (GEN-39d). TST-24 says which named tests are part of that source.
- **TST-24.** Proposed: the source that a rejection case is checked
  alongside (TST-23) holds every named test that owns no case, selected or
  not, integration tests and the examples of documentation comments
  (SDOC-9) among them, but for those of a module the compiler supplies
  (TST-14). It holds the same tests in a run of tests and in all other
  processing that gives source meaning (TST-14), with one exception: to
  generate code, to build or to run an application, it holds no example.
  None is checked there, and no candidate that one declares (TST-1) takes
  part in a case, so a change to an example changes nothing that is built
  (SDOC-6). So a case that two of them check has the same outcome in both,
  where no example decides it and neither finds an error in the surviving
  source. All of that processing checks the tests its source holds, and only
  a run of tests runs any. An error that one has with every owner left out is
  the surviving source's, and one that an owner causes in a test, an
  example among them, is that case's (TST-13).
- **TST-25.** Proposed: outside a run of tests, a file that fails (TST-14)
  also rejects the processing of everything else compiled together, an
  application whose program does not have that file included.

Proposed/reviewed rejection illustration, complete module:

```hgl
module examples.rejection

# expect-error(type, "rolling_window.size_kind")
fn invalid(value: rolling_window<f64, 5m, 3>) { when {} }

test survives { assert true }
```

The function is checked for rejection; survives runs. The expected error is
located at the mixed-kind minimum. No executable conformance is claimed here.

Accepted illustration, a module and an application that does not import it,
compiled together (TST-14). Conformance planned. The module:

```hgl
module examples.unrelated_case

# expect-error(type, "type.mismatch")
const fn wrong() -> i64 => "one"

export const fn one() -> i64 => 1
```

The application:

```hgl
application examples.unrelated_application

fn started() -> i64 => 1

eval started()
```

To check or document the two files together, to generate code from them or
to build them leaves `wrong` out. Its error matches the annotation, so the
source is accepted. To run the application does the same, and the run's
output is one record, of `1` (RUN-1).

Illustration, the same two files. Were the body of `wrong` the number `1`,
no error would match, and the module's file would fail. Accepted (TST-14):
the module is rejected, so to check the two files rejects. Proposed
(TST-25): to run the application rejects too, though the module is no part
of its program.

Proposed illustration, a case that a file with no `use` decides (TST-23).
Conformance planned. Two files are compiled together. The module:

```hgl
module examples.shared_path

export const fn one() -> i64 => 1
```

The application:

```hgl
# expect-error(module, "application.duplicate_path")
application examples.shared_path

fn started() -> i64 => 1

eval started()
```

The application's file owns the case (TST-19), and no `use` connects it to
the module. The module is in the source the case is checked alongside, so
the error is reported and the annotation is matched. Checked only alongside
the modules that a `use` connects to it, the file would report no error,
and the case would fail.

Proposed illustration, complete module, a test and an example outside a run
of tests (TST-24). Conformance planned.

```hgl
module examples.test_outside_run

/**
Give one.

Examples:
    ~~~hgl
    assert one()
    ~~~
*/
export const fn one() -> i64 => 1

test fails { assert one() == 2 }
```

The example's assertion is no `bool` (TST-4). To check or document the
module reports that error and rejects. To generate code from it or to build
it does not, and accepts the module. `fails` is checked in each and run in
none. Were its assertion `assert one()` too, each would reject.

Proposed illustration, complete module, an error that an owner causes in an
example (TST-24). Conformance planned.

```hgl
module examples.owner_breaks_example

/**
Name the candidate that a call selects.

Examples:
    ~~~hgl
    let n: i64 = 1
    assert both(n, n) == "first"
    ~~~
*/
operator both<A, B>(a: A, b: B) -> str

impl const fn both<T>(a: T, b: any) -> str => "first"

# expect-error(type, "type.mismatch")
impl const fn both(a: any, b: i64) -> str => 2
```

With the second candidate left out, the example is sound. Checked alongside
it, the second candidate has the error in its body, which the annotation
matches, and makes the example's call ambiguous (`operator.ambiguous`,
GEN-5). No annotation matches that error, and it is the case's, so to check
or document the module rejects. To generate code from it or to build it does
not report the error, and accepts the module, as it does where the example's
fence is `hgl no-run` (SDOC-9).

Proposed illustration, complete module, a case that an example's candidate
decides (TST-24). Conformance planned.

```hgl
module examples.example_decides_case

operator both<A, B>(a: A, b: B) -> str

impl const fn both<T>(a: T, b: any) -> str => "first"
impl const fn both(a: any, b: i64) -> str => "second"

/**
Give one.

Examples:
    ~~~hgl
    impl const fn both(a: i64, b: i64) -> str => "third"
    assert both(one(), one()) == "third"
    ~~~
*/
const fn one() -> i64 => 1

test crossed {
    let n: i64 = 1
    # expect-error(operator, "operator.ambiguous")
    assert both(n, n) == "second"
}
```

The example's candidate is one for every test of the module (TST-1), and in
`crossed` it outranks the other two (GEN-5e). So to check or document the
module no error matches the annotation, and the module rejects. To generate
code from it or to build it leaves the example out: the call is ambiguous,
the annotation is matched, and the module is accepted.

Accepted illustration, declaration fragment of a module, a documented
constant (TST-12):

```hgl
# expect-error(type, "constant.failure")
/** A constant whose division has a zero divisor. */
export const ZERO: i64 = 7 // 0
```

The annotation applies to the constant's line, where the failure is
reported, and the constant owns the case. Written between the comment and the
constant, the annotation is a comment there: the documentation comment is
unattached (`doc.unattached`, SDOC-1).

Proposed/reviewed illustration, declaration fragment of a module, a
documentation comment that follows another comment on its line (TST-12,
TST-13). The code is a proposed row of the catalog (SDOC-11, category `name`):

```hgl
# expect-error(name, "doc.unknown_key")
/* note */ /** Summary.
Args:
    typo: Input.
*/
fn f(value: i64) -> i64 => value
```

Only a comment stands before the documentation comment on its line, so
the annotation applies to the `fn` line, not to the line it stands
before. The error is reported at `typo`, inside the documentation
comment, and is matched at the `fn` line too: `f` owns the case. Written
directly before `fn`, the annotation would leave the comment unattached.

Accepted illustration, declaration fragment of a module, an error on a
line inside a text block (TST-13). The block is malformed (LEX-25, parse
phase), so the source is shown as text:

```text
# expect-error(parse, "string.malformed_text_block")
const UNDER_INDENTED: str = """
    first
  under
    """
```

The error is reported on the `under` line, which is indented less than
the closing delimiter. An annotation written there would be the block's
text. The error is matched at the line the block begins on, and the
constant owns the case.

Accepted illustration, the end of a file, an unclosed comment (TST-12,
TST-13). The function is the file's last item, and a line break follows
its line:

```text
# expect-error(parse, "comment.unclosed")
# expect-error(parse, "syntax.expected_token")
fn open() { /* never closed
```

The comment is unclosed where it opens (LEX-2), and the function's `}` is
missing at the end of the file, on the line after. The end of the file is
inside the comment, so that error is matched at the line the comment
begins on. The end of the file cuts `open` short, and `open` owns both
errors.

Proposed/reviewed illustration, the same file (TST-12, TST-13). Had the
comment opened on a line of its own under `fn open() {`, the annotations
would stand before that line, which is `open`'s too. After a whole item,
as in `const A: i64 = 1 /* never closed`, the comment is not inside the
item, and its error is the surviving source's (TST-14).

Proposed/reviewed illustration, declaration fragment of a module, a wrong
token where something is missing (TST-13):

```text
# expect-error(parse, "syntax.expected_token")
fn f(x: i64) -> 5 => x

# expect-error(parse, "syntax.expected_token")
const LIMIT: i64 = )
```

The type of `f` is missing after `->`, and the value of `LIMIT` after `=`.
Each error is reported at the token that stands there instead, and each
item owns its error. That `=> x` fits no declaration is no second one. In
`fn f(x: i64) i64 => x` the error at the second `i64` is `f`'s too, since a
function needs a body there. In `operator g(x: i64) i64` it is the
surviving source's (TST-14): `operator g(x: i64)` is whole.

Accepted illustration, a module of two files that share a part name
(TST-18, UNIT-1). One file:

```hgl
module examples.shared_part part curves

export const FLAT: f64 = 0.0
```

The other:

```hgl
# expect-error(module, "module.duplicate_part")
module examples.shared_part part curves

export const STEEP: f64 = 1.0
```

The annotation applies to the second file's `module` line, so that file
owns the case. The first file is the surviving module, and is accepted.
The second is checked alongside it, and the duplicate is that case's
error. Annotated in both files, neither
would survive, and each case would fail: checked alone alongside nothing
that shares its part name, a file reports no duplicate. A second unnamed
file is written the same way, with `module.duplicate_unnamed`. Had the
second file ended in `test {` with no line break after it, and a second
annotation stood before that line for `syntax.expected_token` (parse
phase), the missing `}` at the end of the file would be the same case's
second error, though an unnamed context ends the file.

Accepted illustration, the same two files (TST-20). The error is located
at the second file's part name, whichever file's path sorts first, and
the first file reports none.

Accepted illustration, an application whose path is a surviving module's
(TST-19, TST-20, UNIT-14). The module `examples.two_parts` has two files,
headed `module examples.two_parts part a` and
`module examples.two_parts part b`. A third file:

```hgl
# expect-error(module, "application.duplicate_path")
application examples.two_parts

fn started() -> i64 => 1

run started()
```

The annotation applies to the `application` line, so the file owns the
case, and the two-part module survives. Checked alongside it, the file
reports one error, at its own path. Neither surviving file reports one,
though with no owner the catalog locates the error in two of the three
files.

## Core boundary

Core owns portable runtime cases, fixtures, replay/record, and host observations.
The compiler owns source admission and the runner. Language-only fixture
packaging is tracked outside this document.
