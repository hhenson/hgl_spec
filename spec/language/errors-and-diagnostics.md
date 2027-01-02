# Errors and diagnostics

Status: agreed result, lookup, child-read (ERR-14), fallible-call (ERR-15),
nullable-read (ERR-12), capture, structured-error, error-code registry
(ERR-16), and failure-report (ERR-17) contracts. A catalog
row whose condition begins "Proposed:" is a proposed code for an agreed
rejection, and a sentence that begins so is proposed. Codes for proposed features apply only within those proposed
profiles. ERR-18 and ERR-19 propose diagnostic codes.

## Grammar

```ebnf
result_constructor = ( "ok" | "err" ), "(", expression, ")" ;
tag_test = ( "is_ok" | "is_err" ), "(", expression, ")" ;
error_constructor = "error", "(", error_argument, [ ",", error_argument ],
                    [ "," ], ")" ;
error_argument = ( "message" | "code" ), ":", expression ;
capture_call = "capture", [ capture_option ],
               "(", ( IDENTIFIER | qualified_name ),
               { ",", argument }, [ "," ], ")" ;
capture_option = "{", "restart", ":", expression, [ "," ], "}" ;
error_codes_decl = "errors", "{", [ NL ], STRING_LITERAL,
                   { ",", [ NL ], STRING_LITERAL }, [ "," ], [ NL ], "}" ;
```

`result_constructor`, `tag_test`, `error_constructor` and `capture_call` are
each a `postfix_expr` of the [expression grammar](expressions-and-bindings.md):
a call whose callee is the name written. `argument` is that grammar's call
argument. The failure of an ordinary result is raised by a place that
reads it as its plain T (ERR-5, ERR-15). `error_codes_decl` is a `declaration` of the
[module grammar](units-and-names.md) and no expression (ERR-16).

## Rules

- **ERR-1.** Distinguish source rejection, execution failure, ordinary result
  data, and test/infrastructure failure. Messages add context; a stable code
  identifies a catalogued condition. A warning does not reject valid source.
  Where the conditions of two codes hold of one fault, the code is that of
  the narrower condition, the one whose every case is a case of the
  other: two tests of one name are `test.duplicate_name` and not
  `name.duplicate` (TST-2), and a `yield` time of the wrong type is
  `yield.time_type` and not `type.mismatch`. So `syntax.expected_token`,
  `name.unknown`, `name.duplicate`, `type.mismatch`, and
  `operator.no_candidate` are each given only where no narrower condition
  holds.
- **ERR-2.** `result<T,E>` owns exactly one tagged payload: a success owns one
  T, a failure one E. `ok(value)` constructs a success and `err(value)` a
  failure. Each takes one argument by position and no generic argument, and
  evaluates it once. Both type arguments come from the complete
  `result<T,E>` its place expects: `value` is read as that T for `ok` and as
  that E for `err`. Where the place expects no complete result type the
  constructor rejects (`result.context_type`), and a payload that is not of
  its side's type rejects as any value does (EXPR-5). Equality requires both
  payload types' equality and compares tag then selected payload. This adds
  no ordering/hash. Temporal outcomes publish atomically, including repeats.
- **ERR-3.** `is_ok(value)` and `is_err(value)` take one `result<T,E>` by
  position and give a `bool`; any other type rejects. An immutable result
  binding, a `let`, a parameter, or an iteration binding, gains its tag fact
  from a direct `is_ok`/`is_err` guard on it by its name: where `is_ok` holds
  it is a success and where it does not a failure, and `is_err` the reverse.
  `binding.value` is the T and `binding.error` the E; `.value`/`.error`
  requires the matching fact, and without it, or on what is no such binding,
  rejects (`result.required_variant`). Track
  negation, short-circuit paths, terminating branches, and merges. A fact
  holds at a read where every path that reaches the read has proved it:
  after an `if` each of whose branches returns under `is_err`, the
  binding is a success, and one path that proves nothing leaves it
  unproved. A block hands on what it proved. A loop's body, which may run
  no times, proves nothing after the loop, and a `while` is left only
  where its condition does not hold, which is proved after it. What
  follows a `switch` counts as reached through each case that does not
  return and, where the cases leave a value out, through that value, as
  CTRL-11 counts it for a `var`, though such a value fails the `switch`
  (CTRL-6). That path proves only what the selector proves of it. A saved bool,
  alias, fresh expression, or mutable var supplies no retained fact. Tag facts
  grant no temporal validity or modification fact. In composition a test of
  a connection is an ordinary lifted call (FN-6): it gives a connection of
  `bool` and no fact, but where the test is settled as the graph is built
  (EXPR-34, conditions 8 and 9). A test `x is S` proves a struct's
  type along the same paths (EXPR-34).
- **ERR-4.** `error(message: text, code: optional_code)` owns a required string
  message and optional string code, each given by its name: `message` is a
  `str`, and `code` a `str?` that is null when omitted. A `code` written
  as a string literal is an accepted code of its module (ERR-16). `.message` is the
  `str` and `.code` the `str?`. `.context` is a read-only nullable record of
  `.node: str`, `.phase: str`, one of `"evaluate"`, `"start"`, and `"stop"`,
  and `.evaluation_time: datetime`; a constructed error has none.
  Equality excludes provenance. On first
  graph failure, attach original node identity, phase, evaluation time, and
  the place of the operation that failed (ERR-17);
  propagation/capture preserve them. `.context` gives the first three.
  A node's display name is not a stable
  code. A nullable code or context read where a value is expected is read
  as ERR-12 says.
- **ERR-5.** An ordinary result given where its T is expected gives a
  success's T, and raises a failure (ERR-15). This rule says what raised
  means. In a
  value function that gives a `result<U,E>`, a `result<T,E>` of that same E
  raises its failure as the function's: the function gives that E as its
  failure. In a `when` only a `result<T,error>` raises, and the node fails.
  In a value function whose result is not a `result<U,E>`, one that gives
  an `i64` or gives nothing, only a `result<T,error>` raises too, and its
  failure is an execution failure (ERR-1), as an index outside a list is
  (EXPR-7): the function need not declare that it can fail. In a source's
  body only a `result<T,error>` raises, and its failure fails the source,
  as it fails a node in a `when`. In a lifecycle hook, in value code
  evaluated where a graph is built (ERR-15), and among a test's or an
  application's statements, only a `result<T,error>` raises, as a failure
  of that phase (RUN-4), and a null read there (ERR-12) fails that phase
  so too. Any other result given where its T is
  expected rejects (`result.propagation_type`): in a function that gives a
  `result<U,E>`, one of another E, and elsewhere one whose E is not
  `error`. So does an operand of an operator that is left with no candidate
  for that reason, with this code and not `operator.no_candidate` (GEN-5,
  condition 3); GEN-58 proposes what is reported where that reason rules
  out more than one candidate or choice. A null read (ERR-12) never
  rejects so: in a function that gives a `result<U,E>` whose E is not `error`, no E holds it, and it is
  an execution failure there, as it is in a function whose result is not
  a `result<U,E>`. No success output is written; completed effects stand.
  A node that returns Err as result data does not fail: the Err is an
  ordinary tick (ERR-2). An evaluation failure that escapes every capture
  ends the run (ERR-7, ERR-8), and is the failure the run reports (ERR-17).
  Evaluation stops at once: a node of the same
  rank may have run already, their order being unspecified (TIME-2), no node
  of a higher rank runs in that cycle, and no later cycle runs. From a child
  graph the failure is its host's too: no node of a higher rank than the
  host runs in the graph around it. Another member of the same `map` may
  have run already, and may still finish (core's MAP-12). Normal
  teardown still runs the `stop` hooks of the nodes that started (RUN-4),
  which see the writes completed before the failure, each read guarded as
  TIME-5 says.
- **ERR-6.** Brackets on an ordinary or atomic dictionary are a strict
  point-in-time read: absence fails (`value.missing_key`). Core's
  `get(dictionary, key)` is the read that can fail and says so (ERR-15).
  Where it gives an ordinary value, its place takes the result, whose
  failure has that code, or the value, raising it, or a null for an
  absent key; a `let` that writes no type holds the result, and that
  binding, used where a V is expected with no test, gives its value or
  raises its error. A lifted `get` gives a connection, and so does a
  `let` of one that writes no type: a place takes either as ERR-15's
  table says. No other function is the strict read. Core's
  [indexing contract](https://github.com/hhenson/hgl_core/blob/main/spec/indexing-and-members.md)
  gives what `get` reads of a dictionary, and its fallback form (IDX-4).
  Explicit nullable annotations follow TYPE-14; this lookup contract adds no
  null-return suppression.
- **ERR-14.** A child of a type with children (TIME-9), `parts[i]`, is an endpoint (TIME-1),
  and an endpoint becomes a value only where a value is required of it:
  as an operand, as an argument a parameter takes as a value, in a
  `return` or an assignment that writes a value, in a binding that
  writes a type, or in a hook's
  `var`, which is a place for a value: `var entry = parts[i]` reads the
  child where it is written. A `return` or an assignment that passes
  its input on (TIME-7) requires none: it publishes the delta the
  endpoint received and reads nothing, and where there is no delta it
  writes nothing and fails nothing. A graph's `var` denotes a connection and
  reads nothing (EXPR-4). A `let` that writes no type,
  `let entry = parts[i]`, requires none and holds the
  endpoint: the index or key is evaluated at the `let`, once, and each
  one on a longer path (`rows[i][j]`), so a later assignment to `i` does
  not change what `entry` holds; the child itself is not read there and
  nothing of it fails there, whereas an index or key expression that
  fails itself, `parts[1 // z]`, fails at the `let`. `valid(entry)`
  and the other operations of an endpoint take it, and a later use of
  `entry` that requires a value reads it then. It holds a whole input as
  it holds a child: after `let held = book`, `held` is the endpoint
  `book`, `valid(held)` asks it, and `return held` passes it on (TIME-7)
  or designates it (FN-16) as `return book` does. A child reached
  through the name, `held["a"]`, is the child `book["a"]`, and a read of
  it requires that child's admission (TIME-1), which the `let` does not
  give. It holds a whole `ref` parameter and a `signal` so too: a use of
  the name that requires a value rejects at that use, as the parameter's
  own name does there (FN-16, TYPE-12). The two names are one endpoint,
  so a guard of its validity on either, `valid(book)` or `valid(held)`,
  holds for both. A null test and the tag of a result hold for the name
  that was tested (ERR-3, ERR-12): after `let held = quote`,
  `is_ok(quote)` proves nothing of `held.value`. `var held = book`, and a
  `let` that writes a type, read `book` whole. Where a value is required
  and the read is checked when it runs (TIME-1), it is a read that can
  fail: it gives the child's value, which is null for an optional child
  that TIME-9 reads as null, or, for any other child that is not valid,
  the failure of an `error` whose code is `value.unset_read`, and it
  takes its form from the place that requires it as a call that gives
  `result<T, error>` does (ERR-15), T the child's type. Where the place
  expects `result<T, error>` it gives `ok` of the child's value, or the
  `err` of that error. Where it expects `T?` it gives the value, or null
  for a child that is not valid. Where it expects the T it gives the T,
  null for an optional child that TIME-9 reads as null, and any other
  child that is not valid fails the read with `value.unset_read`: in a
  `when` the node fails, as a raised failure makes it (ERR-5). An entry
  at a constant key, or a position of an unsized list at a constant
  index, that `all_valid` of its parent admits is such a read (TIME-1):
  under `all_valid(book)`, `book["a"]` for a key the book has not, or
  whose entry is not valid, gives the `err`, the null or the failure, as
  `book[key]` does. A read of a
  struct, a tuple or a fixed list whole that is checked when it runs,
  `rows[i]`, takes its form the same way, for one that is not all valid
  (TIME-1), though a field or a position of it is valid, and so does a
  read of an unsized list whole with a position that holds no
  value, where its element type has no value for that (TIME-1), a read of
  a dictionary whole with an entry that is valid and not all valid
  (TIME-1), and a read
  of a window's value before it is `all_valid`, T being the `list<V>` it
  reads as (TYPE-11). So does `delta_value` of any endpoint (TIME-9), T
  being its `delta<T>`: where the place expects `result<delta<T>, error>`
  it gives `ok` of the delta, or `err` coded `value.unset_read` where the
  endpoint has no delta in the cycle; where it expects `delta<T>?` it
  gives the delta, or null where there is none; elsewhere it gives the
  delta, and the read fails with that code where there is none. A
  `signal` has no delta in any cycle, modified or not, and a read of one
  rejects (`delta.unsupported_shape`, TYPE-16). An unmodified endpoint
  has no delta. A valid input counts as modified when its branch
  starts, even without a publication (CTRL-2). Among endpoints that
  admit a delta read, only a window can be modified without a delta.
  This happens at a sample, even on a coincident arrival, and when a
  value leaves a duration window without an arrival (TYPE-11). Its
  parent is modified and its delta omits the update for that child
  (CTRL-2). A modified endpoint of any other type that admits the
  read gives `ok` in the `result` form.
  `removed_value` of a window is read only where its place expects
  `result<V, error>`, or `result<V, error>?`, which takes the result
  whole (ERR-15), V the window's value type. At a sample or where
  no value left it gives an `err` coded `value.unset_read`. A reader
  already following the window gets `ok` of the value that left in
  the cycle, even when another reader samples it (TYPE-11).
- **ERR-15.** A function that can fail declares `result<T, error>` as its
  result. What its place makes of that result turns on whether it is an
  ordinary value or a connection.

  This paragraph is of an ordinary value alone. It takes its form from
  its place wherever it is given (EXPR-5): what a call of the function gives, what
  a call of an operator, by its name or by its symbol, gives where its
  selected candidate gives `result<T, error>`, and a result value that a
  binding holds. A place that expects T or `T?` is met by such a candidate as by one that gives T
  (GEN-5), so it selects no policy: the configuration does (EXPR-12), and
  the place chooses the form of the result. Where the place expects
  `result<T, error>`, or `result<T, error>?`, which takes a result as any
  nullable type takes its value (TYPE-14), the result is given itself.
  Where it expects T, it
  gives a success's value, and a failure's own error is raised, where
  raising is admitted (ERR-5). Where it expects `T?`, it gives a success's
  value, or null for a failure, whose error is not kept.
  An operand of an operator expects the T where the operator's candidates
  take one: `checked(value) + 1` adds to the value or raises. Where a
  candidate takes the result itself, as `==` and `!=` of two
  results do (ERR-2), that candidate is selected and the operands are
  given whole: `left == right`, of two `result<i64, error>`, compares tag
  then payload, and raises nothing. Where one candidate is admitted by
  more than one choice of which operands to give whole and which to take
  the T of, and no choice takes fewer than the others, nothing chooses
  between them: the call rejects (`operator.ambiguous`), and the
  candidate's own conditions are what say which it means. Between two
  candidates that both admit the call, the one that takes the T of fewer
  operands is selected (GEN-5, R1): given two
  `result<i64, error>`, a candidate that takes `(result<i64, error>, i64)`
  is selected over one that takes `(i64, i64)`, as one that takes both
  whole is over either. Candidates that take the T of as many are ranked
  as any are (GEN-5), and tie where that ranks them equal. Compared
  with `null`, where T is not nullable, it expects the `T?`:
  `checked(value) == null` tests for a failure. Where T is nullable that
  place expects T, and takes the T form: the comparison is of a success's
  value, and a failure is raised. What a member or an index is read from,
  a condition, the selector of a `switch`, and what a `for` iterates each
  expect the T too, but for
  `.value` and `.error` read from a result, which are the result's own
  (ERR-3), and for a member or an index that selects among candidates,
  where the parameter of the one selected gives the form (GEN-19g). Where nothing gives the place a type, a `let` that writes none
  among them, the result is held whole: `let outcome = checked(value)`
  binds the `result<i64, error>`, which `outcome + 1` then takes as its
  `i64`, `outcome == null` as its `i64?`, and `is_err(outcome)` as itself;
  `let price: i64 = checked(value)` binds the `i64`. Where T is itself
  nullable, a place that expects T takes the T form: a null there is a
  success's value and never a failure. Where T is a nullable `U?`, a
  place that expects the U takes the T form and then reads it (ERR-12):
  a failure's own error is raised, and a success that holds null fails
  the read with `value.null`. A place that expects any other type
  rejects as a value of another type does (`type.mismatch`).

  The rest of this rule is of a connection, in composition, which its
  place does not read. It may be a temporal
  parameter, what a temporal or a lifted call gives (FN-6), or what a
  binding holds. With T an ordinary type that is not nullable, a place
  takes it as this table says:

  | Connection given | Where T is expected | Where `T?` is expected | Where `result<T, error>` is expected | Where `result<T?, error>` is expected |
  | --- | --- | --- | --- | --- |
  | T | The connection itself | Its value | A success holding its value | Rejects |
  | `T?` | Rejects | The connection itself | Rejects | A success holding its value, a null included |
  | `result<T, error>` | Rejects | A success's value; null for a failure | The connection itself | Rejects |
  | `result<T?, error>` | Rejects | A success's value, a null included; null for a failure | Rejects | The connection itself |

  Each success here is the one `ok` of that connection gives. A
  connection of T given where `result<T?, error>` is expected is not
  widened first and then made a success: `ok(x)` is written there, whose
  operand takes the T as a `T?` (ERR-2).
  A place that expects `result<T, error>?` takes a connection of
  `result<T, error>` whole. Each rejection is made where the program is
  compiled (`type.mismatch`), though no failure or null would ever be
  published. As an argument of an operator, or against the output asked
  of one, a connection that does not fit rules out the candidate instead
  (GEN-5c, GEN-5d).

  The places are an argument of a temporal or a lifted call, one that a
  pack or a `capture` passes on among them; a binding that writes a
  type, and an assignment to a place that has one; a graph's return; a
  field or an entry (TYPE-5, EXPR-8, EXPR-9); a condition or a selector
  (CTRL-13, CTRL-15); what a member or an index is computed from, a
  result or the nullable of an atomic payload (EXPR-7); and the operand of
  `ok`, which takes the payload type its place gives (ERR-2): `ok(p)` of a
  connection of `i64?` rejects for a `result<i64, error>`. A comparison with
  `null` takes the nullable. A `let` that writes no type holds the
  connection whole.

  Selecting a structural child through a nullable, `quote.bid` of a
  connection of `Quote?`, is no such place: it asks for no `Quote` and
  reads no payload. The child is a connection of its own type and may be
  given on while the nullable holds null; a value read through that null
  still fails (TIME-9). `.value` and `.error` are the result's own, and
  each needs its tag fact (ERR-3).

  What the place takes ticks in each cycle in which the connection given
  ticks, and is valid while that one is, but for the two cases below. So a
  failure taken as a `T?` is a valid null, which keeps no error, and a
  result that loses its value leaves the `T?` with none. A T taken as a
  `T?` is passed on as it is, whole or not: a `Quote` whose `bid` alone is
  valid is a `Quote?` whose `bid` alone is.

  - *A T made a success*, by its place or by `ok(value)`. A result is
    atomic (TYPE-13), so a success holds a whole T. A T is whole where it
    is valid and TIME-1 gives a whole value at every depth; a window in it
    is whole where it is `all_valid` (TYPE-11). So a T is not whole while
    a required field of a `Quote` is not valid, nor while a child,
    optional or not, is valid and is itself not whole. An optional child
    that is not valid is null in it, a dictionary's entry that is not
    valid is left out, and a position of an unsized list that holds no
    value is as TIME-1's table reads it: NaN for an `f64`, null for a
    `V?`. Where that table gives no value for a gap, as for an `i64`, the
    T is not whole: any success held is cleared, and the conversion raises
    no failure.

    The success ticks in the cycle in which the T first is whole, or is
    whole again, and then in each in which the T ticks and is whole.
    It is not valid before the first of these. Once the T is not valid or
    not whole, the result is cleared: it is not valid and holds no
    success. A later partial value alone does not bring it back; the next
    whole T does.

    The payload type of either success may itself be nullable, a `U?`.
    A null the operand holds is whole and gives a success that holds
    null. An invalid operand gives no success. Loss of validity clears
    the result.

    For a struct, both `ok` and the implicit success require `all_valid`
    of the operand (TIME-9). If `ask` clears while `bid` remains valid,
    the `Quote` stays valid. Neither result is valid while the required
    `ask` is missing. A lifted value function would skip the call and keep
    its last result (FN-11, FN-12).
  - *A success taken as the `T?` of a collection or a structure.* The
    result ticks for each success, an equal one included (ERR-2). The
    `T?` keeps its temporal form (TYPE-9), and each success is written to
    it whole, which gives its tick
    and its delta (TIME-7). So a set equal to the one held, or an empty
    list or dictionary after an empty one, is no tick of the `T?`. The
    first empty one ticks, as does an empty one after null (TYPE-9). Each
    position, field and entry follows TIME-7 in the same way, at every
    depth: a `dict<i64, set<i64>>?` given an equal dictionary again does
    not tick, for no set in it changes. An equal scalar or atomic value,
    alone or as a position, a field or an entry, and a second null are each
    published again.

  A graph that needs the T gives the result or the nullable whole to a
  node, whose handler reads it as an ordinary value and says what a
  failure or a null does. Core has three such nodes (core's
  [filters](https://github.com/hhenson/hgl_core/blob/main/spec/value-filters.md)):
  `ok_value(r)` publishes the value of each success, `err_value(r)` the
  error of each failure, and `not_null(p)` each value that is not null.
  What each drops is no tick, and its output keeps its value.

  A call that is evaluated where the graph is built and gives no
  connection (FN-6, FN-9) takes its form as value code does.
- **ERR-7.** In composition, `capture(callable, args...)` creates a temporal
  error boundary. It names a callable and gives it the arguments its own call
  takes, positional or named, read, checked, and selected as that call's are
  (EXPR-2, FN-4, GEN-5). Where the call returns a reference, itself or
  through a graph, `.value` passes that reference on (FN-7, FN-16): a `ref`
  parameter given it observes each new designation, and an ordinary reader
  samples a valid target on a change of designation and then follows its
  publications (TIME-10). In a value function or a hook it rejects
  (`capture.phase`). What it gives is bound with `let` and read through two
  connections: `.value` retains the normal output type; outputless calls
  expose only `.error`, a connection of `error`, and `.value` rejects there
  (`capture.output_field`). A capture is no value: its name is read only
  as `.value` or `.error`, and given whole anywhere else, another `let`
  included, it rejects (`type.mismatch`). So does the call itself given
  whole as a value: as an argument or a result, or to a `var` or a `let`
  that writes a type. Capture of a call evaluated where the graph is
  built rejects (`capture.phase`). Capturing a node covers its evaluation;
  capturing a graph covers the evaluation failures that leave that subgraph.
  Each such failure ticks its canonical error; before failure the stream is
  invalid, and later success leaves its retained error valid but unmodified.
  A result the callable returns as data, an Err included, is its `.value` and
  no failure.
- **ERR-8.** A failure that `capture` takes ends what it holds, the captured
  part: the graph that the callable is, or, where it is a node, a graph of
  that node alone. A node is captured as a graph that only calls it is.

  1. *The part ends* in the cycle of the failure, with no rollback and no
     retry: earlier writes remain visible. Its evaluation ends as a run's
     does (ERR-5), and then every node of it that started stops, those of
     its child graphs among them, as when a branch is left (CTRL-2). Its
     state, its sources, its clients and its pending wakes go with it, a
     wake due in that cycle among them.
  2. *Everything outside goes on,* in that cycle too. The nearest boundary
     consumes the event once, and `.error` ticks.
  3. *A new part starts* in the next cycle in which an input of the part
     ticks: an argument of the `capture`, or any other connection the part
     takes from around it, a `feed` that it reads among them (SVC-4). A
     connection that the part gives to `ref` parameters alone ticks here as
     a reference does: where they are given a designation that wakes an
     active `ref` parameter, and not where the endpoint designated publishes
     (TIME-10). The new part is made from the same wiring (RUN-4) and starts
     as a branch selected in that cycle does, with fresh state and its
     inputs sampled (CTRL-2). Nothing else starts one, neither time nor an
     input that loses its value, so a part that takes no connection stays
     ended. A new part that fails ends in the same way.
  4. *`capture{restart: false}(callable, args...)`* starts no new part: the
     first failure is the last, and `.error` ticks once. The option is a
     `bool` fixed when the graph is built, as the argument of a `const`
     parameter is (FN-1). Another type rejects (`type.mismatch`), and so
     does a connection (FN-3, `connection.as_constant`). `capture{restart: true}` is the
     `capture` with no option.
  5. *`.value` and `.error`* are connections of the `capture` and outlast
     the part. `.error` keeps the last error. `.value` keeps what it held.
     Where it observed an endpoint outside the part through a reference, it
     goes on observing that one. Where it observed one of the part's own,
     it keeps the value held there, with no tick; the endpoint itself is
     gone, and a reference saved of it designates nothing (TIME-10). A
     value still leaves a window of a duration by its age (TYPE-11). Once
     the result of a new part holds a value, `.value` gives that result, as
     an `if` does at a change of branch (CTRL-13).
  6. *A `capture` lasts as long as the graph it stands in.* One in a
     branch, in a member of a `map` or in another captured part is a new
     one each time that starts, with `restart: false` too. In a member it
     ends the part of that key alone. The failure of one member under
     `capture(map, price, xs)` ends the part, and so every member.

  Construction, start and stop failures escape every capture, those of a
  child started or stopped during evaluation among them, and of a part that
  ends or starts by this rule, and tick no error. Where a `stop` fails as
  a part ends, its other nodes still stop, and the run fails with that
  failure (ERR-17).
  The operation that fails says which phase it is, whatever context its error
  already has (ERR-4, RUN-4).
  A consumer that raises a retained error again (ERR-5) makes a new failure
  event, whose error keeps its first provenance.
- **ERR-17.** A run that fails, and value code that fails outside one (TST-3,
  UNIT-14), reports one failure: the first, in the order of evaluation,
  that no capture takes. The report gives its error, its node and phase
  where it has them (ERR-4, core's CRUN-6), and its place, the file and the
  line of the operation that failed. Every target reports the same failure
  at the same place (RUN-5), but for what condition 2 leaves open.

  1. *Which is first.* Evaluation stops at the operation that fails
     (ERR-5, EXPR-13): what would come after it is not evaluated, and is
     never reported in its stead. Within a body the order is EXPR-2's,
     between nodes that of their ranks (TIME-2), and in wiring the order
     written (FN-3). Towards a node outside it, a child graph has the rank
     of its host.
  2. *Where no rule gives an order,* as between two nodes of one rank or
     two members of one `map` (core's MAP-12), either may fail first, as
     it starts, evaluates or stops, and a report of either is right. The
     operands
     of an expression in a graph can be two such nodes (EXPR-6, FN-6).
     In a value function or a `when` the same expression has one order.
  3. *The line.* An operator is at its symbol, a call at the name it
     calls, and an index at the index. A value read as a T that it does
     not give, a failure raised (ERR-5) or a null (ERR-12), is at the line
     where the expression read begins. An `err` that is data has failed
     nothing yet: the place is where it is raised, not where the error was
     made. An `expect` that is false (FN-20) fails at the call it is
     checked of, and the report names the line of the `expect` as well.
     Anything else that fails, a `switch` that no label matches or a write
     among them, is at the line where its expression or statement begins.
  4. *Core is one operation.* What fails inside a function, a candidate
     or a node of core is at the call outside core that led to it. The
     body of a function that a program gives to core is the program's:
     what fails there is at its own line.
  5. *What has no operation of its own.* A native node, a native source
     among them, and a node that a lifted call of a native or of core
     makes, `a * b` in a graph, are at their call. Where equal calls share
     the node (FN-3), that is the first of them in wiring. A native adaptor
     is at the `bind` that chose it (SVC-11), and a run's bounds
     (core's CRUN-2, CRUN-3) are at its run statement.
  6. *What fails later.* Teardown follows the failure and stops every node
     that started (ERR-5, core's CRUN-6). A `stop` that fails then does not
     take the place of the failure that ended the run. Where nothing failed
     before, the first `stop` to fail is the failure reported. A report may
     name later failures after the first. Under `assert raises` a `stop`
     that fails still fails the test (TST-10).
  7. *A capture* hands on the first failure of the pass it ended, in the
     same order (ERR-7, ERR-8). The place stays with the error, as its node
     and phase do: raised again, the error is reported at the place where
     it first failed. `.context` has no field for the place (ERR-4).

  Accepted illustration, complete module. Conformance planned:

  ```hgl
  module examples.first_failure

  const big: i64 = 9223372036854775807

  const fn total(a: i64, x: i64, b: i64) -> i64 {
      return a * a
          + x // b
  }

  const fn flipped(a: i64, x: i64, b: i64) -> i64 => x // b + a * a

  const fn scaled(n: i64, d: duration) -> duration => n * d

  const fn raised(problem: error) -> i64 {
      let outcome: result<i64, error> = err(problem)
      return outcome
  }

  fn total_node(a: i64, x: i64, b: i64) -> i64 {
      when { return total(a, x, b) }
  }

  fn total_graph(a: i64, x: i64, b: i64) -> i64 => a * a + x // b

  fn total_again(a: i64, x: i64, b: i64) -> i64 {
      let tried = capture(total_node, a, x, b)
      return raised(tried.error)
  }

  fn closing(x: i64) -> i64 {
      state last: i64 = 1
      when {
          last = x
          return 6 // x
      }
      stop { let share = 100 // last }
  }

  fn steps(const d: i64) -> i64 {
      yield 1s: 6 // d
  }

  fn pass(x: i64) -> i64 { when { return x } }

  fn gate(x: i64) -> i64 { when { return 10 // (8 - x) } }

  fn grow(x: i64) -> i64 {
      when {
          if x == 8 { return big * x }
          return x
      }
  }

  fn late(x: i64) -> i64 => grow(pass(pass(x)))

  fn flat(x: i64) -> i64 => late(x) + gate(pass(x))

  fn chosen(open: bool, x: i64) -> i64 {
      let grown = if open { late(x) } else { x }
      return grown + gate(pass(x))
  }

  test first_failure {
      assert total(3, 4, 2) == 11
      assert raises("numeric.out_of_range") { let t = total(big, 1, 0) }
      assert raises("numeric.division_by_zero") { let t = flipped(big, 1, 0) }
      assert raises("numeric.out_of_range") { let t = scaled(big, 5s) }
      assert raises("numeric.out_of_range") {
          let t = eval total_node(a: [big], x: [1], b: [0])
      }
      assert raises("numeric.out_of_range") {
          let t = eval total_again(a: [big], x: [1], b: [0])
      }
      assert raises("numeric.division_by_zero") {
          let t = eval{length: 5s} steps(0)
      }
      assert raises("numeric.division_by_zero") { let t = eval flat([7, 8]) }
      assert raises("numeric.out_of_range") {
          let t = eval chosen(open: [true, _], x: [7, 8])
      }
  }
  ```

  `a`, `x` and `b` are `big`, 1 and 0, so that `a * a` is outside an `i64`
  and `x // b` divides by zero:

  | Evaluated | Failure reported | Its line |
  | --- | --- | --- |
  | `total` | `numeric.out_of_range` | The one with `a * a`. `x // b`, on the next line, is not evaluated |
  | `flipped` | `numeric.division_by_zero` | The one of `flipped` |
  | `scaled(big, 5s)` | `numeric.out_of_range` | The one with `n * d`, whatever core's candidate does within it |
  | `total_node` | `numeric.out_of_range`, of `total_node`, in `evaluate` | The one with `a * a`, in `total` |
  | `total_graph` | Either of the two: `a * a` and `x // b` are two nodes of one rank | The one of `total_graph` |
  | `total_again` | `numeric.out_of_range`, of `total_node`, in `evaluate` | The one with `a * a`, in `total`, and not the one with `return outcome` |
  | `closing`, `x` 0 | `numeric.division_by_zero`, in `evaluate` | The one with `6 // x`. The `stop` hook runs and fails too, and is not the failure reported |
  | `steps(0)` | `numeric.division_by_zero`, of `steps`, in `evaluate` | The one with the `yield` |
  | `flat`, `x` 8 | `numeric.division_by_zero`, of `gate`, in `evaluate`: `gate` is of rank 2 and `grow` of rank 3 | The one of `gate` |
  | `chosen`, `x` 8 | `numeric.out_of_range`, of `grow`, in `evaluate`: `grow` runs in the host of the `if`, of rank 1 | The one with `big * x` |
- **ERR-9.** Required constant failures reject where specified. The
  provider's check of a zone, and its finding of an offset left out, are no
  part of evaluating a constant or a default: they fail at execution
  (LEX-12). Optional folding of executed
  operations must preserve their execution-failure phase. Failure during
  argument evaluation precedes later admission checks. Do not demand cascaded
  diagnostics after an earlier error prevents checking.
- **ERR-11.** Numeric policies prefer representable ordinary outcomes and
  explicit HGL errors over exception mechanisms. NaN, infinity, and an unordered
  comparison outcome are ordinary data, not execution errors or silence. Core
  specifies each policy's error outcome; the policy must not silently convert
  ordinary data into an exception or an error into a successful empty output.
  A policy whose outcome is a `result<T, error>` gives that result whole;
  the form it takes is its place's (ERR-15).
- **ERR-13.** `ok`, `err`, `is_ok`, `is_err`, and `capture` are contextual
  names (LEX-10): as the callee of a call each is the form this chapter
  defines, whatever else is in scope, and the name is free to nothing
  else (`name.duplicate`). No declaration, import alias,
  parameter, or local takes one of them (UNIT-12); a member may (LEX-9).
- **ERR-16.** A module declares the codes of its own failures in one
  block, `errors { "order.lot", "order.price" }`: one or more string
  literals, each a code, the string the literal gives. The block is a declaration of
  the module, in any one of its files and at any place among that file's
  declarations, and is the module's registry; a module that declares no
  code writes no block. A module's accepted codes are the execution codes
  of the catalogue, its registry, and the registries of the modules it
  imports, directly or through their imports. A code is no name: it is
  not exported, not imported, and binds nothing. A module has one block:
  a second, in the same file or in another of its files, rejects, and so
  does a code the block writes twice, a code that is an execution code of
  the catalogue, and a code that a module it imports, directly or through
  their imports, declares (`error_code.duplicate`). The catalogue's
  execution codes, here and among a module's accepted codes, are the
  rows of its table headed "Execution code" and no others. Two kinds
  of code are none of them: one that only its table of source
  rejections or its table headed "Warning code" lists, and one whose row
  in the table of execution codes has a condition that begins
  "Proposed:", until that code is agreed. No module accepts such a code
  unless a block declares it, and a block may. Two modules of which
  neither imports the other may declare the same code, and a module that
  imports both accepts it. A `code` argument of `error(...)` written as a string
  literal is an accepted code of the module it is written in
  (`error_code.unknown`), and so is the code `assert raises` names
  (TST-10) and the code an `expect` lists (FN-20). A code given any other way, by a constant's name, a
  parameter, or another error's `.code`, is not checked, where it is
  written or when the program runs: an error is made with it as with any
  other, and a failure whose code no module accepts fails as any other
  does. An application declares its codes as a module does (UNIT-14); a
  test declares none (TST-1). `errors` is a contextual name (LEX-10): it
  begins this block where it begins a top-level item and `{` follows,
  and is an ordinary identifier everywhere else.

- **ERR-18.** Proposed: a change to a fixed list's size (TYPE-16e)
  has source code `delta.size_mismatch` in category `type` at the
  `size_modified` argument where constant, and execution code
  `value.size_mismatch` where the write fails.
- **ERR-19.** Proposed: an eval input before the resolved start (TST-7)
  has execution code `trace.before_start`.

## Diagnostic catalog

Source categories: `parse`, `name`, `type`, `shape`, `constraint`,
`function-kind`, `phase`, `injectable`, `operator`, and `module`. `build` is
infrastructure and cannot satisfy a source-rejection expectation.

| Category | Code | Condition / primary location |
| --- | --- | --- |
| parse | `syntax.expected_token` | Required token missing; unexpected token, or the end of the file for EOF |
| parse | `syntax.invalid_encoding` | Source is not well-formed UTF-8 (LEX-16); first offending byte |
| parse | `syntax.unexpected_character` | Character begins no token (LEX-16); character |
| parse | `string.unclosed` | String reaches a line break or EOF, or a text block reaches EOF (LEX-2, LEX-25); literal |
| parse | `string.unknown_escape` | Escape outside the admitted set, a `\` before a text block's line break included (LEX-2, LEX-25); escape |
| parse | `string.invalid_escape` | `\u{...}` names no Unicode scalar value (LEX-24); escape |
| parse | `string.malformed_text_block` | Text block breaks LEX-25's layout; offending delimiter or line |
| parse | `comment.unclosed` | Block or documentation comment reaches EOF (LEX-2); comment |
| parse | `number.malformed` | Run that begins with a digit and has the form of no literal (LEX-8, LEX-18, LEX-22); run |
| parse | `number.integer_range` | Integer literal outside its required domain (LEX-7, LEX-23); literal |
| parse | `number.float_range` | Float literal rounds to infinity (LEX-7, LEX-20); literal |
| parse | `duration.invalid` | Run that has the form of a duration violates LEX-13 (LEX-18); literal |
| parse | `tenor.invalid` | Run that has the form of a tenor violates LEX-28 (LEX-18); literal |
| parse | `date_time.malformed` | `@` run matches no temporal form, one with a fraction of more than six digits included (LEX-18); run |
| parse | `date_time.invalid_field` | Date or time field violates LEX-11, other than in the number of fraction digits (`date_time.malformed`), or offset hours or minutes violate LEX-19; literal |
| parse | `date_time.invalid_zone` | Zone name violates LEX-12's source form, an empty component included; literal |
| parse | `date_time.instant_range` | UTC year of the instant of a literal with a written offset is outside 1 to 9999 (LEX-19); literal |
| parse | `doc.unattached` | Documentation comment documents no declaration (SDOC-1); comment |
| parse | `doc.repeated` | Documentation comment before the one a declaration has (SDOC-1); earlier comment |
| module | `module.duplicate_unnamed` | Module has a second unnamed file (UNIT-1); module path of every unnamed file but one (TST-20 where a file owns a rejection case) |
| module | `module.duplicate_part` | Two files of a module share a part name (UNIT-1); part name in every such file but one (TST-20 where a file owns a rejection case) |
| module | `import.misplaced` | Import after a declaration of its file (UNIT-2); `use` |
| module | `import.unknown_module` | No source declares the module (UNIT-2); module path |
| name | `doc.unknown_key` | Proposed: a key of a documentation comment's `Args:` or `Type Args:` section names no parameter, or no generic parameter, of the declaration it documents (SDOC-3), or no setting of the hint it documents (HINT-5); the key |
| name | `import.unknown_name` | Module declares no such name (UNIT-2); imported name |
| module | `import.private` | Imported declaration is not public (UNIT-2, UNIT-3); imported name |
| module | `import.cycle` | Modules import one another (UNIT-3); first import of the cycle |
| module | `application.duplicate_path` | Application's path is also a module's or another application's (UNIT-14); the path in every such file but one (TST-20 where a file owns a rejection case) |
| module | `application.import` | `use` names an application (UNIT-14); module path |
| module | `application.export` | `export` in an application (UNIT-14); `export` |
| module | `application.run_count` | Application with no run statement, or with a second (UNIT-14); the application's path, or the later statement |
| phase | `application.statement` | Statement of an application that is no `inject` of `run_config` or of `global_state`, no call of `put` on the store and no `bind` (SVC-11), or that follows the run statement or precedes a declaration; and any of those in a module (UNIT-14); the statement |
| operator | `application.implementation` | Proposed: a candidate of an operator, of a `dispatch` or of a `mesh` in an application's file, in a test there too (UNIT-14, UNIT-16); the candidate's name |
| operator | `application.operator` | Proposed: an operator, a `dispatch` or a `mesh` that an application's file declares, in a test there too (UNIT-17); its name |
| phase | `cache.input_read` | Proposed: a cache's initializer reads a temporal input (TIME-5, TIME-6); the read |
| phase | `run.position` | Run statement written outside the own statements of a test or of an application (RUN-3): in a module, in an application before a declaration of it (UNIT-14), in a declaration expression such as a const initializer or a parameter or field default, or in a function body, a helper a test declares included; or `run` in a test that is no integration test; the word |
| phase | `assert.position` | Proposed: `assert` in a block outside a test's own statements (TST-3, TST-22); the word `assert` |
| type | `constant.failure` | A module's or a test's constant, the default of a parameter or of a field, the default of a generic value parameter that names no generic parameter, an enum number, a tuple index, an end, the step or the `closed` of a tuple's slice, an end or the step of a pack's, a list or window size, a `switch` label, or a const expression written as the argument of a `const` parameter in a hook or a value function, or given to a generic value parameter, whose evaluation fails, an `i64` out of range or a division by zero among them (UNIT-13, TST-1, UNIT-8, FN-1, GEN-2d, GEN-8c, TYPE-7, EXPR-7, EXPR-35, GEN-19f, FN-19d, TYPE-10, TYPE-11, CTRL-6, ERR-9). A failed evaluation is this code alone: `enum.value`, `tuple.index`, `slice.step`, `list.size`, `rolling_window.size_bounds` and `switch.duplicate_label` are of an expression that gives a value, and `switch.label_constant` is of a label that is no constant expression. A constant, the default of a parameter or of a field, or the argument of a `const` parameter, computed from a `zoned_datetime` written without an offset fails at execution instead, and where a compile-time constant is required one so computed has that place's code and not this (LEX-12). A list's index is no required constant, and fails where it is evaluated (EXPR-7). Proposed: or a setting of a hint, or its default (HINT-5, HINT-6); the expression |
| type | `run.entry` | The call of an application's run statement is of no entry (RUN-1); the call |
| phase | `run.configuration` | A configuration on an application's run statement (RUN-6); the brace |
| name | `name.duplicate` | Binding takes a name that is not free to it (UNIT-5, UNIT-12, TST-2, NATIVE-2). Proposed: or a setting of a hint has the name of another of its settings or of its type parameter (HINT-5); later name |
| name | `name.used_before_declaration` | Local used before the statement that declares it, where without that local the name would be unknown (UNIT-6, UNIT-10); use |
| name | `constant.cycle` | Constant whose value depends on itself (UNIT-13); name |
| name | `default.cycle` | Default whose evaluation needs that default again: a field's default that constructs its own struct leaving that field out, or a parameter's default that calls its own function leaving that parameter out, directly or through a function it calls (UNIT-8); the default |
| name | `name.reserved` | Proposed: a function named `scheduled` (UNIT-10, TIME-9), a function or an operator named `type` (UNIT-10, TYPE-18), or a declaration introducing a type named `Type`, including a type parameter (TYPE-18), or a hint named `key` (HINT-5); the declared name |
| name | `name.test_only` | Test-only declaration used outside the tests (TST-2); use |
| name | `name.captured` | Anonymous function uses an enclosing `var`, `state`, `cache`, or injected capability (FN-14); use |
| name | `default.formal_argument` | Default names a parameter of its declaration or a field of its struct (UNIT-7); use |
| name | `alias.unqualified` | Import alias used without `::name` (UNIT-2); alias |
| name | `alias.unknown` | Name before `::` is no import alias of its file (UNIT-2), nor, in a slice's brackets, a value (EXPR-35); name |
| name | `name.unknown` | Name that nothing in scope binds: no local, parameter, generic parameter, declaration, import, or prelude declaration (UNIT-10); name |
| name | `warning.unknown` | String of `@suppress_warning` that is no code of the warning catalog (ERR-10); the string |
| name | `test.duplicate_name` | Two tests of a module share a name (TST-2); later name |
| name | `error_code.unknown` | A `code` of `error(...)` written as a string literal, or the code an `expect` lists, that is no accepted code of the module it is written in (ERR-4, ERR-16, FN-20); the literal |
| name | `error_code.duplicate` | A second `errors` block of a module; or, in a block, a code written twice, a code that is an execution code of the catalogue, as ERR-16 says which are, or a code that a module the block's module imports, directly or through their imports, declares (ERR-16); the later block, the later of the two codes, and else the code in the block |
| module | `test.export` | Exported declaration in a test context (TST-1); `export` |
| operator | `test.implementation` | Candidate of an operator, of a `dispatch` or of a `mesh` in an unnamed test context (TST-1); its name |
| operator | `impl.unknown_operator` | Candidate names no operator, no `dispatch` and no `mesh` (GEN-4); the name |
| operator | `impl.foreign` | Proposed: a candidate declared in a library or project that declares neither its operator, `dispatch` or `mesh` nor a type of its signature that counts (GEN-4d, GEN-49); its place, its report and its precedence are GEN-50's |
| operator | `impl.pack` | Proposed: a candidate declares a fixed parameter where its operator declares a pack (GEN-6, GEN-22); the parameter's name |
| operator | `impl.parameter` | Proposed: a candidate writes for a parameter a type that is not the one its operator declares, or leaves out a `const` or a `var` its operator states (GEN-6, GEN-23), or takes the selector of a `dispatch`, or the key of a `mesh`, as a type that GEN-39b does not admit, declares an option that they do not, writes a default for an option that chooses, or asks more of another parameter than they do (GEN-39b); the parameter's name. Or it leaves out a parameter of its operator that GEN-6k has it take by name: where that is a type parameter, it declares no type parameter of the name (GEN-6k, condition 2), and where the operator's declaration determines no kind for it, neither a type nor a value parameter of the name (GEN-6k, condition 6; GEN-23); the candidate's name |
| operator | `impl.member` | Proposed: a candidate of `getattr_` or of `setattr_` declared outside core's mandatory module writes a type in GEN-19 condition 6 or a native type, or, as GEN-51 proposes, a delta that is a type of its own, or the `T?` or the `result` of one of these, as its first parameter's type (GEN-19, GEN-20, GEN-37); that parameter's type |
| operator | `impl.index` | Proposed: a candidate of `getitem_` or of `setitem_` declared outside core's mandatory module writes a list, a dictionary, a tuple, a `str`, a `bytes` or a window, or the `T?` or the `result` of one, as its first parameter's type, or one of `slice` does, a dictionary aside (GEN-19, GEN-20, GEN-38); that parameter's type |
| operator | `impl.closed` | Proposed: a candidate of `eq_`, `ne_`, `lt_`, `le_`, `gt_` or `ge_` declared outside core's mandatory module (GEN-43); its place, its report and its precedence are GEN-46's |
| operator | `impl.result` | Candidate's result is not the type its operator's declaration gives for the candidate's parameters, or is a result where it gives none (GEN-6); the result type |
| operator | `impl.requires` | Candidate for types its operator's `requires` does not admit (GEN-6); the candidate's name |
| operator | `impl.option_kind` | Candidate declares as a parameter an option that another candidate of its operator declares as a generic value parameter (GEN-6); the parameter's name |
| operator | `impl.final` | Proposed: a candidate that overlaps a `final` one of another library or project, or a `final` one that overlaps a candidate there that its module sees (GEN-52, GEN-54, GEN-55); its place, its report and its precedence are GEN-56's |
| operator | `impl.default` | A candidate of a `dispatch` takes the selector as the `atomic` of the abstract struct declared, or of a type parameter that nothing bounds below it (GEN-39b, GEN-42), or one of a `mesh` takes the key so (GEN-40); the parameter's name. One of a `mesh` with another key restricts nothing, beside a default block (GEN-40); the candidate's name |
| operator | `impl.role` | An `impl const fn` names a `dispatch` (GEN-39b, GEN-42) or a `mesh` (GEN-40); the candidate's name |
| operator | `impl.missing` | A program calls a `dispatch` without a default block, and a struct of the program has no candidate (GEN-39d, GEN-42); the name of the function or the dispatch that the run statement, the `eval` or the `run` takes, or of the adaptor in its `bind`. Or a `mesh`, at the same place, where also a set of generic arguments can have none, if its key is not the `atomic` of an abstract struct (GEN-40) |
| operator | `dispatch.selector` | The type of the first parameter of a `dispatch` is not the `atomic` of an abstract struct, or it has a `const`, a `var` or a `ref`, or there is none (GEN-39a, GEN-42); the parameter's name, or the dispatch's where there is none |
| operator | `dispatch.recursive` | A call of a `dispatch` leads back to where it stands, and is not on a part of the selector of the candidate or the block whose body it stands in (GEN-39g, GEN-42); the call's name |
| operator | `impl.configuration` | Candidate does not declare a configuration parameter of its operator (GEN-6, FN-18); the candidate's name |
| operator | `property.duplicate` | A domain that a second property clause of an operator names, or that one clause names twice, or a property that one clause gives twice (GEN-9); the later domain or property |
| type | `property.domain` | Domain of a property clause names a generic parameter (GEN-9); the domain |
| name | `native.missing_declaration` | Native implementation with no native declaration of its name and role in its module; one of a function that is no candidate, only where its name is free to it in that role (NATIVE-2, UNIT-5); function name |
| name | `native.signature` | Native implementation whose name and role a native declaration of its module has, and whose signature matches no such declaration (NATIVE-2); function name |
| phase | `native.const_hook` | Native const implementation has a lifecycle hook (NATIVE-3); hook |
| phase | `native.const_inject` | Native const implementation has an `inject` (NATIVE-3); `inject` |
| phase | `native.hook_without_when` | Start or stop hook with no `when` hook (NATIVE-3); hook |
| phase | `native.duplicate_hook` | Second start or stop hook (NATIVE-3); later hook |
| injectable | `inject.unknown_capability` | `inject` names no capability (TIME-8); name |
| injectable | `inject.out_without_result` | `inject out` in a function that declares no result (TIME-7); `out` |
| injectable | `capability.as_value` | Capability retained: the value of a `state` or `cache`, an entry of a tuple, list, set, dictionary, or struct, returned, or published; a capability given to a parameter written as a generic parameter or `any`; or a capability type written other than as a parameter's of a `const fn` or a native value function, or in a membership of an operator's declaration (TIME-8). For a pool, the type `BufferPool` and `make_buffer_pool`, instead, exactly the uses that TIME-13 rejects with this code; use |
| injectable | `inject.alarm_and_scheduler` | `alarm` and `scheduler` injected in one node (TIME-8); the later name |
| injectable | `inject.position` | `inject run_config` in a function, or in a test that is no integration test (RUN-6); the name |
| injectable | `inject.configuration` | A configuration in braces on an `inject` of a capability that is not `run_config` (RUN-6); the brace |
| injectable | `inject.no_scheduler` | `scheduled()` in a node that injects neither `scheduler` nor `alarm` (TIME-9); the selector |
| injectable | `store.reserved_key` | A key of the global store that is the run's own, `"run.output"` (TIME-12); the key |
| injectable | `store.key_type` | A key of the global store used with two types in one program: a `put` or a `get` of another type than an earlier use of the key has (TIME-12, core's CAP-6); the later use. Proposed: none where the program's text does not fix both keys, which is an execution failure where the two are equal (TIME-18) |
| phase | `node.nested` | `state`, `cache`, `inject`, `start`, `when`, or `stop` inside a block of a temporal function (TIME-3, TIME-5); keyword |
| phase | `node.in_value_function` | `state`, `cache`, `inject`, `start`, `when`, or `stop` in a `const fn` whose body is HGL, or in an anonymous function of kind `const fn`, one written in a hook among them (FN-1, FN-7, FN-9, FN-17a, NATIVE-3); keyword |
| phase | `node.in_composition` | `state`, `cache`, `start`, `when`, `stop`, or an `inject` of any capability but `global_state`, in an anonymous function of kind `fn` (FN-7, FN-17a), or in an adaptor's body (SVC-10); keyword |
| phase | `node.declaration_order` | `state`, `cache`, or `inject` after a `start`, `when`, or `stop` (TIME-5); the declaration |
| phase | `node.duplicate_hook` | Second `start` or second `stop` (TIME-5); later hook |
| phase | `node.statement` | Statement of a node's body that is no declaration and no hook, in a node that is no source (FN-2); the statement |
| phase | `scheduled.outside_node` | Proposed: `scheduled()` in a value function, a graph or a test, which has no schedule of its own, or in an anonymous function, whatever function encloses it (FN-9, FN-14, TIME-9); the selector |
| phase | `source.return_value` | A source's `return` has a value, under SOURCE-4, which is a proposed rule: the rejection is proposed with it, and so is this code; the value |
| phase | `source.statement` | In a source with a declaration or a hook: a statement outside its one block, a second block, a hook out of order, or a `yield` in a hook. In any source: a `var`, or an `inject` of `out`, `scheduler`, `alarm`, or `buffer_pool` (SOURCE-1); the statement |
| phase | `source.when` | `when` in a source (SOURCE-1); `when` |
| phase | `source.input` | Temporal parameter of a source (SOURCE-1); the parameter |
| phase | `source.result` | Proposed: a source with no result arrow (SOURCE-1); the source's name |
| phase | `state.input_read` | State initializer reads a temporal input (TIME-5); the read |
| phase | `out.lifecycle` | `out` used in `start` or written in `stop`, a write by a compound assignment or by a call that takes it as a `var` endpoint included (EXPR-18, FN-15), or a `return` with a value in either (TIME-7); the use |
| phase | `out.tick_read` | `delta_value` or `modified` given `out` or a place in it, or `removed_value` given a window that is `out` or a place in it, in a handler's condition, in its body or in `stop`, whatever place the read stands in (TIME-9); the argument. Of a `ref` result, `modified` alone: `delta_value` of its `out` or of a place in it, and `removed_value` of a window that is a child of it, are `ref.read` (FN-16) |
| phase | `out.write_after_invalidate` | An assignment, a compound one among them, or a `return` with a value, where what is written shows that it gives a value to `out`, or to a place in it, that an `invalidate` in the same handler has invalidated on every path to the write, or to a part of that place. The overlap must be fixed without relying on a nonconstant key or index or an index counted from the end of a growing list. Any designation given to `out` of a `ref` result counts as a value (TIME-7); the write |
| phase | `input.lifecycle` | A temporal input read, traversed by a `for`, or given to an endpoint operation, in `start`, or given to `activate` or `passivate` in `stop` (TIME-5, CTRL-12); the use |
| phase | `payload.unguarded` | In a handler's condition, in its body or in `stop`, a payload read under manual admission that no guard dominates (TIME-4, TIME-5), a read without admission of a field, or of a child at a constant index or key, a whole read of a struct, tuple or fixed list that its `all_valid` does not admit (TIME-1), one in an instance of a body that could not ask `all_valid` of its input among them (GEN-7, I12), `delta_value` of a window of a duration where the place takes neither a `result` nor a `delta<T>?`, or `removed_value` of any window where the place takes no `result` (TYPE-11); read. This code excludes every read rejected with `out.tick_read` (TIME-9) or `ref.read` (FN-16) |
| phase | `ref.read` | In a handler's condition, in its body or in `stop`, a read of the value or `delta_value` of a `ref` parameter, of `out` of a `ref` result or of a place in either, or of `removed_value` of a window in either (FN-16). In an `expect` condition, a read of the value of a `ref` parameter or a child of one (FN-20); the read. In a handler or in `stop`, `modified` of `out` of a `ref` result or of a place in it is `out.tick_read` (TIME-9) |
| phase | `endpoint.argument` | Fixed endpoint parameter or borrowed pack entry given what is no temporal input of its function, no child of one, and neither `out` nor a place in it (TIME-9, FN-15), or `all_valid` given neither a type with children (a list, tuple, struct or dictionary, or the nullable of one) nor a window, an input whose type names a type parameter and that its declaration does not make one among them (TIME-9); argument |
| type | `schedule.duration_bounds` | A wake asked for with a `duration` that is not more than zero, other than a zero in `start`, whose value the compiler sees (TIME-8); the duration |
| phase | `scheduled.lifecycle` | `scheduled()` in `start` or `stop` (TIME-9); the selector |
| phase | `connection.as_constant` | Temporal connection where composition requires a constant (FN-3), given to a function that declares a `var` parameter, which is not lifted (FN-15), a temporal candidate of `setitem_` or `setattr_` aside, which an assignment into a connection alone selects among: one that no temporal candidate takes is `operator.no_candidate` and not this code (GEN-5, GEN-21); given to a value function's configuration parameter (EXPR-14), given to a call on the store a graph injects (FN-9), or read by the condition of a graph's `expect` (FN-20); expression |
| type | `generic.invalid_application` | Generic type's name before a `<` that opens no arguments (GEN-14); name |
| type | `pack.default` | Pack parameter has a default (FN-8); `=` |
| type | `pack.const` | Pack parameter is const (FN-8); `const` |
| type | `pack.order` | Fixed parameter follows a pack (FN-8); parameter name |
| type | `pack.undeclared` | `...{Name}` names no type pack of its declaration (FN-8); name in the braces. Proposed: an expansion among type arguments whose pattern names none (GEN-30); its `...` |
| type | `pack.unexpanded` | Proposed: a type pack's name as a type argument, a tuple's or a generic one, outside an expansion, or in an expansion's pattern after the name of another pack (GEN-10, GEN-28, GEN-30); the name |
| type | `function.argument` | An argument for a parameter that takes a function names no function known where the call is compiled (FN-17); the argument |
| type | `function.value` | An anonymous function, a parameter that takes a function, or the name of a declared function or operator (with or without generic arguments, FN-17d) used as an ordinary value, neither called nor given to a parameter that takes a function (FN-17); the name or the anonymous function, at that use |
| type | `pack.function_type` | Positional pack in a function type (FN-17, GEN-17); the pack |
| type | `pack.name` | `Ps[arg]` or `args[arg]` for a key the pack has not, or, in a pack declared by position, for a position outside it, counted from either end (GEN-17, FN-19); the key, or, where the call's entries decide it, the call that GEN-7p names |
| type | `pack.duplicate` | A second positional pack, or a second named pack, in one declaration, or a positional pack beside a pack declared for a function, which takes the positional arguments too (FN-8, FN-18); the second pack's parameter |
| type | `pack.cardinality` | Cardinality's upper bound is below its lower (GEN-10); upper bound. A call that gives a pack a number of arguments its cardinality does not admit; the first argument beyond the upper bound, or the call's closing parenthesis where too few are given. Of a named pack that shares a function's type pack, only where the names given are exactly those of FN-8e. Proposed: in a generic body, a call whose generic arguments write an expansion and which writes out for its callee's pack a number of arguments that is not the number that pack holds for every pack the caller's `requires` and cardinality together admit (GEN-29); the first argument beyond the least number the callee's pack may so hold, or the closing parenthesis |
| type | `field_types.form` | `field_types` given no argument, several, a named one, or one that is not written as a name (GEN-10); the view |
| type | `switch.label_constant` | Proposed: a `switch` label that is no compile-time constant (CTRL-12, UNIT-13); the label |
| type | `type.not_a_type` | Name in a type position is no type: a function, operator, local, generic value parameter, a type pack where one type is needed (UNIT-10, GEN-2, GEN-13), or the `strip_null` of a `requires` written elsewhere (GEN-3), or the left of a `has` in an expression that names no type: a literal, a call or another expression, or the name of a value (GEN-59); name, or that left operand |
| type | `type.not_ordinary` | `rolling_window`, `atomic` or `signal`, or a struct with a window in a field, where an ordinary value type is required, as of the S of a cast `x as S` (EXPR-34), or under a `?` that is not on the whole type of an input or a field (TYPE-12, TYPE-14, FN-1), or a connection that holds no ordinary value, given where its value is required (TYPE-12); a `signal` (with `?` or without) written in a type position other than as the whole type of a temporal parameter or of its positional pack, outside `delta<signal>` (`delta.unsupported_shape`), is `signal.position` and not this code; offending type, or what is given |
| type | `signal.position` | `signal` (with `?` or without, `signal?` being admitted only as the whole type of a temporal parameter, TYPE-14) other than as the whole type of a function's temporal parameter or of its positional pack (TYPE-12), and outside `delta<signal>` (`delta.unsupported_shape`), or a connection of `signal` or of `signal?` given as an entry of a tuple, a list or a set written out, or as a key or a value of a dictionary written out, where no other type is expected of that entry, or to a field whose type is a type parameter or the nullable of one that this connection decides (GEN-2), in an instance of a generic declaration too (EXPR-8, EXPR-9, TYPE-5; GEN-7, I11). A field whose parameter the constructor's written arguments, the type expected or another field decides has that type, and a signal given to it is `type.mismatch`; `signal`, or what is given |
| type | `endpoint.position` | Endpoint type outside a native value function's fixed endpoint parameter or endpoint pack (TYPE-12, FN-8); `endpoint` |
| type | `nullable.key` | Set element or dictionary key has a `?` (TYPE-14); the nullable type |
| type | `key.unstable` | Set element or dictionary key is an `f64` or a `frame<Row>`, or a type that holds one (TYPE-1, FRAME-6), or a field that a key names as a part is (TYPE-25); the type, or the part. Or a key goes by the whole of an abstract struct, and what is given for that has the type of a struct that holds one (TYPE-1); the value |
| type | `mesh.result` | The result type of a `mesh` is not a `result<T, error>` (MESH-1, MESH-10); the result type |
| type | `key.form` | `with key` after a type whose [value type](services-and-adaptors.md#terms), its `?` left out inside another type, is no struct; a part named twice, or one that lies in another one named; or a name in a part after a field that holds no struct (TYPE-25); the type, the later part, or that name |
| type | `frame.row_type` | Proposed: the row type of a `frame<Row>` is a well-formed type that is no concrete struct, or is a concrete struct with a field, at any depth, whose type a row may not hold (FRAME-2, FRAME-3, FRAME-13, GEN-1a, GEN-7s); the row type, or the call that gives it. An ill-formed `Row` — including `signal` (with `?` or without, `signal.position`) or `endpoint` (`endpoint.position`) anywhere in `Row`, or a non-ordinary type under `?` (`type.not_ordinary`, TYPE-14) — rejects with its own code instead. Where a field is at fault, the report names it by its path, its type and the reason |
| type | `generic.argument_count` | Generic type given the wrong number of arguments, or arguments given to a type or generic parameter that takes none (GEN-2, GEN-10, GEN-13); name. Proposed: an expansion among the generic arguments of a call, or of a function or an operator given with them, that stands for a generic parameter of the callee that is no type pack (GEN-29); its `...` |
| type | `list.size` | List size is not a nonnegative count (TYPE-10), or is no compile-time constant, a call written there among them (UNIT-13, LEX-12); size |
| type | `generic.kind_conflict` | Generic parameter used as a type and as a value (GEN-13); later use. Parameter of a native type used as a value (NATIVE-8); that use |
| type | `generic.kind_unresolved` | No field or constraint says what a struct's generic parameter is (GEN-13); parameter name |
| type | `generic.argument_kind` | Generic argument is a value where the parameter is a type, or a type where it is a value (GEN-14); a lone name of a constant, a generic value parameter, a local or a parameter in a type's place is this alone (GEN-14a); argument |
| type | `generic.unresolved` | Call leaves a generic parameter of its callee unresolved (GEN-2, GEN-8), or an application leaves a struct's generic value parameter to a default that gives no value (GEN-2d); callee name, or for an application the struct's name |
| type | `graph.recursive` | Always-wired calls lead from a graph back to itself (FN-3); the call, in the graph's declaration |
| type | `generic.instance_limit` | Instances of one generic declaration past the implementation's bound, as instances that never end when the program is compiled are (GEN-13), or applications of one struct whose fields need ever new ones (TYPE-26a); the call, or the application, that makes the first of them |
| type | `reading.limit` | Statement, or declaration in its expressions that no statement holds, past the implementation's bound on what it judges, for each candidate, of arguments that take their type from their place (EXPR-5); the statement, or the declaration's name |
| type | `generic.argument_constant` | Call gives a generic value parameter of its callee no compile-time constant (GEN-8), or a call or an application takes for one a default that names a generic parameter and whose evaluation fails, or gives no compile-time constant, where its value is required, or a default that names none is no compile-time constant (GEN-2d, LEX-12), and a type parameter's argument is never this (GEN-14a); argument, for a default that names a generic parameter the name of the callee or of the struct, and for one that names none its expression |
| constraint | `requirement.operand` | Argument of a named operator requirement that is a value or a set, where it is given types (GEN-16), or an option of one given a type where the option takes a constant, or a constant where it takes a type (GEN-16h); the argument, or what the option is given |
| constraint | `requires.cycle` | Proposed: a test of a requirement that comes to a candidate whose `requires` it is already testing with the same types and options (GEN-16), with a negation on the way (GEN-24), or where a requirement tested on the way holds with that candidate left out and does not hold with it counted (GEN-10, GEN-16, GEN-24), and the answer of the `requires` needs that repeat in each (GEN-15); the call or the requirement that began the whole test |
| constraint | `requires.unmet` | Call of a function, or application of a struct or a native type, whose `requires` does not hold with its generic arguments (GEN-3, GEN-16, NATIVE-8), or, in a generic body, whose `requires` the body's stated requirements do not make known to hold (GEN-7, D3), or does not hold in an instance, where D3 leaves it to I6 (GEN-7j) or to I13 (GEN-7r); the call or the application, or, for an instance, the call that GEN-7p names or the application that gives the types (GEN-7r). An `instantiate` request that writes every generic argument of a function or a graph whose `requires` does not hold with them (GEN-8a); the request |
| type | `struct.parent` | Parent is not an abstract struct (TYPE-3); parent |
| type | `struct.duplicate_parent` | Struct lists one parent twice (TYPE-3); later parent |
| type | `struct.inheritance_cycle` | Structs inherit from one another (TYPE-6); a parent of the first struct of the cycle |
| type | `field.conflict` | Field's type or optionality differs between two parents, or between a struct and a parent (TYPE-4), the parts of a key that the field writes among its type (TYPE-25); field, or the later parent |
| type | `field.not_inherited` | `name = value` names no field of a parent (TYPE-4); name |
| type | `field.duplicate` | Two members of a struct, two fields written after `has struct`, or two properties of a native type, share a name (TYPE-4, GEN-59, NATIVE-6), fields that `...S` or a loop gives among them (TYPE-26d); later name, or, where a generic argument decides, the application or the call that gives it |
| type | `field.cycle` | Proposed: the fields of a struct need themselves, through `...S`, `field_names(S)` or `S[name]` (TYPE-26a, TYPE-32); the `...S`, or the name of S |
| type | `field.names` | Proposed: a loop that gives fields is over no constant list of names, or an `if` in it has a condition that is no constant (FN-19e, TYPE-32); the list, or the condition |
| type | `field.name` | Proposed: a computed field name is no compile-time constant `str` or no member name, or a loop's list holds one that is none (TYPE-26c, TYPE-32); the name's expression |
| type | `field_names.form` | Proposed: `field_names` given an argument that `field_types.form` would reject, or written outside its places (TYPE-29, TYPE-32); the view |
| type | `type.not_struct` | Proposed: `...S` or `...x` of what is no concrete struct, or `S[name]` or `field_names(S)` of what is no struct (TYPE-26, TYPE-28, TYPE-32); that type or expression |
| type | `struct.context_type` | Proposed: a literal with a `...` or a loop where no concrete struct is expected (TYPE-28, TYPE-32); the literal |
| type | `field.recursive` | Field that makes its struct hold itself has no value that ends the recursion, being neither optional nor a collection that may be empty, or holds it, outside an `atomic<...>`, through a dictionary's keys or the elements of a collection other than an unsized list or a dictionary whose elements are each an `atomic<...>`, or names a struct of another module, by which it holds its own other than by a generic argument alone, at any place outside an `atomic<...>`, or gives a struct of its cycle a type built from a generic parameter, or has a default that is neither null nor empty, or a descendant's default removes its null (TYPE-6); field name, or the parent whose argument makes the field hold the struct |
| type | `field.null_default` | Null default on a field that is not optional (TYPE-4); default |
| name | `hint.unknown` | Proposed: a name after the `with` of a field that no hint in scope has (HINT-1, HINT-6); the name |
| type | `hint.type` | Proposed: a hint on a field of a type that its `requires` does not take, or that the `requires` of a generic struct does not make known to be one it takes (HINT-5, HINT-6); the hint's name in the field, or, of a field that a loop has checked in each application, the application, or the call that GEN-7p names |
| constraint | `hint.requirement` | Proposed: a named operator requirement in the `requires` of a hint (HINT-5); the operator's name |
| type | `hint.setting` | Proposed: the type of a hint's setting names the hint's type parameter (HINT-5); that name |
| type | `hint.duplicate` | Proposed: a hint twice on one field (HINT-6); the later one |
| parse | `hint.order` | Proposed: `key {...}` after a hint or after another `key {...}` in the list of a field (HINT-6); `key` |
| type | `enum.value` | Enum number is not an integer, or is no compile-time constant (TYPE-7, LEX-12); number |
| type | `enum.duplicate_value` | Two members of an enum share a number (TYPE-7); later member |
| type | `enum.overflow` | Unnumbered member follows the largest `i64` (TYPE-7); member |
| type | `enum.duplicate_member` | Two members of an enum share a name (TYPE-7); later name |
| type | `type.mismatch` | Value's type is not the type its place expects, nor a `T?` the place reads (ERR-12) or a result whose form it takes (ERR-5, ERR-15); a connection that ERR-15's table rejects, its T not nullable, where no operator's candidates are selected among (GEN-5), a `result<T, error>` given to a `result<T, error>?` being taken whole and no such one: an annotation, a `var`, a result, an operand, an element, an argument (EXPR-5); `null` written where the type has no `?` (TYPE-14), but as the default of a `signal` input, which is admitted (TYPE-12, UNIT-8), and as the argument of an optional `signal` input, which is omission (UNIT-8); a `return` that does not fit its function (FN-7), a value among them where a `ref` result takes an endpoint (FN-16); a list of another length than the size expected (TYPE-10); a list, a set or a dictionary written out where another of the three is expected, an empty one too (EXPR-9); in the trace given to a parameter or a pack entry of `signal`, a cell that is not `true` or `_`, and the trace itself where it is not written out (TST-5); a `for` or loop form with the wrong number of names, two names over a range included, or a value after `in` of no iterable type (CTRL-12, EXPR-16, EXPR-17); a test `x is S` or a cast `x as S` that can never hold (EXPR-34); a value required, a test or a cast of a node's endpoint whose type has a plain abstract struct in it (TIME-9a), and a cell written as a value, `null` aside, where a result of such a type is expected (TST-5); value |
| type | `null.context_type` | `null` where nothing gives it a type (TYPE-14); the literal |
| type | `sequence.context_type` | List, set or dictionary written out whose entries give no type, `[]`, `{,}` and `{:}` among them, where none is expected (EXPR-9), a part of an argument that decides no generic parameter among them (GEN-2b); the literal |
| type | `dict.duplicate_key` | Two keys of a dictionary written out are the same constant (EXPR-9), or constants of one key (TYPE-25); the later key |
| type | `set.duplicate_member` | Proposed: two entries of a set written out are the same constant, or constants of one key (EXPR-9, EXPR-22, TYPE-25); the later entry |
| type | `format.syntax` | Proposed: a format string of core's in which a brace opens no place and closes none (core's FMT-3); the brace |
| type | `format.argument` | Proposed: a place of a format string of core's that has no argument: one that takes the next positional argument where none is left, or one that names no named argument (core's FMT-3), the evaluation time asked for in value code among them (core's FMT-9); the place |
| type | `format.unused` | Proposed: an argument of a call with a format string of core's that no place takes (core's FMT-3); the argument |
| type | `format.specifier` | Proposed: a specifier in a place of a format string of core's that its argument's type does not admit (core's FMT-3, FMT-4), or a mark on a place that takes none (core's FMT-9); the specifier or the mark |
| type | `enum.context_type` | `.member` where no enum type is expected (TYPE-7); the member |
| name | `binding.unassigned` | `var` read on a path that gives it no value (EXPR-3); the read |
| name | `binding.immutable` | Assignment to an immutable binding: a `let`, a parameter that is not `var`, an iteration binding, or a field or element of one (EXPR-3), or to a date or clock property (TYPE-2), `is_contiguous` of a `bytes` (TYPE-24), an element of a `str` or of a `bytes` or, in composition, of a window (GEN-20b), a property of a capability (TIME-8), of a native type (NATIVE-6) or of a delta (TYPE-16), to a field of an `error` (ERR-4), or to `.value` or `.error` of a result or a capture, or to a member or an index read through a result (GEN-20, GEN-20g); or one given to a `var` parameter, a temporal input given to a `var` endpoint parameter and a read-only list of a fixed size given to a `list<T>` among them (FN-15, FN-15a), and, as FN-25 proposes, a place that holds a `result<T, E>` given to one of type T or `T?`. Also an assignment to a part of `out` of a `ref` result, `out.bid = x` (FN-16), and one in a `when` into a value that a window in `out` holds, at any depth and with any assignment operator (TYPE-11, GEN-20b); target |
| type | `binding.category` | Assignment of a connection to a `var` that holds an ordinary value, or the reverse; assignment in a branch of a temporal `if` or `switch` to a `var` declared before it that holds an ordinary value (EXPR-4, CTRL-14); the value |
| type | `argument.order` | Argument with no name after a named one (EXPR-2); the argument |
| type | `argument.unexpected` | Positional argument that no parameter is left to take (EXPR-2), one given to a struct's constructor (TYPE-5), or a second given to an enum's (TYPE-7); the argument |
| name | `argument.unknown` | Named argument names no parameter or field (EXPR-2), or, given to a named pack that shares a function's type pack, none of the names that type pack has from the function (FN-8e), an option of a named operator requirement is one that no candidate of the operator declares (GEN-16h), or an option of a trace comparison is neither `abs` nor `rel` (TST-4). Proposed: or a setting of a hint is none that it declares (HINT-6); name, or the `...x` that gives a field the struct has not, where it writes none, or, where a generic argument decides, the call that GEN-7p names (TYPE-28) |
| name | `argument.duplicate` | Parameter or field given twice (EXPR-2), a field by `...x` or a loop among them (TYPE-28), or an option of a named operator requirement (GEN-16h). Proposed: or a setting of a hint given twice (HINT-6); later name, or the later `...x` where it writes none, or, where a generic argument decides, the call that GEN-7p names |
| type | `argument.missing` | Parameter or field that may not be left out is given nothing (EXPR-2, TYPE-5), or a named pack that shares a function's type pack lacks a name that type pack has from the function (FN-8e). Proposed: or a setting of a hint that has no default is given nothing (HINT-6); callee name |
| type | `argument.constant` | In a hook or a value function, a `const` parameter given what is no constant expression (FN-1). Proposed: or a setting of a hint given what is no compile-time constant, by a field or by its default, or worked out from a generic parameter of the field's struct (HINT-5, HINT-6); argument, or the default |
| type | `argument.place` | `var` parameter given what is no place: a literal, what a call gives, a slice (EXPR-35), or any other expression that nothing assigns, an index or a member read of one among them, `make_track()[0]` (FN-15); or a list of a fixed size given to one of type `list<T>` (FN-15a), but a read-only one, which is `binding.immutable`. An index or a member read whose root is one EXPR-3 admits, a `var` or a `state`, and that reads nothing GEN-20's table has read-only, is a place, whichever candidate reads it: there, one of a type that declares the read and not the write is `operator.no_candidate` (GEN-20). One read through a `T?` is a place too (GEN-20g). FN-25 proposes this code for a place that holds a T given to a parameter of `T?`. One whose root is read-only, `row[0]` of a `let`, or that reads what the table has read-only, a delta's property, is `binding.immutable`; argument |
| function-kind | `parameter.var` | `var` parameter that is no configuration parameter (FN-18): one of a temporal function, or of a temporal candidate, other than the one parameter its operator marks in a graph that is a candidate of `setitem_` or `setattr_`, and is no native one a program declares (GEN-21), or one whose type is a capability's (FN-15); `var` |
| function-kind | `parameter.configuration` | Configuration parameter that is `ref`, `var`, a pack, or one that takes a function, in whatever declaration (FN-18); the mark, the pack, or the function type. Proposed: an `order_statement` where GEN-45 does not admit it; its place is GEN-46's |
| function-kind | `ref.position` | `ref` on what is no configuration parameter (FN-18): on a parameter or the result of what is no node, a value function, a graph or an operator, or on a `signal` parameter (FN-16, TYPE-12), or on a parameter or a result whose type is a `rolling_window` (FN-16); `ref` |
| function-kind | `call.role` | Temporal function called from a value function or a runtime hook (FN-3); in a test's or an application's value code, a temporal function called, or an operator applied whose selected candidate is temporal (TST-3, UNIT-14); callee name |
| type | `return.missing` | Value function that declares a result can reach its end with no value (FN-7), or a graph that declares one can (CTRL-14), or an anonymous function that returns a value on one path can (FN-17c); function name, or the anonymous function |
| type | `switch.duplicate_label` | Switch label has the value of an earlier label (CTRL-6); later label |
| phase | `while.condition` | `while` with no condition in a value function or a graph (CTRL-12, CTRL-15); `while` |
| type | `for.sequence` | Proposed: `for` in a graph over a connection of a tuple, or over one of `list<T>`, `set<T>`, or `dict<K, V>`, whose members change while the program runs (CTRL-15); the sequence |
| type | `struct.abstract` | Abstract struct constructed (TYPE-3); name |
| type | `call.not_callable` | Call of a native type's name, which no call constructs (NATIVE-6); name |
| name | `member.unknown` | `S[name]` names no field of S, outside a `requires` (TYPE-26b). Struct or `error` has no field, or a generic body's `requires` states none for it to read or states it for reads alone (TYPE-26e, GEN-59), a type with date or clock properties (TYPE-2), a `bytes` (TYPE-24), a native type or a delta that is a type of its own (TYPE-16c) no property, or enum no member, of the name, or of the constant number or name an enum is constructed from, or a struct no field of a constant name that its delta's `removed` gives, or of one that a key names as a part (TYPE-25); or a member is read or assigned, by the dot or by a written call with a constant name, of a language type that has none, where no candidate of `getattr_` or `setattr_` takes it (EXPR-7, GEN-19, GEN-19b, GEN-20, NATIVE-6, TYPE-7, TYPE-16, TYPE-25); name or constant |
| operator | `operator.no_candidate` | Call of an operator, by symbol or by name, or an operator given where a function type is expected (FN-17), that no candidate admits (GEN-5), but where the failure type of a `result` operand alone is why there is none, which is `result.propagation_type` (GEN-5, condition 3; GEN-58 proposes the code where it rules out more than one candidate or choice), or, in a generic body, that its requirements make no candidate known to take (GEN-7, D2); the operator's symbol or name, where it is called or given. An `instantiate` request that writes every generic argument of an operator and that no candidate admits (GEN-8a); the request |
| operator | `operator.unordered` | Proposed: `<`, `<=`, `>` or `>=`, called or given as a function, left with no candidate by the order test alone (GEN-44b); its place and its report are GEN-46's |
| operator | `operator.ambiguous` | A struct of the program that two candidates of a `dispatch` take equally, where GEN-39d judges it (GEN-39c), or that two of a `mesh` do, or a set of generic arguments that two of a `mesh` are for (GEN-40); the name that `impl.missing` has. Call of an operator that two most-specific candidates admit equally (GEN-5), that is left with more than one candidate after R8 because some outrank one another in a circle (GEN-5, GEN-41), or that one candidate admits by more than one choice of which results to take the value of, none taking fewer than the others (ERR-15). Proposed: such a tie of candidates or of choices that only the failure type of `result` operands keeps from being admitted (GEN-58), or a call for which two `final` candidates, each outside the other, are still left after GEN-57, condition 2, takes out those that see another; operator |
| type | `default.order` | Parameter that may not be omitted follows one that may (UNIT-8); the later parameter |
| type | `list.index` | Proposed: a constant index outside a `list<V, N>`, or outside the payload of an `atomic<list<V, N>>`, read or assigned, whatever option the call gives (EXPR-7, GEN-33); index |
| type | `tuple.index` | Tuple's index is no compile-time constant (LEX-12), a connection aside, which is `connection.as_constant` (FN-3), or is outside the tuple, counted from either end (EXPR-7). An end, the step or the `closed` of a tuple's slice that is no such constant, a connection aside as for an index (EXPR-35, GEN-19f); the index, the end, the step or the value given for `closed` |
| type | `slice.step` | A slice's step is a compile-time constant 0, in brackets or in a written call of `slice`, for a pack or a type whose slice is core's (EXPR-35, GEN-19f); step |
| type | `rolling_window.size_kind` | A size is neither a tick count nor a duration, or is no compile-time constant, a call written there among them (UNIT-13, LEX-12), or the two differ in kind; offending size, the minimum when the two differ in kind |
| type | `rolling_window.size_bounds` | Invalid bounds; offending size/minimum |
| type | `yield.time_type` | Wrong time type; yield time operand |
| type | `test.raises_code` | The argument of `assert raises` is not one string literal, or is a literal that is no accepted code of the test's module (TST-10, ERR-16); argument |
| type | `eval.target` | The call of an `eval`, or of a `run` in a test (TST-17), is of no function, `dispatch`, `mesh` or service: a call of an operator among them (TST-5); or of a function that declares a `var` parameter (FN-15); the call |
| type | `eval.no_result` | The value of an eval of an outputless target is bound or compared (TST-8); the eval |
| type | `trace.placeholder` | `_` in a timed trace, or outside a trace of a test (EXPR-8, TST-7); the `_` |
| type | `trace.style` | Dense and timed traces in one eval, its expectation included (TST-7); the later trace |
| type | `trace.key_order` | Constant keys of a timed trace that do not strictly increase (TST-7); the later key |
| type | `trace.escape` | A trace stored in a field, made an element or an entry of another value, made the value of an `any`, of an `any?` or of the `any` that a result holds, returned, or given as a temporal argument outside an eval (TST-3); the use |
| type | `trace.variable` | A `var` with no type written for it, declared with a trace (TST-3); the `var`'s name |
| type | `lookup.default_type` | Non-null fallback of `get` is not exact V (core's IDX-4); fallback |
| type | `result.context_type` | Missing complete outcome context; constructor |
| type | `result.required_variant` | Unguarded tag payload; property |
| type | `result.propagation_type` | A result given where its T is expected whose E may not be raised there: in a function that gives a `result<U, E>`, another E; elsewhere, an E that is not `error` (ERR-5), an operand that so leaves an operator no candidate among them (GEN-5, condition 3); or an `expect` of a value function that gives a `result<U, E>` whose E is not `error` (FN-20); the result, or the `expect` line |
| phase | `capture.phase` | Non-temporal capture/context; call |
| type | `capture.output_field` | Value requested from outputless capture; property |
| shape | `delta.unsupported_shape` | `delta<T>` of a T that has no delta: a `signal`, or proposed a `Type` or a type that holds one (TYPE-16, TYPE-19); the application |
| name | `delta.argument_name` | Unknown delta field/argument, or the constructor form of a delta that is no type of its own (TYPE-16); name |
| name | `delta.duplicate_argument` | Repeated delta argument; later name |
| type | `delta.entry_type` | Wrong entry key/index/member type; entry |
| type | `delta.duplicate_entry` | Known equal entries; later entry |
| type | `delta.index_bounds` | A position below zero, in `updated` or `removed`, or one outside a fixed list, or in a tuple's `removed` outside the tuple, or an `updated` index at or past the size a `size_modified` of the same delta gives (TYPE-16); index |
| type | `delta.size_mismatch` | Proposed: fixed list size change (ERR-18, TYPE-16e, item 2); `size_modified` argument |
| type | `delta.overlap` | Known overlapping addition/removal, a struct's field given a delta and named in `removed` and a tuple's position alike (TYPE-16); later entry |
| phase | `test.statement_phase` | Node/lifecycle/return statement in test; keyword |
| phase | `yield.in_value` | A `yield` inside a block or an `if` whose value is used, under SOURCE-4, which is a proposed rule: the rejection is proposed with it, and so is this code; the `yield` |
| phase | `yield.outside_source` | Proposed: a `yield` directly in a `const fn`, or inside an anonymous function, whatever function encloses it: neither is a source's own body (SOURCE-1, FN-1, FN-14); the `yield` |
| build | `frame.target` | Proposed: a program whose run reaches a table is built for a target that has none (FRAME-10, FRAME-12, FRAME-14); the first place in the program's own source that leads to the table. The report names the table's type with its arguments and, where there is one, the call by which the run reached that place |

| Execution code | Required condition |
| --- | --- |
| `value.missing_key` | Strict ordinary dictionary lookup has no member; also the code of the failure that `get` of an absent key gives, of a dictionary (ERR-6) or of the global store (TIME-12, core's CAP-6) |
| `key.unstable` | An `any` that holds an `f64` or a `frame<Row>`, or a value of a type that holds one, is given to a set or as a dictionary's key (TYPE-1, FRAME-6), or is a field that the key names as a part (TYPE-25). Or the key goes by the whole of an abstract struct, and the struct so given for that holds one (TYPE-1) |
| `value.null` | An ordinary `T?` that holds null is read where a T is expected (ERR-12) or is assigned through (GEN-20g), or, as FN-25 proposes, is in a place given to a `var` parameter of T, and the nullable of a type with children by a read of a child of it (TIME-9) |
| `value.index_out_of_range` | An index outside a list, a `str`, a `bytes` or the values of a window, at or past its size or, counted from the end, before its first position, where a read or an assignment evaluates it (EXPR-7). In a graph, of a structural list that grows, only a write before its first position: a write past its end extends it and a read outside it is not valid; a write into an atomic list is of its ordinary payload, and fails outside it (GEN-21). No write under the option of `setitem_` that makes such a write nothing has this code (GEN-20). Each write that TYPE-16 fails for a position of a list's delta or of a tuple's `removed`, where the delta is published: a position made as the program runs that is below zero or outside a fixed list or a tuple, and, where the compiler rejects none (`delta.index_bounds`), an `updated` position, constant or not, at or past the size a `size_modified` of the same delta gives |
| `value.size_mismatch` | Proposed: failed publication of a fixed list size change (ERR-18, TYPE-16e, item 2) |
| `value.unset_read` | Executed operation requires an unset ordinary payload, a child of a type with children that is not valid, one that TIME-9 reads as null aside, or a struct, a tuple or a fixed list read whole that is not all valid, read where that is checked when it runs among them (TIME-1, ERR-14), an unsized list read whole with a position that holds no value, where its element type has no value for that (TIME-1), a window's value read before it is `all_valid` (TYPE-11), or a `delta_value` read whose place is no `result` where its endpoint has no delta in the cycle (ERR-14) |
| `value.write_after_invalidate` | A write that gives a value to `out`, or to a place in it, that the same evaluation has invalidated, or to a part of that place, where the compiler rejects none (`out.write_after_invalidate`). This includes a write after an `invalidate` on only some paths or in an earlier handler, a write whose overlap depends on a run-time key, index or delta, and one by a call that takes the place as a `var` endpoint. Any designation given to `out` of a `ref` result counts as a value (TIME-7, core's END-4) |
| `value.no_field` | A struct's delta made as the program runs names in `removed` what is no field of the struct, where the delta is published (TYPE-16) |
| `enum.no_member` | An enum is constructed, where it is evaluated, from an `i64` or a `str` that is no member's number or name (TYPE-7) |
| `struct.unknown` | A graph tests or casts a connection whose struct is an abstract one, where that leaves the answer open, or gives a lifted value function that takes its value one that has none, since its struct, or that of a child at any depth, is an abstract one, or one of which a connection holds no ordinary value (TYPE-12); as the graph is built (TIME-9a) |
| `switch.unmatched` | A `switch` with no `default` is given a selector that matches none of its labels, in composition as elsewhere (CTRL-6) |
| `impl.unmatched` | The selector of a `dispatch` (GEN-39f, GEN-42), or the key of a `mesh` (GEN-40), has a struct that the program does not know, and there is no default block |
| `mesh.circle` | What a member of a `mesh` reads leads back to it (MESH-6, MESH-10). The member gives the `err` as its result, and nothing fails until a reader raises it (ERR-5) |
| `store.key_type` | A `put` or a `get` of a key of the global store of another type than an earlier use of the key, where the two uses are not in one program (TIME-12, core's CAP-6). Proposed: two uses in one program with two types, whose keys the program's text does not both fix and which are equal in the run; the use whose key is fixed later, as TIME-18 orders them, whether or not the other has been evaluated |
| `store.reserved_key` | Proposed: a key of the global store that is the run's own, `"run.output"`, where the program's text does not fix the key and it takes that value as the graph is built, or as the call that uses it is evaluated (TIME-15, core's CAP-6) |
| `numeric.division_by_zero` | A division's divisor is zero under the `fail` policy of its `zero` option, or a checked division's Err is raised, given where its value is expected (ERR-5, ERR-15); see the [core numeric contract](https://github.com/hhenson/hgl_core/blob/main/spec/numeric-operators.md) (NUM-3) |
| `numeric.out_of_range` | A result is outside its type's range: an `i64`, a `duration`, an instant, a `civil_datetime`, the wall clock of a `zoned_datetime` (TYPE-2) or a count of a `tenor`; or a `str` is repeated a count below zero; or a `sample` of core's `format` or `debug_print` is below 1 (core's FMT-8); or the step of a slice is 0 as the program runs, for a type whose slice is core's (EXPR-35, GEN-19f); see the core [numeric](https://github.com/hhenson/hgl_core/blob/main/spec/numeric-operators.md), [scalar operator](https://github.com/hhenson/hgl_core/blob/main/spec/scalar-operators.md) and [formatting](https://github.com/hhenson/hgl_core/blob/main/spec/formatting.md) contracts |
| `numeric.invalid_tolerance` | A tolerance of `==` or `!=`, `abs` or `rel`, is negative or not finite; see the [core numeric contract](https://github.com/hhenson/hgl_core/blob/main/spec/numeric-operators.md) |
| `date_time.zone_resolution` | A literal's zone is absent from the selected provider's catalog; its written offset disagrees with the zone at the written instant; or, with no offset written, its instant is outside the years 1 to 9999 (LEX-12) |
| `tenor.mixed_units` | A sum or a difference of a `tenor` of business days and one of months and days; see the core [scalar operator contract](https://github.com/hhenson/hgl_core/blob/main/spec/scalar-operators.md) |
| `convert.invalid` | A conversion fails under `invalid: .fail`, or a checked conversion's Err is raised, given where its value is expected (ERR-5, ERR-15); see the core [scalar operator contract](https://github.com/hhenson/hgl_core/blob/main/spec/scalar-operators.md) |
| `yield.negative_duration` | Both yield operands succeeded; delay is negative |
| `schedule.non_positive_duration` | A wake asked of the scheduler or the alarm with a `duration` that is not more than zero, other than a zero in `start`, whose value the compiler does not see (TIME-8) |
| `yield.non_increasing_time` | Resolved target does not exceed the previous target |
| `graph.depth_limit` | Graph calls being wired one inside another pass the implementation's bound, as calls that no ordinary value ends do; wiring fails at the call that passes it, in construction, before the run's first cycle (FN-3, RUN-4) |
| `graph.instance_limit` | The layouts of the candidates and the block of a `dispatch` for the arguments that its calls give pass the implementation's bound; wiring fails at the call that passes it (GEN-39g, GEN-42). Or the instances of a `mesh` do, at the ask that passes it (GEN-40, MESH-9) |
| `run.end_and_length` | A run's configuration gives both an `end` and a `length`; refused before the run's graph is built. See the [core execution contract](https://github.com/hhenson/hgl_core/blob/main/spec/execution.md) (CRUN-2) |
| `run.bounds` | A run's start or end is outside the instants a run may have: a start before the earliest start, or an end after the latest end. See the [core execution contract](https://github.com/hhenson/hgl_core/blob/main/spec/execution.md) (CRUN-3) |
| `trace.before_start` | Proposed: eval input before the resolved start (ERR-19, TST-7) |

Where a primary location is the later of two, order a module's files with its
unnamed file first and its parts by part name, and each file by source order.
A test-only declaration is later than any other declaration of its module, and
a declaration later than any import. `import.cycle` is reported once for each
set of modules that import one another: at the first import into the set, in
that order, of its first module by path. `struct.inheritance_cycle` is
reported once for each set of structs that inherit from one another: at the
parent, among the set, of its first struct in that order.
`graph.recursive` is reported once for each set of graphs that reach one
another by always-wired calls (FN-3). A set holds every graph that reaches
one of its graphs and is reached from it, so two sets share no graph. A
graph alone is a set where it so calls itself. Graphs `a` and `b` that
call each other and a graph `c` that calls itself are two sets, with a
report each. A graph that calls itself and is also on a way round through
other graphs is in their set, and has no report of its own. The report is
at the first such call to a graph of the set, in its first graph in that
order. It names the graphs on the way round through that call.

The source and execution catalogs are disjoint, but for two codes.
`store.key_type` is a source rejection where the two uses are in one
program, and an execution failure where they are not. Proposed: where they
are in one program whose text does not fix both keys it is no source
rejection, and an execution failure where the two keys are equal (TIME-18). `key.unstable` is a
source rejection where a type says it, that of the key or of what is given
as one, and an execution failure for what an `any` holds and for the struct
that a value of an abstract one is (TYPE-1). Proposed:
`store.reserved_key` is a third, a source rejection where the program's
text fixes the key, and an execution failure where it does not: as the
graph is built, where the key is fixed then, and as the call is evaluated,
where the run decides the key, where a hook evaluates what its time-zone
provider decides, or where an application's statement makes the call
(TIME-15).
A failure whose code no module accepts (ERR-16) still fails;
no `raises` names it. Delta equality/bounds checks require
prior typing/formation; provider-backed key checks use the required run context.
The numeric code applies to a raised Err, not to IEEE division or an Err
kept as data. Other arithmetic codes are defined only when separately agreed.

A code that an `expect` lists (FN-20) is a source rejection and an
execution failure as well, and needs no row of the source catalog for
it. A listed code that has such a row, as `key.unstable` has, keeps that
row for its own rejection, of its own category.
It is a source rejection, of category `constraint` and at the call, where
the call is compiled with constants of which the condition is false, and
an execution failure where the condition is found false as the program
runs. The report of the source rejection gives the condition as written
and names the line of the declaration that states it. A condition whose
value needs a provider is found false only as the program runs
(NATIVE-7). A value function that gives a `result<U, error>` is the exception
as the program runs: the error is the `err` it gives (ERR-5), result
data, and an execution failure only where its caller raises it.
In the condition of an `expect` a parameter is its value, and no
temporal input of its function for `endpoint.argument`: an endpoint
operation given one there has that code (FN-20), `delta_value` of a
`ref` parameter included, which is `ref.read` in a `when` or in `stop`. A `ref`
parameter read any other way there is `ref.read` (FN-16).

## Warning annotation

```ebnf
warning_annotation = "@", "suppress_warning", "(", STRING_LITERAL, ")" ;
```

- **ERR-10.** At a named function, `@suppress_warning("node.no_activation")`
  acknowledges the dormant-handler warning for that declaration. Other strings
  are checked against the warning catalog: a string that is no code of
  the table below rejects, at the string (`warning.unknown`):
  `@suppress_warning("node.no_activations")`. Suppression
  cannot hide source errors. A warning never satisfies `assert raises`.
  A program error with the same code can, where a registry declares
  it (ERR-16, TST-10).
  `@suppress_warning("date_time.offset_chosen")` acknowledges that warning for
  the literals of that function, in the run's log too (LEX-12). Elsewhere,
  writing the offset ends the warning, or for a skipped time, writing the
  time taken. Where a time occurs twice and the offset taken has seconds, no
  literal can write it (LEX-19): outside a function that warning stays.
  An expression statement that holds no call, assignment, or `return` at
  any depth has no effect, and its dropped value is a warning,
  `statement.no_effect`: `a + 1` on a line of its own. In a graph so is a
  call written as a statement that has a result and does nothing. The
  statement then holds no assignment or `return` at any depth. One in an
  argument acts on the graph around the call: it can change a `var` there
  (CTRL-4), or return from that graph (CTRL-5), as
  `charge(if early { return 0 } else { x })` does where a `const` `early` is
  true. And of the statement and all that it calls, the calls among its
  arguments included, none is a sink, a call or an ask of FN-3, item 4, a
  value function or a value candidate that wiring evaluates, or an `expect`
  that wiring checks (FN-20). What wiring evaluates runs, and can `put` into
  the store (FN-9), print (core's DBG-2), change a `var` (FN-15) or fail. An
  example is `charge(x)` on a line of its own in `invoice` of
  [`examples.invoice`](functions-and-phases.md#rules). The message names
  core's `null_sink`: `null_sink(charge(x))` keeps the node and ends the
  warning. No other call is reported: not one that a `let` binds, one in
  value code or in a hook, or one for which the answer depends on a generic
  argument or on a function that a parameter holds. Nor is a block or an
  `if` that assigns. The expression that
  ends the block of an `assert raises` is not reported either: it is
  evaluated for the error it raises (TST-10), as in
  `assert raises("numeric.division_by_zero") { 7 // 0 }`. The rule
  holds as written for the statements before it.

| Warning code | Condition |
| --- | --- |
| `date_time.offset_chosen` | A `zoned_datetime` literal with no offset whose local time occurs twice, or does not occur, in its zone (LEX-12); the literal |
| `key.unstable_struct` | The type of a key that goes by the whole of an abstract struct is written, and the program knows a struct that inherits from that one and holds an `f64` or a `frame<Row>` (TYPE-1, FRAME-6); the key's type |
| `mesh.key_struct` | A `mesh` whose key names parts and not `type` has a candidate for a struct below its key's, so the struct that asks first chooses for all that share the key (GEN-40); the key |
| `mesh.no_ask` | An application calls a `mesh` that no mesh asks in line, and none of whose implementations asks one (MESH-10); the name of the function that its run statement takes |
| `name.hides_function` | A parameter of a function type that takes the name of a function or an operator, which it hides in its scope (UNIT-12); the binding |
| `name.hides_declaration` | A local, declared by `let`, `var`, `state`, `cache` or `inject`, that takes the name of a module declaration, one of the test scope among them, of a `use` of its file, or of the prelude, which it hides in its scope, where `name.hides_function` is not its warning (UNIT-12); the binding |
| `node.no_activation` | The dormant-handler warning: `modified([])` in a node that injects neither `scheduler` nor `alarm`, or that uses the one it injects neither in `start` nor in a handler whose header subscribes to an input and has no `scheduled()` alone or as a top-level conjunct (TIME-3); the selector |
| `operator.candidates_tie` | Two candidates of an operator that some call would match equally, with no other candidate the more specific for it (GEN-6); each of the two candidates |
| `requires.excluded` | Type or value that a membership of a `requires` lists and that every call rejects: what a function called, or a struct or a native type applied, in the signature, in the body, or in the body of a function called there requires of an operator does not hold of it (GEN-16i, NATIVE-8); the type or the value in the list |
| `requires.incomplete` | Use of an operator in a body whose `requires` states the use and leaves out an option it gives, or names one it does not give, or gives an option another type or constant (GEN-16i); the operator's symbol or name |
| `requires.unused` | Named operator requirement of a declaration that is no candidate: one that states no use of its operator in the body, or names the options of no use that it states, where another names those of each (GEN-16i); the requirement |
| `statement.no_effect` | Expression statement that holds no call, assignment, or `return`, its value dropped; the expression. In a graph, a call written as a statement that has a result and holds no assignment or `return` at any depth, where of the statement and all that it calls none is a sink, a call or an ask of FN-3, item 4, a value function or a value candidate that wiring evaluates, or an `expect` that wiring checks (ERR-10); the call |
| `switch.return_value` | A `return` takes a name as its value, with a label behind it on the same line, as in `return case default:`, wherever it stands (CTRL-6); the name |

Accepted illustration, complete module:

```hgl
module examples.recovery

const fn price_or_zero(book: dict<str, i64>, key: str) -> i64 {
    let price = get(book, key)
    if price == null { return 0 }
    return price
}
```

`price` holds the result of `get` (ERR-15): `price == null` takes its
`i64?` form, null for a key the book has not, and `return price` its `i64`.
Returned before that test, `price` gives the value, or raises its error,
coded `value.missing_key`, for such a key. A strict lookup, `book[key]`,
fails with that code too. Conformance planned.

Accepted illustration, complete module, a child read when it runs (ERR-14):

```hgl
module examples.child_reads

fn at(parts: list<i64, 2>, slot: i64) -> i64 {
    when { return parts[slot] }
}

fn checked_at(parts: list<i64, 2>, slot: i64) -> result<i64, error> {
    when { return parts[slot] }
}

fn keyed(book: dict<str, f64>) -> f64? {
    when all_valid(book) { return book["a"] }
}

fn checked_keyed(book: dict<str, f64>) -> result<f64, error> {
    when all_valid(book) { return book["a"] }
}

fn entry(d: dict<str, i64?>) -> i64? {
    when all_valid(d) {
        if valid(d["b"]) { return d["b"] }
    }
}

test child_reads {
    assert eval keyed(book: [{"b": 1.0}, {"a": 2.0}]) == [null, 2.0]
    assert eval entry(d: [{"a": 1}, {"b": null}, {"b": 2}]) == [_, null, 2]
}
```

With position 0 alone published, as 3, and `slot` publishing 0 and then 1,
`at` publishes 3 and then fails with `value.unset_read`; `checked_at`
publishes `ok(3)` and then an `err` whose error has that code, and does not
fail. Deliberate rejection: `return parts[1]` in either, a child at a
constant index that nothing admits (`payload.unguarded`). `all_valid(book)`
admits the entries `book` holds, and cannot show that `"a"` is among them:
while the book holds `"b"` alone, `keyed` publishes null, `checked_keyed`
an `err` coded `value.unset_read`, and the same read for an `f64` result
fails its node with that code. Under `when valid(book["a"])` the read is
guarded and is checked no further.

In `entry` the child's type is itself nullable. While `d` has no `"b"`, or
its entry is not valid, as after a mapped child's `invalidate(out)`,
`valid(d["b"])` is false and `entry` is silent. It publishes the null that
is published to the entry. Without that guard, `return d["b"]` fails its
node with `value.unset_read` while the entry is not valid: the result is
the child's own type, and a null there would be a published one (TIME-9,
ERR-15). Conformance planned.

Accepted illustration, complete module, a `let` that holds an endpoint
(ERR-14, FN-16, TYPE-12):

```hgl
module examples.held_endpoints

fn guarded(a: i64) -> i64 {
    when valid([]) {
        let x = a
        if valid(x) { return x }
    }
}

fn entry(book: dict<str, f64>) -> f64 {
    when {
        let held = book
        if valid(held["a"]) { return held["a"] }
    }
}

fn designated(ref low: i64, high: i64, first: bool) -> ref i64 {
    when valid(first) {
        let chosen = low
        if first { return chosen }
        return high
    }
}

fn ticked(tick: signal, a: i64) -> bool {
    when valid(a) {
        let seen = tick
        return modified(seen)
    }
}

test held_endpoints {
    assert eval guarded(a: [_, 5]) == [_, 5]
    assert eval entry(book: [{"b": 1.0}, {"a": 2.0}]) == [_, 2.0]
    assert eval ticked(tick: [true, _], a: [1, 2]) == [true, false]
}
```

Each `let` writes no type, holds the endpoint and reads nothing. `x` is the
input `a`: `valid(x)` asks it, and `return x` reads it under that guard, as
it would under `valid(a)`. `held` is `book`, so `held["a"]` is the child
`book["a"]`, guarded by `valid(held["a"])`. `chosen` is the `ref` parameter
`low`, and `return chosen` designates as `return low` does. `seen` is the
signal. Deliberate rejections: in `entry`, `return held["a"]` with no guard
of that child (`payload.unguarded`), as `return book["a"]` is; in
`designated`, `return chosen + 1`, a read of a `ref` parameter (`ref.read`,
at `chosen`); in `ticked`, `seen` given where a value is required, as
`tick` is refused there; and, for `quote: result<i64, error>` and
`let held = quote`, `held.value` under `is_ok(quote)`, the tag being a fact
of the name it tested (`result.required_variant`). `var held = book`, and a `let`
that writes the type, `let held: dict<str, f64> = book`, read `book` whole,
and `held["a"]` is then no endpoint. Conformance planned.

Accepted illustration, complete module, index evaluated at a `let` that
holds a child endpoint (ERR-14):

```hgl
module examples.held_index

fn held(parts: list<i64>, i: i64) -> i64 {
    when valid(parts) && valid(i) {
        var at = i
        let entry = parts[at]
        at = 0
        if valid(entry) { return entry }
    }
}

fn bad_index(parts: list<i64>, z: i64) -> i64 {
    when valid(parts) && valid(z) {
        let entry = parts[1 // z]
        return 0
    }
}

test held_index {
    assert eval held(parts: [[10, 20]], i: [1]) == [20]
    assert raises("numeric.division_by_zero") {
        eval bad_index(parts: [[10, 20]], z: [0])
    }
}
```

In `held`, `at` is evaluated once at `let entry = parts[at]`, so the later
assignment `at = 0` does not change which element `entry` holds. In
`bad_index`, `entry` is never used, and `1 // z` still fails at the `let`
when `z` is 0. Conformance planned.

## Result forms

The rows for `delta_value` and `removed_value` assume the endpoint
permits the read (TIME-1, TIME-9, FN-16).

| Form | Operand | Gives | Rejects |
| --- | --- | --- | --- |
| `ok(value)` | A T, where the place expects `result<T,E>` | That result, a success; of a connection, one that holds a whole T and ticks and is valid as ERR-15 has it | `result.context_type` |
| `err(value)` | An E, where the place expects `result<T,E>` | That result, a failure | `result.context_type` |
| `is_ok(value)`, `is_err(value)` | A `result<T,E>` | A `bool`; a tag fact for an immutable binding | `type.mismatch` |
| `binding.value` | A binding proved a success | The T | `result.required_variant` |
| `binding.error` | A binding proved a failure | The E | `result.required_variant` |
| `outcome` where `result<T, error>` or `result<T, error>?` is expected, or bound by a `let` that writes no type | A `result<T, error>`: what a call gives whose function, or whose operator's selected candidate, gives one, or what a binding holds (ERR-15) | The result itself | None |
| `outcome` where T is expected, an operand among them | An ordinary `result<T, E>`, where E is the function's own in a value function that gives a `result<U, E>`, and `error` elsewhere (ERR-5) | The T; a failure is raised: it leaves a function that gives a result as its failure, fails the node in a `when` and the source in its body, fails the phase of a lifecycle hook, of a graph's building, and of a test's or an application's statements, and is an execution failure in any other value function | `result.propagation_type` |
| `outcome` where `T?` is expected, compared with `null` among them where T is not nullable | An ordinary `result<T, error>` | The T, or null for a failure | None |
| A connection where a connection of another of these types is expected | A T, a `T?`, a `result<T, error>` or a `result<T?, error>`, in composition, T not nullable | As ERR-15's table has it; nothing is read or raised | `type.mismatch`; for an operator, `operator.no_candidate` where no candidate is left |
| `parts[i]` where `result<T, error>` is expected | A child of a type with children read when it runs (ERR-14) | `ok` of its value, null for an optional child that TIME-9 reads as null; `err` coded `value.unset_read` for any other child that is not valid | None |
| `delta_value(x)` where `result<delta<T>, error>` is expected | An endpoint (ERR-14) | `ok` of the delta; `err` coded `value.unset_read` where the endpoint has no delta in the cycle | None |
| `removed_value(x)` | A window, where `result<V, error>` or `result<V, error>?` is expected (ERR-14) | `err` coded `value.unset_read` at a sample or where no value left, otherwise `ok` of the value that left | `payload.unguarded` elsewhere |
| `error(message: text, code: code)` | A `str`, and a `str?` | An `error` | `type.mismatch`; `error_code.unknown` for a `code` written as a string literal that is no accepted code of its module (ERR-4, ERR-16) |
| `capture(callable, args...)`, `capture{restart: false}(callable, args...)` | A temporal call | `.value` and `.error` connections | `capture.phase`, `capture.output_field`; `type.mismatch` where the capture is given whole (ERR-7) or `restart` is not a `bool`; `connection.as_constant` where `restart` is a connection (ERR-8) |

Accepted illustration, complete module:

```hgl
module examples.results

errors { "price.negative" }

const fn checked(value: i64) -> result<i64, error> {
    if value < 0 {
        return err(error(message: "negative price", code: "price.negative"))
    }
    return ok(value)
}

const fn doubled(value: i64) -> result<i64, error> {
    let price: i64 = checked(value)
    return ok(price * 2)
}

const fn recovered(value: i64) -> i64 {
    let outcome = checked(value)
    if is_err(outcome) { return 0 }
    return outcome.value
}

const fn or_null(value: i64) -> i64? => checked(value)

const fn or_zero(value: i64) -> i64 {
    let price = checked(value)
    if price == null { return 0 }
    return price
}

const fn trusted(value: i64) -> i64 => checked(value)

const fn present(outcome: result<i64?, error>) -> i64 => outcome

const fn diagnostic(outcome: result<i64, error>) -> str {
    if is_ok(outcome) { return "ok" }
    return outcome.error.message
}

fn required(value: i64) -> i64 {
    when { return checked(value) }
}

fn tagged(value: i64) -> result<i64, error> {
    when { return checked(value) }
}

fn is_failure(value: result<i64, error>) -> bool => is_err(value)

fn lifted_or_null(value: i64) -> i64? => checked(value)

fn wired(const value: i64) -> i64 => checked(value)
```

| Evaluation | Outcome |
| --- | --- |
| `checked(7)` | A success holding 7 |
| `checked(-1)` | A failure holding the error "negative price", code `price.negative` |
| `doubled(7)` | A success holding 14 |
| `doubled(-1)` | The failure of `checked(-1)`, unchanged; the multiplication is not reached |
| `recovered(7)`, `recovered(-1)` | 7, and 0 |
| `or_null(7)`, `or_null(-1)` | 7, and null: the failure's error is not kept |
| `or_zero(7)`, `or_zero(-1)` | 7, and 0: `price` holds the result, whose `i64?` form is null for the failure |
| `trusted(7)`, `trusted(-1)` | 7, and an execution failure with that error: `trusted` declares no result |
| `present` given a success holding 7, one holding null, and a failure | 7; an execution failure coded `value.null`, the read of the null; and an execution failure with the failure's own error |
| `diagnostic(checked(-1))` | "negative price" |
| `required` over the publications 5, -1, 7, with no capture | Publishes 5; the failure at -1 ends the run, and the 7 is never received |
| `tagged` over the publications 5, -1, -1, 7 | Four ticks: a success holding 5, a failure, the equal failure again, and a success holding 7. The node does not fail |
| `is_failure` over a success, a failure, a failure | `false`, `true`, `true`: `is_err` lifted over the connection |
| `lifted_or_null` over the publications 7, -1 | Publishes 7, then null |
| `wired(value: 7)`, `wired(value: -1)` | A graph that publishes 7 once, when it starts; and a failure of the graph's building with that error: the call is evaluated as the graph is built (ERR-5) |

Each call of `checked` takes its form from its place (ERR-15): the result
in `recovered` and `or_zero`, whose `let`s write no type, and where
`diagnostic` and `tagged` take one; the `i64` in `doubled`, whose `let`
writes that type and whose failure is then its own, in `trusted`, in
`required`, and in `wired`, a graph whose call of
`checked` gives no connection; and the `i64?` in `or_null` and
`lifted_or_null`, whose call gives a connection. `required` and `tagged` differ only in what their
results expect. As an operand, `checked(value) + 1` takes the `i64`. A
result that a binding holds takes its form the same way: in `or_zero`,
`price == null` takes the `i64?` and `return price` the `i64`; in
`recovered`, `let price: i64 = outcome` before the test gives the value,
or raises the failure.
In `recovered` the early return under `is_err(outcome)` proves `outcome` a
success after it, so `outcome.value` is read; in `diagnostic` the return
under `is_ok` proves it a failure. `error.message` is a `str`; its `code`
is a `str?`, read as ERR-12 says where a `str` is expected. Deliberate
rejections:
`fn lifted_required(value: i64) -> i64 => checked(value)`, whose call
gives a connection of the result where one of `i64` is expected
(`type.mismatch`, ERR-15);
`let missing = ok(1)`, with nothing that says the result's type;
`outcome.value` with no guard, and under `is_err(outcome)`; a
`result<i64, str>` given where an `i64` is expected, in a `when` and in a
`const fn` that returns an `i64` (`result.propagation_type`); and a
function named `ok`. As the selector of a `switch`,
`switch checked(value) { ... }` takes the `i64` as a condition takes a
`bool`, and raises a failure (ERR-15). Conformance planned.

Accepted illustration, complete module, a proof where paths meet (ERR-3,
ERR-12):

```hgl
module examples.proof_paths

enum Side { buy, sell }

const fn price(quote: result<i64, str>, retail: bool) -> i64 {
    if retail {
        if is_err(quote) { return 0 }
    } else {
        if is_err(quote) { return -1 }
    }
    return quote.value
}

const fn sided(quote: result<i64, str>, side: Side) -> i64 {
    switch side {
        case .buy: if is_err(quote) { return 0 }
        case .sell: if is_err(quote) { return -1 }
    }
    return quote.value
}

const fn waited(quote: result<i64, str>) -> i64 {
    while is_err(quote) { return 0 }
    return quote.value
}

const fn present(retail: bool, size: i64?) -> i64 {
    if retail {
        if size == null { return 0 }
    } else {
        if size == null { return -1 }
    }
    return size
}

test proof_paths {
    let good: result<i64, str> = ok(5)
    let bad: result<i64, str> = err("none")
    assert price(good, true) == 5
    assert price(bad, true) == 0
    assert price(bad, false) == -1
    assert sided(good, .sell) == 5
    assert sided(bad, .sell) == -1
    assert waited(bad) == 0
    assert present(true, 5) == 5
    assert present(false, null) == -1
}
```

In `price` each branch returns where `quote` is a failure, so both paths
to `quote.value` have proved it a success. In `sided` the two cases cover
the enum, and each proves it. `waited` leaves its loop only where
`is_err(quote)` does not hold. In `present` both paths prove `size` no
null, so `return size` gives an `i64` and makes no read that can fail
(ERR-12). Deliberate rejections (`result.required_variant`): `price` with
the guard under `retail` alone, one path proving nothing; `sided` over an
enum of three members with a guard under two of them and no `default`,
the member left out counting as a path that proves nothing; and a guard in the
body of a `for`, with `quote.value` after the loop. Conformance planned.

Accepted illustration, complete module, connections of a result (ERR-15):

```hgl
module examples.result_connections

errors { "price.negative" }

fn quote(x: i64) -> result<i64, error> {
    when {
        if x < 0 {
            return err(error(message: "negative price", code: "price.negative"))
        }
        return ok(x)
    }
}

fn find(x: i64) -> result<i64?, error> {
    when {
        if x < 0 {
            return err(error(message: "negative price", code: "price.negative"))
        }
        if x == 0 { return ok(null) }
        return ok(x)
    }
}

fn use_price(price: i64) -> i64 {
    when { return price }
}

fn successes(r: result<i64, error>) -> i64 {
    when { if is_ok(r) { return r.value } }
}

fn checked_price(x: i64) -> i64 => use_price(successes(quote(x)))

fn price(x: i64) -> i64? => find(x)

fn implicit(x: i64) -> result<i64, error> => x

fn explicit(x: i64) -> result<i64, error> => ok(x)

fn implicit_nullable(p: i64?) -> result<i64?, error> => p

fn explicit_nullable(p: i64?) -> result<i64?, error> => ok(p)

test result_connections {
    assert eval checked_price([5, -1, -1, 7]) == [5, _, _, 7]
    assert eval price([5, 0, -1]) == [5, null, null]
}
```

`successes` takes each outcome whole and publishes the prices alone.
Core's `ok_value(r)` publishes the prices that `successes(r)` does, and loses
its value where `r` does; `successes` keeps the last price then. `quote` keeps
its result when `x` loses its value, so over `quote(x)` the two are the same.
In `price` a success that holds null and a failure each publish null.
`implicit` and `explicit` publish the same successes, and neither holds
one once `x` is not valid.

When `p` publishes 5 and then null, `implicit_nullable` and
`explicit_nullable` both give `ok(5)` and then `ok(null)`. A silent
cycle leaves that success in place. Withdrawing the price clears both
results. A later 7 gives `ok(7)`. Changing either return type to
`result<i64, error>` rejects at the return when the program is compiled
(`type.mismatch`, ERR-15).

Deliberate rejections in this module
(`type.mismatch`):
`fn direct(x: i64) -> i64 => use_price(quote(x))`, at the argument;
`let r = quote(x)` and then `return use_price(r)`, at `r`, the binding
being accepted; and `fn returned(x: i64) -> i64 => quote(x)`, at the
return. Each rejects though `x` is never negative. Conformance planned.

Accepted illustration, complete module, a success of a T with parts and a
success taken as a nullable collection (ERR-15):

```hgl
module examples.result_whole_payload

struct Quote {
    bid: i64
    ask: i64
}

fn wrapped(q: Quote) -> result<Quote, error> => q

fn tagged(q: Quote) -> result<Quote, error> => ok(q)

fn passed(q: Quote) -> Quote? => q

fn members(r: result<set<i64>, error>) -> set<i64>? => r
```

| Cycle | `q` | `wrapped(q)` and `tagged(q)` | `passed(q)` |
| --- | --- | --- | --- |
| 1 | `bid` publishes 7 | Not valid | Valid, its `bid` alone |
| 2 | `ask` publishes 9 | Tick: a success of 7 and 9 | Valid, both fields |
| 3 | `ask` loses its value | Not valid | Valid, its `bid` alone |
| 4 | `ask` publishes 10 | Tick: a success of 7 and 10 | Valid, both fields |

Where `r` publishes two successes that each hold the set of 7 alone, `r`
ticks twice, and `members(r)` once, at the first. Conformance planned.

Accepted illustration, complete module (ERR-7, FN-16, TIME-10).

```hgl
module examples.saved_price

fn quote(side: i64, bid: i64, ask: i64) -> ref i64 {
    when modified(side) && valid([]) {
        if side == 1 { return bid }
        if side == 2 { return ask }
    }
}

fn remember(take: bool, ref price: i64) -> ref i64 {
    when modified(take) { return price }
}

fn report(saved: i64, current: i64) -> tuple<i64, i64> {
    when { return (saved, current) }
}

fn prices(side: i64, bid: i64, ask: i64, take: bool) -> tuple<i64, i64> {
    let seen = capture(quote, side, bid, ask)
    let saved = remember(take, seen.value)
    return report(saved, seen.value)
}

fn routed(side: i64, bid: i64, ask: i64) -> i64 => quote(side, bid, ask)

fn routed_prices(side: i64, bid: i64, ask: i64, take: bool) -> tuple<i64, i64> {
    let seen = capture(routed, side, bid, ask)
    let saved = remember(take, seen.value)
    return report(saved, seen.value)
}
```

| Cycle | `side` | `bid` | `ask` | `take` | `prices`, `routed_prices` |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 7 | 7 | _ | _ |
| 1 | 1 | _ | _ | true | (7, 7) |
| 2 | 2 | 8 | 11 | _ | (8, 11) |
| 3 | _ | 9 | 12 | _ | (9, 12) |

In cycle 1, `remember` saves the reference to `bid`. Both readers
sample its 7. In cycle 2, `seen.value` designates `ask`. The ordinary
input `current` follows it immediately. Without another `take`,
`saved` keeps following `bid`. `routed` is a graph that returns the
reference of `quote`: it passes the designation on, and the capture of it
gives the same trace. Conformance planned.

Accepted illustration, complete module:

```hgl
module examples.capture

const fn checked(value: i64) -> result<i64, error> {
    if value < 0 { return err(error(message: "negative price")) }
    return ok(value)
}

fn required(value: i64) -> i64 {
    when { return checked(value) }
}

fn forward(value: i64) -> i64 {
    when { return value }
}

fn failed(failure: error, step: i64) -> bool {
    when modified(step) && valid(step) { return modified(failure) }
}

fn held(failure: error, step: i64) -> bool {
    when modified(step) && valid(step) { return valid(failure) }
}

fn captured_value(value: i64) -> i64 {
    let seen = capture(required, value)
    forward(seen.value)
}

fn captured_events(value: i64, step: i64) -> bool {
    let seen = capture(required, value)
    failed(seen.error, step)
}

fn captured_presence(value: i64, step: i64) -> bool {
    let seen = capture(required, value)
    held(seen.error, step)
}
```

With `step` published on every cycle:

| Cycle | `value` | `seen.value` | `seen.error` valid | `seen.error` modified | Error held |
| --- | --- | --- | --- | --- | --- |
| 0 | 7 | Ticks 7 | No | No | None |
| 1 | -1 | Silent, 7 retained | Yes | Yes | "negative price" |
| 2 | Silent | Silent | Yes | No | "negative price" |
| 3 | 8 | Ticks 8 | Yes | No | "negative price" |
| 4 | -1 | Silent, 8 retained | Yes | Yes | "negative price" |
| 5 | -1 | Silent | Yes | Yes | "negative price" |

`captured_value` publishes 7 at cycle 0 and 8 at cycle 3. `captured_events`
publishes `false`, `true`, `false`, `false`, `true`, `true`, and
`captured_presence` `false` and then `true`. The failure at cycle 5 equals
that at cycle 4 as a value and still ticks; the success at cycle 3 neither
clears the error nor publishes it again. Each failure's `context` names
`required`'s node, the phase `"evaluate"`, and that cycle's evaluation time.
Deliberate rejections: `capture(required, value)` in a `const fn` or in a
`when`; `capture(checked, 1)`, a call evaluated while the graph is built;
`.value` of the capture of a callable that declares no result; and a
capture given whole (`type.mismatch`): `let again = seen`,
`forward(seen)`, and, at the call, `forward(capture(required, value))`,
`return capture(required, value)` and `var whole = capture(required, value)`.
`let price = seen.value` is accepted, and `price` is that connection.
Conformance planned.

Accepted illustration, complete module (ERR-7, ERR-8, CTRL-2, TIME-10,
MAP-10 of core): what a failure ends, and what starts again.

```hgl
module examples.captured_lifetimes

fn share(x: i64) -> i64 { when { return 12 // x } }

fn tally(q: i64, n: i64) -> i64 {
    state runs: i64 = 0
    when {
        runs += 1
        return 1000 * runs + 10 * q + n
    }
    stop { debug_print("closed after {}", runs) }
}

fn bill(x: i64, n: i64) -> i64 => tally(share(x), n)

fn whole(x: i64, n: i64) -> i64 {
    let seen = capture(bill, x, n)
    return seen.value
}

fn once(x: i64, n: i64) -> i64 {
    let seen = capture{restart: false}(bill, x, n)
    return seen.value
}

fn share_alone(x: i64, n: i64) -> i64 {
    let seen = capture(share, x)
    return tally(seen.value, n)
}

fn share_once(x: i64) -> i64 {
    let seen = capture{restart: false}(share, x)
    return seen.value
}

fn by_key(xs: dict<str, i64>) -> dict<str, i64> => map(share_once, xs)

fn table(x: i64) -> dict<str, i64> { when { return {"a": 12 // x} } }

fn picked(x: i64) -> i64 {
    let t = table(x)
    return t["a"]
}

fn picked_value(x: i64) -> i64 {
    let seen = capture(picked, x)
    return seen.value
}
```

| Cycle | `x` | `n` | `whole` | `once` | `share_alone` | `picked_value` |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 2 | 1 | 1061 | 1061 | 1061 | 6 |
| 1 | 0 | 2 | Error. Prints "closed after 1" | Error. Prints "closed after 1" | 2062, and an error. `tally` is outside, and runs with the 6 that `seen.value` keeps | Error; silent, with 6 held |
| 2 | _ | _ | _ | _ | _ | _ |
| 3 | _ | 3 | Error. A new `bill` samples the 0 of `x`. Prints "closed after 0" | _ | 3063. No input of `share` ticks | _ |
| 4 | 3 | _ | 1043. A new `bill` counts from 1 and samples the 3 of `n` | _ | 4043 | 4 |

"Error" is a tick of `seen.error` and none of the result. At the end of
the run `whole` prints "closed after 1", `share_alone` "closed after 4",
and `once` nothing.

`picked` returns `t["a"]`, a selection that designates an entry of the
part's own `t`. At `x = 2`, `picked_value` publishes 6; at `x = 0`,
`table` fails and the part ends with `t`, so `seen.error` ticks and
`seen.value` is silent with 6 held (the entry's endpoint itself is gone,
and a reference saved of it designates nothing, TIME-10); at `x = 3`, a
new part starts and `picked_value` publishes 4.

`by_key` given `{"a": 2, "b": 3}` publishes `{"a": 6, "b": 4}`. When "a"
becomes 0 its part ends, and the entry keeps 6. When "a" becomes 4 and "b"
6, only "b" publishes, 2. When "a" is removed and later added with 4, it is
a new member with a new `capture`, and publishes 3.

Deliberate rejections: `capture{restart: 1}(share, x)` (`type.mismatch`),
and `capture{restart: open}(share, x)` with a parameter `open: bool`
(`connection.as_constant`). In parsing: `capture{}(share, x)`, which has no
entry, and `capture{retry: true}(share, x)`, an unknown name. Conformance
planned.

Accepted illustration, complete module (ERR-8, condition 3, and TIME-10): a
captured part that is given a connection as a reference, with `modified` and
`valid` as [TIME-9](temporal-model.md#rules) declares them.

```hgl
module examples.captured_designations

fn refuse(ref target: i64) -> i64 {
    when modified(target) {
        let refusal: result<i64, error> = err(error(message: "refused"))
        return refusal
    }
}

fn refuse_beside(ref target: i64, x: i64) -> i64 {
    when modified(target) && valid([]) {
        let refusal: result<i64, error> = err(error(message: "refused"))
        return refusal
    }
}

fn refusals(x: i64) -> str {
    let seen = capture(refuse, x)
    return seen.error.message
}

fn refusals_beside(x: i64) -> str {
    let seen = capture(refuse_beside, x, x)
    return seen.error.message
}

test a_publication_starts_no_new_part {
    assert eval refusals(x: [_, _, 7]) == ["refused", _, _]
}

test an_ordinary_input_that_ticks_starts_one {
    assert eval refusals_beside(x: [_, _, 7]) == ["refused", _, "refused"]
}
```

In the first cycle `target` is given the endpoint of `x`, which holds no
value yet, and both parts fail. The 7 is a publication of that endpoint, so
the part of `refuse` stays ended. That of `refuse_beside` takes `x` as an
ordinary input too, which ticks: a new part starts, its `target` is newly
designated, and it fails again. Core's
[captured_reference.hgl](https://github.com/hhenson/hgl_core/blob/main/tests/conformance/runtime/captured_reference.hgl)
has the first, and a designation that starts a new part; conformance of the
second is planned.

Accepted illustration, complete module (ERR-7, ERR-8, FN-3, FN-9,
CTRL-17, RUN-4).

```hgl
module examples.child_construction

fn scale(n: i64, const k: i64) -> i64 { when { return n * k } }

fn quote(b: bool, n: i64) -> i64 {
    inject global_state
    if b {
        let k: i64 = get(global_state, "factor")
        scale(n, k)
    } else { n }
}

fn early(b: bool, n: i64) -> i64 {
    inject global_state
    let k: i64 = get(global_state, "factor")
    if b { scale(n, k) } else { n }
}

fn watch(b: bool, n: i64) -> str? {
    let seen = capture(quote, b, n)
    return seen.error.code
}

fn scaled(b: bool, n: i64) -> i64 {
    inject global_state
    if b {
        let factors: list<i64> = get(global_state, "factors")
        var total = n
        for k in factors { total = scale(total, k) }
        total
    } else { scale(n, 1) }
}

fn save(factors: list<i64>) {
    inject global_state
    when { put(global_state, "factors", factors) }
}

fn stored(b: bool, n: i64, factors: list<i64>) -> i64 {
    inject global_state
    put(global_state, "factors", [2, 3])
    save(factors)
    return scaled(b, n)
}

const fn share(d: i64) -> i64 => 6 // d

fn shares(ds: dict<str, i64>) -> dict<str, i64> => map(share, ds)

fn scaled_all(ns: dict<str, i64>, const d: i64) -> dict<str, i64> =>
    map(fn(n: i64) => scale(n, share(d)), ns)

fn chosen(b: bool, n: i64, const d: i64) -> i64 {
    if b {
        if share(d) > 3 { scale(n, 2) } else { n }
    } else { n }
}

fn read_factor(n: i64) -> i64 {
    inject global_state
    when {
        let k: i64 = get(global_state, "factor")
        return n * k
    }
}

fn later(b: bool, n: i64) -> i64 {
    if b { read_factor(n) } else { n }
}

fn watch_later(b: bool, n: i64) -> str? {
    let seen = capture(later, b, n)
    return seen.error.code
}
```

Each eval starts with an empty store, `n` is `[7, 8]`, and `b` is
`[false, true]` unless the row says otherwise:

| Call | Outcome |
| --- | --- |
| `watch` | Fails at startup (`value.missing_key`), before the first cycle: wiring evaluates the read in the arm. The error stream ticks nothing |
| `watch`, `b` false throughout | The same |
| `watch_later` | `[_, "value.missing_key"]`: the read is in a handler |
| `early`, `b` false throughout | Fails at startup (`value.missing_key`) |
| `scaled` | Fails at startup (`value.missing_key`), whatever `b` is |
| `stored(b: [false, true, _, false, true], n: [1, _, 10, _, _], factors: [[2, 3], _, [2, 3, 5], _, _])` | `[1, 6, 60, 10, 60]`. The arm has two passes each time it starts, though the store holds three factors from the third cycle |
| `chosen`, `d` 0, `b` false throughout | Fails at startup (`numeric.division_by_zero`) |
| `chosen`, `d` 0 | Fails at startup, before the first cycle |
| `chosen`, `d` 1 | `[7, 16]` |
| `shares(ds: [{"a": 2}, {"b": 0}])` | Publishes 3 for `"a"`. In the second cycle the child of `"b"` divides by zero, and the run fails in evaluation (`numeric.division_by_zero`). `share` is lifted: with no entry it is never evaluated |
| `scaled_all(ns: [_, _], d: 0)` | Fails at startup (`numeric.division_by_zero`), though no child is ever made: `share(d)` stands in the body of a graph |

Conformance planned.

## Error-code registry

Accepted illustration, complete module (ERR-10, ERR-16, TST-10).
The return raises the declared error (ERR-5). Without the registry,
the literal and the expectation reject at source checking
(`error_code.unknown`, `test.raises_code`). Conformance planned.

```hgl
module examples.warning_spelling

errors { "node.no_activation" }

const fn refused() -> result<i64, error> =>
    err(error(message: "refused", code: "node.no_activation"))

const fn checked() -> i64 => refused()

test declared_code {
    assert raises("node.no_activation") { let value = checked() }
}
```

Accepted illustration, two complete modules (ERR-16, ERR-4, TST-10):

```hgl
module examples.orders

errors {
    /** The quantity is not a whole number of lots. */
    "order.lot",
    /** The order is refused for a reason given elsewhere. */
    "order.refused",
}

export const fn whole_lots(quantity: i64) -> result<i64, error> {
    if quantity % 100 != 0 {
        return err(error(message: "quantity must be whole lots", code: "order.lot"))
    }
    return ok(quantity // 100)
}

const fn refused(cause: error) -> error => error(message: "order refused", code: cause.code)

export fn lots(quantity: i64) -> i64 {
    when { return whole_lots(quantity) }
}

test a_refused_order_stops_the_run {
    assert raises("order.lot") { eval lots(quantity: [250]) }
}
```

```hgl
module examples.desk

use examples.orders::{lots}

fn sized(quantity: i64) -> i64 => lots(quantity) * 2

test refused_through_orders {
    assert raises("order.lot") { eval sized(quantity: [250]) }
}
```

| Source | Observation |
| --- | --- |
| `assert raises("order.lot")` in either module | Accepted: `examples.orders` declares the code, and `examples.desk` imports that module. Each test passes: 250 is no whole number of lots |
| `assert raises("order.lott")` in either module | Rejects (`test.raises_code`): no module declares it |
| `error(message: "bad lot", code: "order.lott")` in either module | Rejects where it is written (`error_code.unknown`) |
| `error(message: "bad lot", code: "order.lot")` in `examples.desk` | Accepted: a module makes an error with a code of a module it imports |
| `code: cause.code` in `refused` | Accepted and not checked, whatever code `cause` holds |
| `error(message: "null read", code: "value.null")` in either module | Accepted: the catalogue's execution codes are accepted in every module |
| `errors { "order.lot" }` in `examples.desk` | Rejects (`error_code.duplicate`): a module it imports declares the code |
| A second block, `errors { "order.late" }`, in `examples.orders`, in this file or in a part | Rejects (`error_code.duplicate`), at the later block |
| `"order.lot"` twice in the block, or `"value.null"` in it | Rejects (`error_code.duplicate`): `value.null` is an execution code of the catalogue |
| `"type.mismatch"` or `"statement.no_effect"` in the block | Accepted: the catalogue lists the one as a source rejection only and the other as a warning only, so neither is an execution code, and each is then a code of `examples.orders` |
| `"trace.before_start"` in the block | Accepted while its row begins "Proposed:" (ERR-19): it is then a code of `examples.orders`. Once that code is agreed it rejects (`error_code.duplicate`), as `value.null` does |
| `assert raises("trace.before_start")` in either module, with no block that declares it | Rejects while its row begins "Proposed:" (`test.raises_code`) |
| `errors { }` | Rejects as syntax (`syntax.expected_token`): a block holds a code |
| `let errors = quantity % 100` in `whole_lots` | Accepted: `errors` is a name there |

The rejections are source rejections, made where the program is compiled;
nothing of the registry is read when a program runs. Conformance planned.

## Checked-division propagation

Accepted temporal declaration fragments, with an admitted publication of
each input, a zero for `step`; `error` is a member of the `zero` option's
enum:

```hgl
fn checked_data(value: f64) -> result<f64, error> {
    when { return value /{zero: .error} 0.0 }
}

fn propagated(value: f64) -> f64 {
    when { return value /{zero: .error} 0.0 }
}

fn failed(count: i64, step: i64) -> i64 {
    when { return count // step }
}
```

`checked_data` publishes an ordinary Err carrying `numeric.division_by_zero`;
it does not fail the node and cannot satisfy an escaping-error assertion.
In `propagated` the same division is given where an `f64` is expected and
takes that form (ERR-15): the error is raised, and the node fails under
ERR-5, with no successful output publication. `failed` gives no result
anywhere: `//` of two `i64` defaults to the `fail` policy (core's NUM-12),
under which a zero divisor fails the node with the same code (NUM-3). These
are the catalogued execution code's two conditions. Core owns the
[numeric observations](https://github.com/hhenson/hgl_core/blob/main/spec/numeric-operators.md);
executable conformance is planned.

## Nullable value refinement

- **ERR-12.** An ordinary `T?` value given where a T is expected is read
  as its value: the place tries it, and a null fails the read with the code
  `value.null`, an execution failure raised as a result's failure is
  (ERR-5). An assignment through a place that holds one tries it the
  same way (GEN-20g). A connection of `T?` is not read so: it rejects at each place
  of ERR-15 that expects a connection of T (core's `not_null` gives one),
  though no null would ever be
  published. A structural child selected through a nullable is a
  connection of its own, and no such place (ERR-15, TIME-9). Nor is
  `next` one in `next.bid = price`, for a connection `next` of `Quote?`:
  the assignment asks for no `Quote`, and nothing is read (GEN-21c). What
  is assigned is still taken as ERR-15 says: a connection of `f64?`
  rejects there.
  An immutable
  nullable parameter or local may be tested directly against null: that
  same binding is a T on paths proving a non-null value, including after
  a terminating null branch and where every path that reaches the read
  has proved it (ERR-3). Its read there does not fail, and it is given
  there as a T. A test `x is S` that holds proves a value too (EXPR-34).
  A `null` written where a T is expected rejects (TYPE-14).
  A null test establishes value presence, not temporal input validity.
  In a graph `p == null` is true of a connection `p` that has lost its
  value, as of one that holds a null (FN-11). Where `p` is a cast settled as
  the graph is built, or a `let` that holds one, the test is settled there
  too, whatever value the connection has, and it proves a value of the
  `let` (EXPR-34, condition 9).

The accepted `value_or_zero` example in [types and values](types-and-values.md)
uses this refinement. Accepted fragments, reads that may fail:

```hgl
const fn unchecked(value: f64?) -> f64 => value

const fn halved(value: f64) -> f64 => value / 2.0

fn relayed(value: f64?) -> f64 {
    when { return halved(value) }
}
```

The return of `unchecked` expects an `f64` and is given an `f64?`: it
reads the value, and fails with `value.null` where `value` is null.
The handler of `relayed` reads its input as an ordinary value: over the
publications 3.0 and null it publishes 1.5, and then its node fails with
`value.null`. Deliberate rejections (`type.mismatch`):
`fn relayed(value: f64?) -> f64 => halved(value)`, a graph that gives a
connection of `f64?` to the lifted parameter of `halved`, an `f64`; and
`const fn nothing() -> f64 => null`, a `null` written where an `f64` is
expected. Executable source conformance is planned.

## Core boundary

Core supplies failure channels, owned diagnostic data, runtime capture, and
cleanup behavior. Source checking and code/location contracts belong here.
