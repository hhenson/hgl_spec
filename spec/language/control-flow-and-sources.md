# Control flow and sources

Status: agreed conditionals, switch design, and phase-dependent
iteration, unrolled in composition where the graph is built.
CTRL-16 and CTRL-17 are agreed. CTRL-18, CTRL-19 and SOURCE-5 to SOURCE-8
propose diagnostic codes.
Generator syntax and the shape of a source's body are agreed.
The sentences of SOURCE-2 and SOURCE-3 that begin "Agreed:" are
agreed. The rest of the timing of a `yield` is proposed.

## Grammar

```ebnf
block = "{", [ NL ], [ statement, { NL, statement }, [ NL ] ], "}" ;
statement = local_decl | assignment | return_statement | expression
          | state_decl | cache_decl | inject_decl | lifecycle_block
          | when_statement | for_statement | while_statement | yield_statement
          | switch_statement | assert_statement | output_assignment
          | status_assignment ;
return_statement = "return", [ expression ] ;
if_expression = "if", expression, block,
                [ "else", ( block | if_expression ) ] ;
for_statement = "for", iteration_pattern, "in", iterable, block ;
iteration_pattern = IDENTIFIER, [ ",", IDENTIFIER ] ;
while_statement = "while", [ expression ], block ;
yield_statement = "yield", expression, ":", expression ;
switch_statement = "switch", expression, "{", [ NL ],
                   { switch_case, [ NL ] }, [ switch_default, [ NL ] ], "}" ;
switch_case = "case", const_expression, ":", [ NL ],
              [ statement, { NL, statement } ] ;
switch_default = "default", ":", [ NL ], [ statement, { NL, statement } ] ;
```

Case labels delimit case bodies; a case has no scope of its own (UNIT-12).
Function/phase rules reject misplaced hooks
or statements even where this common block grammar can recognize them.
CTRL-9 places the opening brace of an `if`, `for`, `switch`, `when`, or
`while` body.
`output_assignment` and `status_assignment` are in
[services and adaptors](services-and-adaptors.md), and each is a
statement of an adaptor's body alone (SVC-10, SVC-49).

## Agreed rules

- **CTRL-1.** In composition a condition that is an ordinary value chooses
  which branch to compose, in wiring (FN-3). A temporal condition there
  selects a child graph at runtime. A value or node-hook condition executes
  ordinary local control flow. Conditional syntax does not classify a
  function as a node.
- **CTRL-2.** Only the selected temporal child runs. The node of the `if` or
  `switch` evaluates the child at its own rank, the child's start and stop
  included (TIME-2). A changed selector stops
  the old child and starts the selected child fresh. While the selector
  stays valid, silence or a repeat of its value keeps the same child.
  If the condition of a temporal `if` or the selector of a temporal
  `switch` loses its value, the running child stops in that cycle.
  While the condition or selector has no value, no branch is selected.
  When the value returns, the branch it selects starts with fresh
  state, even for the same value as before. Producers composed outside
  the conditional keep their own lifetime. Selecting between pre-existing
  outputs is a different operation from controlling child execution.
  A branch started while the program runs is the child a temporal `if`
  or `switch` selects, or a call of a `dispatch` (GEN-39e). So is one core's
  mapping operators make for a
  member (CTRL-7), a member of a mesh (MESH-2), and a captured part that starts after a failure
  (ERR-8). An input of a node in such a branch, bound to an endpoint that
  is already valid, counts as modified in the
  cycle the branch starts, published in that cycle or not (TIME-3), and
  its `last_modified` (core's END-6) is that cycle's evaluation time: the
  branch's nodes run once with the values held. A `signal` holds nothing
  and has no delta in any cycle (TYPE-12, TYPE-16): it counts as
  modified, and no more is said of it here. The delta of any other such
  input in that cycle (TIME-9) is the value it holds, whole, whatever its
  type but a window and whatever it published in the cycle: the delta
  that takes an endpoint that holds nothing to what this one holds
  (TIME-7), with every
  entry of a dictionary and every position of a list that holds a value in
  `updated`, every member of a set in `added`, every valid field of a
  struct and position of a tuple, the size of a `list<V>`, where it is
  not zero, in `size_modified` (TYPE-16), and nothing removed. An
  endpoint that is valid and has no value to read whole (TIME-1), as a
  struct one of whose fields holds none, has there the delta of the
  children that hold one. A node that starts
  in a branch has seen no earlier delta, so its first holds everything.
  A window is the exception, its delta being one V, which cannot hold it
  whole (TYPE-11): as its branch starts a window counts as modified and
  has no delta, a value arriving in that cycle or not, as where a value
  only leaves one of a duration (TYPE-11), and what it holds is read as
  its value. A child that is a window, a dictionary's entry, a struct's
  field, a tuple's position or a list's position, is so too, and its
  parent's delta has for it what it has for a child that did not change
  (TYPE-16), as in a cycle in which a value only leaves it: no entry in
  `updated` for an entry or a list's position, and null for a field or a
  tuple's position.
  The parent still counts as modified and has its delta, one that names
  no child change where every child is a window.
  All this is of a node in the branch. What a reader outside the
  conditional gets as the branch is selected is CTRL-13's.
- **CTRL-3.** A consumed temporal if without else supplies a typed never-ticking
  branch, not a default scalar. It holds no value, so while it is selected
  the `if`'s value is not valid (CTRL-13). An outputless if has no
  synthetic result; an omitted false branch performs no conditional work.
- **CTRL-4.** Escaping assignments require a prior enclosing declaration. Every
  path reaching a use supplies a binding or forwards its incoming binding.
  A branch block's locals do not escape. Multiple results preserve their
  separate typed connections; forwarding does not turn them into snapshots or
  feedback.
- **CTRL-5.** Return targets the enclosing HGL function. Work after a conditional
  early return belongs to the non-returning continuation and its lifetime.
  Definite assignment ignores paths that have already returned.
- **CTRL-6.** Switch labels are typed source constants (UNIT-13), compared by
  resolved value. Duplicate values reject, including differently spelled
  equal enum members, and `case 1:` beside `case 0x1:`. Two
  labels are duplicates where `==` of the selector's type holds for them,
  and not by their sameness as constants. There is no fallthrough. An
  unmatched selector uses `default`, and with none fails with the code
  `switch.unmatched`, in composition as in a value function or a hook.
  Coverage of an enum, or of a `bool` by `true` and `false`, can establish
  exhaustiveness; partial coverage is admitted.
  `case` and `default` can name values too (LEX-10), so what follows a
  `return` on its line can read in two ways where a label stands there.
  Where it reads as a value and then a label, the `return` takes the
  value: `return case default:` returns the value named `case` and begins
  the default, and `return case case -1:` returns it and begins the label
  of -1. Where it reads as a label alone, as in `return case 2:` and
  `return default:`, the `return` has no value. In parentheses a name is
  always a value: `return (case) default:`. A line break between `return`
  and a label ends the `return` (LEX-5). A label on a line of its own
  leaves no such question, and a formatter puts it there.
  A `return` that takes a name as its value, with a label behind it on the
  same line, is warned of wherever it stands (`switch.return_value`). The
  form of the line alone decides: whichever name it is, and whether or not
  the `return` needs a value. A name in parentheses is not warned of. The
  warning says that the `return` returns the name, and suggests that name in
  parentheses, with the label as it stands: `return (case) case -1:` for
  `return case case -1:`, and `return (case) default:` for
  `return case default:`.

  Codes, each with its primary location:

  - `switch.duplicate_label`: a label that has the value of an earlier one;
    the later label.

- **CTRL-7.** A composition loop is unrolled where the graph is built
  (CTRL-15). Over an ordinary value it receives values; over a
  connection of a fixed-size list, child connections; over a struct, the
  names of its fields. No loop makes a child for each member of a
  collection whose members change while the program runs. Core's
  mapping operators make such children, one per member key/index of a
  dictionary or a list: update keeps the child, removal stops it,
  reinsertion creates fresh state, a child created while the program runs
  starts as CTRL-2 says, and captured temporal connections are bound whole
  and add no membership.
- **CTRL-8.** During node evaluation, traversal uses current values/child views
  with hook-scoped borrowed lifetime. Lists preserve index order; sets promise
  no ordering. A hook's `for` is the one a value function writes (CTRL-12):
  over a list, a set, a dictionary, or a struct, with the names CTRL-12
  gives each, and no other form traverses one. Iteration reads what it
  traverses, so over a `ref` parameter it rejects (FN-16). A `for` with
  one name over a struct traverses the names its type gives and reads
  nothing of the struct, so there it is accepted (CTRL-12). Its passes are
  over what the expression after `in` gave before the first (CTRL-17): a
  hook assigns no input (EXPR-3), and a `state` that the body assigns
  changes no pass. Conditions inside a loop retain their own
  phase rules.
- **CTRL-9.** After `if`, `for`, `switch`, `when`, or `while`, the first `{`
  outside parentheses, brackets, and a symbol operator's configuration
  (EXPR-10) opens the body. A brace that is the next token after `if` opens
  it too, and the `if` then has no condition.
  The expression before it is the condition of an
  `if`, `when`, or `while`, the sequence of a `for`, or the selector of a
  `switch`; `when` and `while` may have none. An expression there that
  contains any other brace is parenthesized. A configured call of a named
  operator or function stands in parentheses as EXPR-10 requires.
- **CTRL-10.** A block whose last statement is an expression has that
  expression's value and type; any other block has none. In a value function
  the condition of an `if` or a `while` is a `bool`: a `bool?` there is
  read, and a null fails the read (ERR-12); a number, or any other type,
  rejects. An `if` whose value is used has the one type its two
  branches' values have, as the entries of a sequence have one (EXPR-9): a
  null branch makes it `T?`, and two types reject. With no `else` its value
  is a `T?`, null where the condition does not hold, which a place that
  expects a `T?` takes and one that expects a `T` reads, failing for that
  null (ERR-12). Where the place expects a type, each branch's value is
  checked against it: a `null` written as a branch where a T is expected
  rejects (TYPE-14). A branch that returns
  from the function gives the `if` no value and takes no part in its type
  (CTRL-5): `if c { return 1 } else { 2 }` is an `i64`.
- **CTRL-11.** In a value function, a `var` declared with no value is
  assigned after an `if` when every branch that does not return assigns it,
  so not by an `if` with no `else`; after a `switch` when every case that
  does not return assigns it and the cases leave no value out, with a
  `default` or by covering an enum or a `bool` (CTRL-6); and never by a
  loop's body,
  which may run no times. A `var` whose type is written `T?` is null where
  it is declared with no value, as an omitted parameter of that type is
  (UNIT-8): it is assigned from there, and after a loop holds what the loop
  last gave it, or null.
- **CTRL-12.** In a value function, `for item in items` runs its body for
  each element of a list, in index order, or of a set, and
  `for key, value in entries` for each key and value of a dictionary. A
  set and a dictionary promise no order. What the loop iterates is read
  once, and an assignment in the body changes no pass (CTRL-17). Over an
  endpoint whose type has a plain abstract struct in it, so that there is
  no value to read, the loop binds the children (TIME-9a, condition 3).
  Over a struct it runs its body
  for each field, as in composition (CTRL-15), in a hook as in a value
  function: `for name in quote`, or `for name, value in quote`. In a
  `when` or in `stop`, over an input or a child of one, the form with one
  name reads nothing of the struct: the names come from the type, as they
  do over an `atomic<S>` in composition (CTRL-15). So it needs no guard of
  the struct, and it takes a `ref` parameter. An index on the way to the
  struct is read as any expression is: `for name in rows[i]`, `i` an
  input, needs `valid(i)`. Each read the body makes by the name,
  `getattr_(quote, name)`, is the read of that field (GEN-19): where
  `name` is `"bid"` it needs what `quote.bid` needs (TIME-1, TIME-4). The
  form with two names binds every field's value, so it reads the struct
  whole, or binds every field's child where the struct has a plain
  abstract one in it (above). Either way it needs `all_valid(quote)`
  (TIME-1), or `valid(quote)` where `quote` is an `atomic<Quote>`, and
  over a `ref` parameter it rejects (FN-16). In `start` both forms
  reject over an input or a child of one (`input.lifecycle`): `start`
  runs before any input has a value (TIME-5). One
  name over a dictionary, two over a list, a set, or a range (EXPR-16),
  and any other type after
  `in` reject with `type.mismatch`; a nullable list, set, or dictionary there is read, and a
  null fails the read (ERR-12). `while condition { ... }` repeats its body
  while the condition holds; the form with no condition is a source's (SOURCE-4) and
  rejects there. A `switch` there selects on a `bool`, `i64`, `str`, or enum
  value. Each label is a constant of the selector's type (CTRL-6): a
  literal, an enum member, a constant (UNIT-13), a generic value
  parameter, a field or an entry of a constant, `case STEPS[0]:` (FN-1),
  or an operator on those, `case WIDTH + 1:`. A label whose evaluation
  fails, `case 1 // 0:`, rejects with `constant.failure` (ERR-9), and a
  constant index outside a list of a fixed size with `list.index` alone
  (EXPR-7; the code is GEN-33's, proposed). A `switch` is a statement and
  has no value.

  Codes, each with its primary location:

  - `while.condition`: a `while` with no condition in a value function; the
    `while`.

- **CTRL-13.** In composition the condition of an `if` is a `bool`, an
  ordinary value or a connection (CTRL-1). An ordinary `bool?` there is
  read where the graph is built, a null failing that phase (ERR-5,
  ERR-12). A connection of `bool?` rejects (`type.mismatch`), but where
  a null test has proved the binding a `bool` (ERR-12). Any other type
  rejects. An `if`
  whose value is used has the one type its branches' values have, and two
  types reject (CTRL-10). It is a connection when its condition is one or
  either branch's value is, and an ordinary value in a branch is then
  wired as a constant (FN-3). Under a temporal condition that connection
  follows the selected branch's result: after a change of branch it is not
  valid where that branch's result holds no value, until the branch
  publishes. While the condition has no value, the connection is not
  valid (CTRL-2). If the connection loses its value this way, its
  active readers wake once without a tick (TIME-3) and its
  `last_modified` becomes null (core's END-6). A connection that was not
  valid already gives no such wake.
  Its readers read the selected result from the cycle of selection.
  The first selection and each selection after a loss of the condition
  count as a change of branch. In that cycle the connection samples a
  result that holds a value. It ticks once with the value held and
  wakes its active readers, whether or not the
  result publishes then, and also where both branches give the same
  connection. `last_modified` of the connection is that cycle's evaluation
  time, as CTRL-2 has it for an input of a branch that starts. A
  publication of the result in that cycle and the sample are one
  tick. Repeating the condition while it stays valid adds no sample.
  The sample's delta takes the connection from the value it held before
  the cycle to the value it holds now. So a copy that a node keeps from
  the deltas it receives holds, windows aside, what the selected result
  holds, and nothing of the one left behind:

  1. A value that publishes whole, a scalar or an `atomic` among them, is
     given whole, an equal one too. In any other, each key, position and
     field that holds a value now has an update, made by these same
     conditions from what the connection held there. As ever, a child that
     held a value before and whose own delta names no change has none
     (TYPE-16c).
  2. A key, a position or a field that held a value before the cycle and
     holds none now is in `removed`, at every depth: a field of an entry
     that stays is named in the `removed` of that entry's delta.
  3. A set's `added` names the members that the connection did not hold
     before, and its `removed` those it held and holds no more.
  4. A list's `size_modified` is the new size where that differs from the
     size held before, and null elsewhere.
  5. A window that is sampled has no delta, nor has its parent an update
     for it (CTRL-2). One that the selected branch makes itself gives what
     it publishes as an arrival (TYPE-11). A window that held a value, in
     place of which the selected result has none that is valid, is in its
     parent's `removed` as any other child is.
  6. What the connection did not hold is not named as removed, though the
     selected result loses it in that same cycle. At a first selection, and
     at one after a loss of the condition or from a result that held no
     value, the connection held nothing. The delta is then the one that
     CTRL-2 gives an input of a branch that starts.

  The connection ticks also where such a delta names no change, as between
  two sets with the same members.
  Where a branch's result is the value of another `if`, as with
  `else if`, a tick of that value, its sample included, and the sample of
  the outer `if` are one tick.
  A change from a result that holds a value to one that holds none wakes
  the active readers with no tick (TIME-3), and `last_modified` of the
  connection is then null (core's END-6). A change between two results
  that hold none wakes nobody. Where the branches give a value, as
  a price, a `signal` parameter given the `if`'s connection ticks where
  that connection does (TYPE-12), at a sample too.
  The branches may each give a `signal` input instead, where the `if` is
  the argument of a `signal` parameter (TYPE-12). So may the one branch of
  an `if` with no `else`: the missing branch never ticks and holds no value
  (CTRL-3). A branch may be another such `if`, as with `else if`. That
  parameter then ticks as it does for two prices. At a selection it ticks
  once if the selected input is valid, though the input is quiet in that
  cycle. An input that is not valid, one that has never ticked among them,
  gives no tick by being selected.
  The `if` reads nothing and adds no payload or delta. This
  listener is outside the branches. A node inside a branch starts with it
  and counts its inputs as CTRL-2 says.
  With no `else`, under a temporal condition it is a connection
  of `T` that never ticks, and is not valid, while the condition is false
  (CTRL-3): `T`, not `T?`. Under an ordinary condition a branch that is an
  ordinary value makes it a `T?`, as in a value function, and a branch that
  is a connection makes it a connection of `T` that never ticks where the
  branch is not composed.
- **CTRL-14.** In composition a `var` assigned in a branch of an `if` whose
  condition is an ordinary value is assigned after it as CTRL-11 says. A
  `var` keeps the category of its first value (EXPR-3): a connection assigned
  to one that holds an ordinary value, or the reverse, rejects (EXPR-4).
  Under a temporal condition a `var` declared before the `if` is assigned in
  a branch only where it is a connection: one that holds an ordinary value
  would have its value chosen at runtime, and the assignment rejects. After
  the `if` the
  `var` is one connection: the branch's binding while that branch is
  selected, and the binding it had before for a branch that does not assign
  it (CTRL-4). With none before, every branch that does not return assigns
  it. A `return value` in a branch of a temporal `if` makes the graph's
  result that value while the branch is selected. A path that reaches
  the continuation gives its result (CTRL-5). A graph that declares a
  result ends every path in a `return`, with a value or with none, or in
  its body's value, whichever kind of condition chooses the path: one
  that can reach its end with no value rejects (`return.missing`), as a
  value function that can does (FN-7). A `return` with no value ends its
  path and gives the result nothing: while that path is selected the
  graph's result is not valid, as the value of an `if` with no `else` is
  not while its condition is false (CTRL-13), and while another is
  selected the result is that path's. Where no temporal condition
  chooses that path, the result is never valid. In a value function, and
  in an anonymous function given as one, a `return` with no value
  rejects where a result is declared (FN-7).
  A `return` with no value inside a branch of a temporal `if` in a
  temporal setter, at any depth in it, gives nothing: while
  that branch is selected the setter's place is not valid, whatever the
  branch assigned before the `return`, and while another path is
  selected the place is what that path leaves it, another branch or the
  statements that follow (GEN-21). Such a `var` and such a result each
  follow the binding selected as the `if`'s value follows its branch's
  result, with the same sample (CTRL-13).
  With no branch selected, neither is valid.

  Codes, each with its primary location:

  - `binding.category`: under a temporal `if` or `switch`, an assignment in a
    branch to a `var` declared before it that holds an ordinary value; the
    value.
  - `return.missing`: the function's name.

- **CTRL-15.** In composition a `switch` over an ordinary value composes the
  one case selected, and over a connection each case is a child graph
  selected at runtime. The selector is a `bool`, `i64`, `str`, or enum value
  and each label a constant (CTRL-12); a case's assignments and returns
  follow CTRL-14, and over a connection what they give follows the case
  selected as the value of a temporal `if` follows its
  branch (CTRL-13). While the selector has no value, no case runs,
  `default` included (CTRL-2). Only a value can fail to match a label
  (CTRL-6).
  A `for` is unrolled (CTRL-7). Over an ordinary list or set
  (`for item in items`), or an ordinary dictionary
  (`for key, value in entries`), a `for` composes its body once for each
  element or entry it has before the first pass (CTRL-17), with ordinary
  values bound and the names CTRL-12 requires (the wrong number rejecting
  with `type.mismatch`), and may carry a `var` from one pass to the next.
  Over a connection of `list<T, N>` it composes its body `N` times, `item`
  a connection of `T`, and over a range, whose bounds are ordinary values
  (EXPR-16), once for each of its values. Each of these loops may carry a
  `var` likewise: every pass is composed where the graph is built, so an
  assignment in one rebinds the `var` (EXPR-15) to what that pass
  composed, and the next pass reads it. `for name in quote` over a struct, an ordinary
  value or a connection, composes its body once for each field, `name`
  being that field's name, an ordinary `str` and a constant in that pass.
  The body reads the field by that name with the operation that member
  projection is, `getattr_` in the operator table of
  [generics](generics-and-operators.md): where `name` is `"bid"` the read
  is `quote.bid`. With the name a constant, the read is of that field
  alone, so the fields need not share a type. That read is written
  `getattr_(quote, name)` (GEN-19). `for name, value in quote` binds the field
  itself as well: `value` is that field of the struct value or the
  connection the loop holds from before its first pass (CTRL-17),
  projected as that read projects, a
  connection of the type that the read has (EXPR-7) over a connection, and
  an ordinary value over an ordinary struct. Where the struct's type is a
  type parameter, `value` and the read by the loop's name have the type that
  reading that field gives for the struct itself — still an ordinary value
  over an ordinary struct (TYPE-9, TYPE-12) and a connection over a
  connection (EXPR-7) — without any widening from an `R has S` of the
  `requires` that gives `quote.bid` another (GEN-19b, condition 1). A read the body writes,
  `getattr_(quote, name)`
  or `quote.bid`, reads `quote` as it is at that point of the body, and
  can differ from `value` once a pass has assigned the field or rebound
  `quote`.
  The fields are taken in the order the struct
  has them: those of its parents first, in the order of the parents, then
  its own as declared. Where the value's type is an abstract struct, the
  loop visits only the fields that type declares or inherits from its own
  parents, not further fields of a concrete child the value holds. A
  connection of an `atomic<S>` is looped over by
  the fields of `S` too: the names come from the type, no payload being
  read where the graph is built (FN-3), and each `value` is the connection
  that the atomic projection of that field gives (EXPR-7), computed from
  the whole payload as it publishes. Over a connection of a tuple a `for`
  rejects,
  and so it does over one of `list<T>`, `set<T>`, or `dict<K, V>`, whose
  members change while the program runs (CTRL-7). CTRL-19 proposes the code.
  The condition of a `while` is an ordinary `bool`, tested while the graph is
  built: a connection there rejects (FN-3), and the form with no condition
  is a source's (SOURCE-4).

  Codes, each with its primary location:

  - `while.condition`: a `while` with no condition in composition; the
    `while`.

- **CTRL-16.** Where a loop is unrolled over what is known when the
  program is compiled, the keys of a pack (GEN-17), the names of a
  struct's fields (CTRL-15, TYPE-29), the names a loop that gives fields is
  over (FN-19e), or a range whose bounds are compile-time
  constants (EXPR-16, GEN-8c), its name is a constant in each pass. Over a
  range with a bound that is not one, a local or a `const` parameter, its name
  is an ordinary value, and an `if` on it checks both branches. A loop over a
  connection of a fixed-size list binds a connection, which is none, and
  an `if` on it is the temporal `if` it ever was (CTRL-13). An `if` whose
  condition is a constant
  expression, of such a name, generic value parameters, constants
  (UNIT-13) and literals, composes the branch it selects, and that branch
  alone is checked: in `if arg == key { i } else { args[arg] }`, the pass
  in which `arg` is `key` has the type of `i` and does not read `args`.
  So does `if key in arg_keys(Ps)` (GEN-17) in any body, in a pass or
  not, where `key` is a generic value parameter or a constant that is a
  key, `<const key: str = "key">`, so does `if name in field_names(S)`
  (TYPE-29), and so does an `if` in any body whose
  condition is a constant expression that holds a test of a type,
  `if T is Round` (EXPR-34) or `if T has Priced` (GEN-59). In a generic body, such a loop has
  its passes in each instance where what it is unrolled over names a
  generic parameter of the declaration, and such an `if`, one in a pass,
  one on `key in arg_keys(Ps)` or on `name in field_names(S)`, or one on a
  test of a type, has its
  branch selected and checked
  in each instance where its loop, its pack or its condition names one
  (GEN-7, I6). Where none of them names one, the passes and the branch
  are those of the declaration, as in a body that is not generic
  (GEN-7, D1). Where a loop has its passes in an instance, a name of it
  that is a constant in each pass counts here, in EXPR-17, in GEN-7a, in
  GEN-7i, in GEN-7j and in GEN-7l as the name of a generic value
  parameter: in `for i in 0..<N { for j in 0..<i { ... } }`, with `N` a
  generic value parameter, the inner loop has its passes in the instance
  too. So an index `xs[i]` outside a list of fixed size, and a `case k:`
  that repeats another label, reject in the instance (GEN-7i, GEN-7l).
  What the `requires` of a called function or an applied struct asks of
  such a name is GEN-7c's (condition 5). A name that is a connection or
  an ordinary value does not count. Elsewhere, outside a pass and on a
  condition that is not
  `key in arg_keys(Ps)` or `name in field_names(S)` and tests no type, an
  `if` checks both its branches, whatever its condition, a constant one that names a generic
  value parameter included (GEN-7, D1). A condition that is no constant
  expression
  checks both branches, as any `if` does, and so does one that reads a
  `zoned_datetime` written without an offset, or a constant computed from
  one (LEX-12).
- **CTRL-17.** A `for` evaluates the expression after `in` once, before
  the first pass, and its passes are over the value that gave: the
  elements, entries or fields it had then, each bound as it was then.
  Evaluating the expression is no read of every field: a `for` with one
  name over a struct binds the names its type gives and reads none, and
  in a `when` or in `stop`, over an input or a child of one, no payload
  of the struct is read until the body reads a field (CTRL-12). An
  assignment in the body to the place the expression read, or a call that
  assigns that place (FN-15), changes the place and no pass: the number of
  passes, their order and what each binds stay as they were, and after the
  loop the place holds what the body gave it. This holds in a value
  function (CTRL-12), in a hook over a `state` as over any other value
  (CTRL-8), in a composition loop over an ordinary value (CTRL-15), in a
  loop form (EXPR-17), and in a source's `for` (SOURCE-1). A range's
  bounds are held likewise (EXPR-16).
  Over a connection, a composition loop's passes are over the connection
  the expression gave: a body that rebinds the `var` it read rebinds the
  `var` and no pass (EXPR-15).
- **CTRL-18.** Proposed: a `switch` label that is no compile-time constant
  (CTRL-12, UNIT-13) has the code `switch.label_constant`, in the category
  `type`. Its primary location is the label.
- **CTRL-19.** Proposed: a `for` in composition over a connection of a tuple,
  a `list<T>`, a `set<T>` or a `dict<K, V>`, which CTRL-15 rejects, has the
  code `for.sequence`, in the category `type`. Its primary location is the
  sequence.

Accepted illustrations, statement fragments with `ready` a bool, `items` a
list, `step` a function in scope, and `scaled` a value function with signature
`const fn scaled{by: i64}(value: i64) -> i64`:

| Source | Reading |
| --- | --- |
| `when { step() }` | No condition; body `{ step() }` |
| `when ready { step() }` | Condition `ready` |
| `when ({ ready }) { step() }` | The block `{ ready }` is the condition |
| `if ready { step() }` | Condition `ready` |
| `if ({ ready }) { step() }` | The block `{ ready }` is the condition |
| `for item in items { step() }` | Sequence `items` |
| `if (scaled{by: 1}(1)) == 1 { step() }` | The named configured call is parenthesized (EXPR-10) |

Deliberate rejections, in parsing: `when { ready } { step() }`, where the
first block is the body, so a second statement follows on its line (LEX-6);
`if { ready } { step() }`, which has no condition before its first `{`;
and `if scaled{by: 1}(1) == 1 { step() }`, whose named configured call
is not parenthesized (EXPR-10).

Accepted illustration, complete module:

```hgl
module examples.branch

fn choose(condition: bool, left: i64, right: i64) -> i64 {
    if condition { left + 1 } else { right - 1 }
}
```

Only the selected child computes. Deliberate rejection: using a temporal input
as a switch case constant. Conformance planned.

Accepted declaration fragments, graphs (CTRL-13, CTRL-14, CTRL-15) and a
struct one of them reads, with the functions `window`, `scale`, and an
outputless `log_tick<T>(value: T)` in scope; the read in `each_field` is
written as CTRL-15 states:

```hgl
fn sized(price: f64, const wide: bool) -> f64 {
    if wide { window(price, 20) } else { price }
}

fn gated(price: f64, open: bool) -> f64 {
    if open { price }
}

fn adjusted(price: f64, rising: bool) -> f64 {
    var chosen = price
    if rising {
        chosen = scale(price)
    }
    return chosen
}

fn chained(price: f64, const factors: list<f64>) -> f64 {
    var running = price
    for factor in factors {
        running = running * factor
    }
    return running
}

struct Order {
    price: f64
    size: i64
}

fn each_field(order: Order) {
    for name in order {
        log_tick(getattr_(order, name))
    }
}
```

`sized` composes one branch while the graph is built: `wide` is a `const`
parameter. `gated` selects at runtime: its result is a connection of `f64`
that never ticks, and is not valid, while `open` is false, though `price`
holds a value (CTRL-13). In `adjusted`, `chosen` is one
connection after the `if`: the scaled price while `rising` holds, and the
price otherwise. `chained` is unrolled while the graph is built, one
multiplication for each factor, and carries `running` from pass to pass.
`each_field` is unrolled while the graph is built, once for each field of
`Order`: in the pass for `"price"` the read is `order.price`, a connection
of `f64`, and in the pass for `"size"` it is `order.size`, a connection of
`i64`, each given to a `log_tick` of its own. Deliberate rejections:
`if price { ... }`, a condition that is no `bool`; `gated` with
`open: bool?`, a connection that may publish a null (`type.mismatch`,
ERR-12); `var size = 3` then
`size = price`, a connection assigned to a `var` that holds an ordinary
value; `var size = 3` then `if open { size = 4 }`, an ordinary value
chosen at runtime; `for name, price in prices { log_tick(price) }` in a
graph that takes `prices: dict<str, f64>`, and a `for` over a connection
of `list<f64>` or of `set<str>`, each a loop over a collection whose
members change while the program runs, rejected when the program is
compiled (CTRL-15); and `while open { ... }`, a connection as the
condition of a `while`. Conformance planned.

Accepted illustration, complete module, a branch that starts while the
program runs (CTRL-2):

```hgl
module examples.branch_start

fn counted(value: i64) -> i64 {
    state count: i64 = 0
    when {
        count += 1
        return count
    }
}

fn counted_while(open: bool, value: i64) -> i64 {
    if open { counted(value) }
}
```

`value` publishes 10 in the first cycle and nothing after, and `open`
publishes false, true, false, true. Each true starts the branch fresh:
`value`, valid since the first cycle, counts as modified in that cycle, and
`counted` runs once with 10 and publishes 1; `last_modified(value)` read
there is that cycle's time. While `open` is false the result never
ticks and is not valid: the 1 published before is not held (CTRL-3,
CTRL-13). So
`eval counted_while(open: [false, true, false, true], value: [10, _, _, _])`
is `[_, 1, _, 1]`.

Let `open` give true, lose its value in the second cycle and give true
again in the fourth. With `value: [7, _, 8, _]`, `counted_while` gives
`[1, _, _, 1]`. The old counter stops in the second cycle. The new
one starts in the fourth, with the 8 already held, and counts it once.
If `open` merely stays silent until the fourth cycle,
`[true, _, _, true]`, the same counter sees the 8 in the third cycle
and the result is `[1, _, 2, _]`.
Conformance planned.

Accepted illustration, complete module, what a reader outside an `if` gets
as the branch changes (CTRL-2, CTRL-13):

```hgl
module examples.branch_sample

fn quote(side: bool, bid: i64, ask: i64) -> i64 {
    if side { bid } else { ask }
}

fn one_bid(side: bool, bid: i64) -> i64 {
    if side { bid } else { bid }
}

fn chained(a: bool, b: bool, x: i64, y: i64, z: i64) -> i64 {
    if a { x } else if b { y } else { z }
}

fn screen(step: i64, price: i64) -> i64 {
    when modified(step) && valid([]) {
        if valid(price) { return price }
        return -1
    }
}

fn visit(price: i64) -> bool {
    when valid([]) { return modified(price) }
}
```

`screen` reads a price at each tick of `step` and gives -1 where it is not
valid. `visit` runs at each wake its price gives it: `true` for a tick,
`false` for a loss. In each table `step` ticks in every cycle. The last two
columns are what `screen` reads of `quote`, and what `visit` gives for it,
`_` where it does not run.

A change of branch. `side` publishes true, false, nothing, false,
nothing, nothing; `bid` 7 in the first cycle and 8 in the last; `ask` 9 in
the first cycle and 10 in the third and the fifth.

| Cycle | Event | `screen` | `visit` |
| --- | --- | ---: | --- |
| 1 | `bid` selected, both publish | 7 | `true` |
| 2 | `ask` selected, both quiet | 9 | `true` |
| 3 | `ask` publishes 10 | 10 | `true` |
| 4 | `side` false again | 10 | `_` |
| 5 | `ask` publishes 10 again | 10 | `true` |
| 6 | only `bid` publishes | 10 | `_` |

So `eval quote(side: [true, false, _, false, _, _], bid: [7, _, _, _, _, 8], ask: [9, _, 10, _, 10, _])`
is `[7, 9, 10, _, 10, _]`. A `signal` parameter given the price connection
ticks where the price does, in the second cycle too.

The first selection. With `side: [_, true]`, `bid: [7, _]` and
`ask: [9, _]`, `bid` is selected in the second cycle over the 7 it holds.
`quote` gives `[_, 7]`, and a `screen` of it reads -1 and then 7.
`last_modified` read there is the second cycle's time.

Loss of the condition. Let `side` give true in the first cycle,
lose its value in the second and give true again in the fourth.
With `bid: [7, _, 8, _]` and `ask: [9, _, _, _]`, `screen` reads
`[7, -1, -1, 8]`. The loss wakes `visit` once. The 8 arrives while neither
branch runs, and the new selection samples it: `visit` gives
`[true, false, _, true]`.

A publication in the cycle of the change. With `side: [true, false, false]`,
`bid: [7, _, _]` and `ask: [9, 9, _]`, `ask` publishes an equal 9 as it is
selected. `quote` gives `[7, 9, _]`, one tick and one visit in the
second cycle. With `ask: [9, 10, _]` it gives `[7, 10, _]`, and no reader
gets the 9.

One connection in both branches.
`eval one_bid(side: [true, false, false], bid: [7, _, _])` is `[7, 7, _]`:
the change of branch samples the 7, and the repeated false adds nothing.
With `bid: [7, 7, _]` it is `[7, 7, _]` too, the publication and the sample
being one tick.

A later loss. `side` publishes true, false, false, true, true, false; `bid`
only a 7, in the last cycle; `ask` only a 9, in the first.

| Cycle | Event | `screen` | `visit` |
| --- | --- | ---: | --- |
| 1 | `bid` selected, holding nothing | -1 | `_` |
| 2 | `ask` selected, quiet | 9 | `true` |
| 3 | `side` false again | 9 | `_` |
| 4 | `bid` selected, holding nothing | -1 | `false` |
| 5 | `side` true again | -1 | `_` |
| 6 | `ask` selected, only `bid` publishes | 9 | `true` |

Nested. With `a: [true, false, _]`, `b: [true, _, false]`, `x: [7, _, _]`,
`y: [9, _, _]` and `z: [11, _, _]`, only `a` changes in the second cycle and
only `b` in the third. `chained` gives `[7, 9, 11]`, and `visit` runs once
in each cycle. In the second the inner `if` starts and samples 9, and that
and the outer one's sample are one tick.

Conformance planned.

Accepted illustration, complete module, the delta of a reader that moves
from one value to another, by an `if`, a reference or a key (CTRL-13,
TIME-10, TYPE-16):

```hgl
module examples.changed_endpoint

struct Quote {
    bid: i64
    ask: i64
}

fn copied(quote: Quote) -> Quote {
    when modified(quote) { return delta_value(quote) }
}

fn copied_book(book: dict<str, Quote>) -> dict<str, Quote> {
    when modified(book) { return delta_value(book) }
}

fn copied_sizes(sizes: list<i64>) -> list<i64> {
    when modified(sizes) { return delta_value(sizes) }
}

fn copied_ids(ids: set<i64>) -> set<i64> {
    when modified(ids) { return delta_value(ids) }
}

fn by_branch(side: bool, a: Quote, b: Quote) -> Quote => copied(if side { a } else { b })

fn pick(side: bool, ref a: Quote, ref b: Quote) -> ref Quote {
    when {
        if side { return a }
        return b
    }
}

fn by_reference(side: bool, a: Quote, b: Quote) -> Quote => copied(pick(side, a, b))

fn by_key(key: str, book: dict<str, Quote>) -> Quote => copied(book[key])

fn book(side: bool, a: dict<str, Quote>, b: dict<str, Quote>) -> dict<str, Quote> =>
    copied_book(if side { a } else { b })

fn sizes(side: bool, a: list<i64>, b: list<i64>) -> list<i64> =>
    copied_sizes(if side { a } else { b })

fn ids(side: bool, a: set<i64>, b: set<i64>) -> set<i64> =>
    copied_ids(if side { a } else { b })

test a_lost_field_is_removed {
    let both = Quote(bid: 1, ask: 9)
    let bid_alone = delta<Quote>(bid: 2)
    let moved = delta<Quote>(bid: 2, removed: {"ask",})
    assert eval by_branch(side: [true, false], a: [both], b: [bid_alone]) == [both, moved]
    assert eval by_reference(side: [true, false], a: [both], b: [bid_alone]) == [both, moved]
    assert eval by_key(
        key: ["a", "b"], book: [delta<dict<str, Quote>>(updated: {"a": delta<Quote>(bid: 1, ask: 9), "b": bid_alone})],
    ) == [both, moved]
    assert eval book(
        side: [true, false], a: [{"x": both, "y": both}],
        b: [delta<dict<str, Quote>>(updated: {"x": bid_alone})],
    ) == [{"x": both, "y": both}, delta<dict<str, Quote>>(updated: {"x": moved}, removed: {"y",})]
}

test a_lost_position_or_member_is_removed {
    assert eval sizes(side: [true, false], a: [[1, 9, 8]], b: [[2]]) == [
        [1, 9, 8], delta<list<i64>>(updated: {0: 2}, removed: {1, 2}, size_modified: 1),
    ]
    assert eval ids(side: [true, false], a: [{1, 2}], b: [{2, 3}]) == [
        {1, 2}, delta<set<i64>>(added: {3,}, removed: {1,}),
    ]
}

test what_was_never_held_is_not_removed {
    assert eval by_branch(
        side: [true, false], a: [delta<Quote>(bid: 1)],
        b: [Quote(bid: 2, ask: 9), delta<Quote>(removed: {"ask",})],
    ) == [delta<Quote>(bid: 1), delta<Quote>(bid: 2)]
}
```

Each `copied` node publishes the deltas it receives and reads nothing else.
In the second cycle the reader moves, though neither input publishes in the
first two tests, and the copy ends with what the new input holds. In the
last test `b` loses its `ask` in the very cycle it is selected. The reader
never held it, so nothing is removed.

With `a: [[1, 9]]` and `b: [[2, 9]]` in `sizes`, the delta is
`delta<list<i64>>(updated: {0: 2, 1: 9})`: the equal 9 is an update, and the
size did not change. With the same members in both inputs of `ids`, the
reader ticks with `delta<set<i64>>()`, which names no change, and so
`copied_ids` publishes nothing (TIME-7). Conformance planned.

Accepted illustration, complete module, an `if` that chooses between two
`signal` inputs, an `if` with no `else` over one, and an `else if` chain
over two (CTRL-3, CTRL-13, TYPE-12):

```hgl
module examples.choice

fn heard(tick: signal) -> bool {
    when modified(tick) { return true }
}

fn choose(side: bool, a: signal, b: signal) -> bool =>
    heard(if side { a } else { b })

fn observed(side: bool, a: i64, b: i64) -> bool => choose(side, a, b)

fn while_open(open: bool, a: signal) -> bool => heard(if open { a })

fn observed_open(open: bool, a: i64) -> bool => while_open(open, a)

fn either(x: bool, y: bool, a: signal, b: signal) -> bool =>
    heard(if x { a } else if y { b })

fn observed_either(x: bool, y: bool, a: i64, b: i64) -> bool =>
    either(x, y, a, b)
```

`heard` gives `true` at each tick of its signal. `observed` takes
`side: [true, false, _]` and `a: [7, _, _]`, so `b` is selected in the
second cycle.

| `b` | `observed` | In the second cycle |
| --- | --- | --- |
| `[9, _, 10]` | `[true, true, true]` | `b` is valid and quiet, and ticks once |
| `[_, _, 10]` | `[true, _, true]` | `b` has never ticked, and gives none |
| `[9, 9, _]` | `[true, true, _]` | `b` ticks as it is selected, once |

Let `b` tick in the first cycle and lose its value in the second. With
`side: [true, true, false]` and `a: [7, _, _]`, `b` is selected in the
third, where it is not valid, and `observed` gives `[true, _, _]`.

With no `else`, `a` is heard only while `open` is true. With
`open: [false, _, true, _, false, _]` and `a: [1, 2, _, 3, _, 4]`, `a` is
selected in the third cycle, where it is valid and quiet, and the missing
branch in the fifth. `observed_open` gives `[_, _, true, true, _, _]`: one
tick as `a` is selected, and one as it ticks.

In the chain, `a` is heard while `x` is true, and `b` while `x` is false
and `y` is true. `observed_either` takes `x: [true, false, _, _, _]`,
`y: [false, _, true, _, _]`, `a: [1, _, _, _, 5]` and
`b: [_, 2, _, 3, _]`, and gives `[true, _, true, true, _]`. In the second
cycle neither is selected, so the tick of `b` is not heard. In the third
`b` is selected, where it is valid and quiet, and gives one tick. In the
fifth `a` ticks while `b` is selected, and is not heard.

Let `a` and `b` tick in the first cycle alone, `a: [1, _]` and
`b: [2, _]`, with `x: [true, false]` and `y: [true, _]`. In the second cycle
the inner `if` starts and samples `b`, and the outer one selects the inner.
`observed_either` gives `[true, true]`, one tick.

Conformance planned.

Accepted illustration, complete module, a window that a branch gives
(CTRL-13, TYPE-11):

```hgl
module examples.branch_window

struct Quote {
    bid: i64
    prices: rolling_window<i64, 3, 1>
}

fn keep(price: i64) -> rolling_window<i64, 3, 1> {
    when { return price }
}

fn quote(side: bool, a: Quote, b: Quote) -> Quote {
    if side { a } else { b }
}

fn read_quote(step: i64, quote: Quote) -> tuple<i64, list<i64>> {
    when modified(step) && valid(quote.bid) && all_valid(quote.prices) {
        return (quote.bid, quote.prices)
    }
}

fn change(quote: Quote) -> tuple<i64?, i64?> {
    when modified(quote) {
        return (delta_value(quote).bid, delta_value(quote).prices)
    }
}

fn quote_changes(side: bool, bid_a: i64, price_a: i64, bid_b: i64, price_b: i64) -> tuple<i64?, i64?> {
    let a = Quote(bid: bid_a, prices: keep(price_a))
    let b = Quote(bid: bid_b, prices: keep(price_b))
    return change(quote(side, a, b))
}

fn arrival(prices: rolling_window<i64, 3, 1>) -> i64? {
    when modified(prices) { return delta_value(prices) }
}

fn sampled(side: bool, x: i64, y: i64) -> i64? {
    let a = keep(x)
    let b = keep(y)
    return arrival(if side { a } else { b })
}

fn made_inside(side: bool, x: i64, y: i64) -> i64? {
    return arrival(if side { keep(x) } else { keep(y) })
}
```

`a` and `b` are made outside the `if`. In the first cycle `a` publishes a
`bid` of 7 and a price of 1, and `b` a `bid` of 9 and a price of 5. In the
third a price of 6 arrives at `b`. `side` publishes true and then false,
and `step` ticks in every cycle. `read_quote` is given `quote`, and
`change` gives the `bid` and the `prices` of its delta:

| Cycle | Event | `read_quote` | `change` |
| --- | --- | --- | --- |
| 1 | `a` selected, both publish | `(7, [1])` | `(7, null)` |
| 2 | `b` selected, both quiet | `(9, [5])` | `(9, null)` |
| 3 | 6 arrives at `b` | `(9, [5, 6])` | `(null, 6)` |

The sample has the 9 held and no arrival for the window. Where the 6
arrives in the second cycle instead, `read_quote` gives `(9, [5, 6])` there
and `change` gives `(9, null)`, the arrival being part of the sample.

A window alone is the same. With `side: [true, false, _]`, `x: [1, _, _]`
and `y: [5, _, 6]`, `sampled` gives `[null, null, 6]`: each selection
samples the window. With the 6 in the second cycle instead,
`y: [5, 6, _]`, it gives `[null, null, _]`. `made_inside` gives
`[1, 5, 6]` for the first `y`: each branch makes its window as it starts,
and what that publishes is an arrival (TYPE-11).

Conformance planned.

Accepted illustration, complete module, the delta of an input as its
branch starts (CTRL-2):

```hgl
module examples.branch_delta

fn changes(values: list<i64>) -> list<i64> {
    when modified(values) { return delta_value(values) }
}

fn changes_while(open: bool, values: list<i64>) -> list<i64> {
    if open { changes(values) }
}
```

`values` publishes `[10, 20]`, then
`delta<list<i64>>(updated: {1: 21})`, then nothing, and `open` publishes
false, nothing, true. The branch starts in the third cycle, where
`values` publishes nothing: it counts as modified, and its delta there is
the list it holds, whole, both positions in `updated` and its size, 2,
in `size_modified`. So
`eval changes_while(open: [false, _, true], values: [[10, 20], delta<list<i64>>(updated: {1: 21}), _])`
is `[_, _, [10, 21]]`. Where the branch starts in the cycle of the change,
`open: [false, true]`, the delta is the whole list too, and not the one
position published then: the eval is `[_, [10, 21]]`. A struct, a
`dict<str, i64>` and a `set<i64>` in the list's place give every valid
field, every entry and every member alike. A window in its place gives
none: `arrival` of `examples.windows` ([types and values](types-and-values.md),
TYPE-11) in a branch that starts over a window that holds values is run,
its window counting as modified, and publishes an `err` coded
`value.unset_read`, in a cycle in which a value arrives as in one in
which none does; a handler that reads the window's value there, where it
is all valid, reads all it holds. An input of
`dict<str, rolling_window<i64, 3>>` whose windows hold values counts as
modified as its branch starts, and its delta there is
`delta<dict<str, rolling_window<i64, 3>>>()`, one with no entry: no
window has a delta to put there, whether it holds one value or three.
A read of an entry's value reads all that window holds where the entry
is `all_valid`, and fails as any read of a window before that does
(`value.unset_read`, TYPE-11). An input `tick: signal` runs a
`when modified(tick)` there and has no delta to read (TYPE-16).
Conformance planned.

Accepted declaration fragments, value functions (CTRL-10, CTRL-11, FN-7):

```hgl
const fn larger(a: i64, b: i64) -> i64 {
    if a > b { a } else { b }
}

const fn positive(a: i64) -> i64? {
    if a > 0 { a }
}

const fn kept(a: i64) -> i64? {
    var found: i64?
    if a > 0 {
        found = a
    }
    return found
}

const fn total(items: list<i64>) -> i64 {
    var running = 0
    for item in items {
        running += item
    }
    return running
}

const fn halvings(n: i64) -> i64 {
    var left = n
    var count = 0
    while left > 1 {
        left = left // 2
        count += 1
    }
    return count
}

enum Side { buy, sell }

const fn quoted(side: Side) -> str {
    switch side {
        case .buy: return "bid"
        case .sell: return "ask"
    }
}

const fn side_of(rising: bool) -> Side {
    if rising { .buy } else { .sell }
}
```

`larger` returns the value of its `if`, an `i64`. `positive` returns `a` or
null: an `if` with no `else` is a `T?`. `found` is null until it is given a
value, so `kept` may return it. `let n: i64 = if a > 0 { a }` reads the
`T?` where an `i64` is expected, and fails where `a` is not above zero;
`if flag { 1 } else { 2 }` with `flag` a `bool?` fails where it is null
(ERR-12). Deliberate rejections:
`let n: i64 = if a > 0 { a } else { null }`, a `null` written where an
`i64` is expected;
`if a { 1 } else { 2 }` with `a` an `i64`, a condition that is no bool;
`const fn f(a: i64) -> i64 { if a > 0 { return a } }`, which can reach its
end with no value; reading a `var total: i64` after an `if` with no
`else` that alone assigns it; `for key in entries` with `entries` a
dictionary, which binds two names (`type.mismatch`), and
`for i, j in 0..<3 { }`, two names over a range (`type.mismatch`);
`while { }` with no condition; and a
`switch` with `case 1:` twice. `total` adds up a list, `halvings` loops
while a condition holds, and `quoted` returns from every case of an enum it
covers. In `side_of` each branch's value is a member of the enum the
function returns: `.member` is an expression where it is the first
statement of its block (LEX-5).

Accepted illustration and deliberate rejections, complete module, the
paths of a function that declares a result (CTRL-6, CTRL-11, CTRL-14):

```hgl
module examples.result_paths

const STEPS: list<i64> = [1, 5]

const fn signed(up: bool) -> i64 {
    switch up {
        case true: return 1
        case false: return -1
    }
}

const fn stepped(up: bool) -> i64 {
    var step: i64
    switch up {
        case true: step = 1
        case false: step = -1
    }
    return step
}

const fn size_of(step: i64) -> str {
    switch step {
        case STEPS[0]: return "small"
        case STEPS[1]: return "large"
        case STEPS[1] + 1: return "larger"
        default: return "other"
    }
}

fn gate(open: bool, x: i64) -> i64 {
    if open { return }
    return x
}

fn side(buy: bool, bid: i64, ask: i64) -> i64 {
    switch buy {
        case true: return bid
        case false: return ask
    }
}

fn only_first(mode: i64, x: i64) -> i64 {
    switch mode {
        case 1: return x
        default: return
    }
}

# expect-error(type, "return.missing")
const fn one_label(up: bool) -> i64 {
    switch up {
        case true: return 1
    }
}

# expect-error(type, "return.missing")
fn open_end(x: i64, const wide: bool) -> i64 {
    if wide { return x * 2 }
}

const fn no_value(up: bool) -> i64 {
    # expect-error(type, "type.mismatch")
    if up { return }
    return 1
}

test result_paths {
    assert signed(true) == 1
    assert stepped(false) == -1
    assert size_of(5) == "large"
    assert size_of(6) == "larger"
    assert eval gate(open: [true, false, true], x: [1, 2, 3]) == [_, 2, _]
    assert eval side(buy: [true, false], bid: [1, 3], ask: [2, 4]) == [1, 4]
    assert eval only_first(mode: [1, 2], x: [5, 6]) == [5, _]
}
```

`signed` returns from both labels of a `bool`, and `stepped` assigns
`step` under both: the two labels leave no value out, as the members of
an enum do, and neither `switch` needs a `default` (CTRL-6, CTRL-11).
The labels of `size_of` are entries of a constant, and one is an operator
on such an entry (CTRL-12). `case STEPS[9]:` there rejects, a label whose
evaluation fails (`constant.failure`).
`side` has the `switch` of `signed` over a connection. In `gate` the path that `open`
selects ends in a `return` with no value: while `open` is true the
result is not valid and nothing is published, and while it is false the
result is `x` (CTRL-14). `only_first` gives `x` while `mode` is 1 and
nothing for any other value. `one_label` rejects: `false` is left out,
so a path reaches the end. `open_end` rejects though `wide` is fixed
where the graph is built: its path is judged as a value function's is,
and with `wide` false it has no value. `no_value` rejects: a value
function that declares a result returns a value. Conformance planned.

Accepted illustration, complete module, a `return` before a label on one
line, where `case` and `default` name constants as well (CTRL-6):

```hgl
module examples.return_labels

const case: i64 = 7

const default: i64 = 3

const fn named(x: i64) -> i64 {
    switch x { case 1: return case default: return 0 }
}

const fn grouped(x: i64) -> i64 {
    switch x { case 1: return (case) case default: return 5 default: return 0 }
}

fn chosen(x: i64) -> i64 {
    when {
        switch x { case 1: return case case -1: return 5 default: return 0 }
    }
}

fn silent(x: i64) -> i64 {
    when {
        switch x { case 1: return case 2: return 5 default: return 0 }
    }
}

fn broken(x: i64) -> i64 {
    when {
        switch x {
            case 1: return
            case default: return 5
            default: return 0
        }
    }
}

test return_labels {
    assert named(1) == 7
    assert named(3) == 0
    assert grouped(1) == 7
    assert grouped(3) == 5
    assert eval chosen(x: [1, -1, 6]) == [7, 5, 0]
    assert eval silent(x: [1, 2, 9]) == [_, 5, 0]
    assert eval broken(x: [1, 3, 9]) == [_, 5, 0]
}
```

In `named` the `default` after `return case` begins the default, so a 3
takes it. The `return case` in `named` and the one in `chosen` are warned of
(`switch.return_value`): each takes a name with a label behind it on its
line. The one in `grouped` is not, since its name is in parentheses, nor is
the first `return` in `silent`, which has no value. In `broken` the line
break ends the first `return`, and `case default:` is the label of 3.
Conformance planned.

Accepted illustration, complete module, loops whose bodies assign to
what they iterate (CTRL-17):

```hgl
module examples.loop_holds

struct Quote {
    label: str
    bid: i64
}

const fn grown() -> list<i64> {
    var items: list<i64> = [1, 2]
    for item in items {
        append(items, item)
    }
    return items
}

const fn summed() -> i64 {
    var items: list<i64> = [1, 2, 3]
    var total = 0
    for item in items {
        items[2] = 100
        total += item
    }
    return total
}

const fn first_bid() -> i64 {
    var quote = Quote(label: "first", bid: 7)
    var bid = 0
    for name, value in quote {
        quote.bid = 99
        if name == "bid" { bid = value }
    }
    return bid
}

const fn made_once() -> i64 {
    var calls = 0
    for item in ({
        calls += 1
        [1, 2, 3]
    }) { }
    return calls
}

fn seen_passes(value: i64) -> i64 {
    state seen: list<i64> = [1, 2]
    when modified(value) {
        var passes = 0
        for item in seen {
            append(seen, item)
            passes += 1
        }
        return passes
    }
}

fn added(value: i64) -> i64 {
    var items: list<i64> = [1, 2]
    var total = value
    for item in items {
        append(items, item)
        total = total + item
    }
    return total
}
```

`grown()` is `[1, 2, 1, 2]`: the loop has the two passes of the list it
read, and each `append` changes `items` and adds no pass. `summed()` is
6: the third pass binds the 3 the list held when the loop began, not the
100 the first pass wrote, and `items` is `[1, 2, 100]` after the loop.
`first_bid()` is 7, the field's value when the loop began, and
`quote.bid` is 99 after it: `getattr_(quote, name)` written in the pass
for `bid` would read that 99, the label's pass having assigned it
(CTRL-15). `made_once()` is 1: the block after `in` is
evaluated once for three passes. `eval seen_passes(value: [0, 0])` is
`[2, 4]`: each cycle's loop is over the `state` as that cycle's hook
found it, two elements and then four. `added` composes its body twice,
so `eval added(value: [10])` is `[13]`. Conformance planned.

Accepted illustration and deliberate rejections, complete module, loops
and loop forms over the fields of a struct (CTRL-8, CTRL-12, CTRL-17,
EXPR-17):

```hgl
module examples.field_loops

struct Quote {
    bid: f64
    ask: f64
}

const fn field_names(quote: Quote) -> list<str> {
    return [for name in quote: name]
}

const fn legs(quote: Quote) -> list<f64, 2> {
    return [for name, value in quote: value]
}

fn both(quote: Quote) -> list<f64, 2> {
    return [for name in quote: getattr_(quote, name)]
}

fn sum_valid(quote: Quote) -> f64 {
    when valid(quote) {
        var sum = 0.0
        for name in quote {
            if valid(getattr_(quote, name)) { sum += getattr_(quote, name) }
        }
        return sum
    }
}

fn sum_whole(quote: Quote) -> f64 {
    when all_valid(quote) {
        var sum = 0.0
        for name, value in quote { sum += value }
        return sum
    }
}

fn sum_atomic(quote: atomic<Quote>) -> f64 {
    when valid(quote) {
        var sum = 0.0
        for name, value in quote { sum += value }
        return sum
    }
}

fn unguarded_field(quote: Quote) -> f64 {
    when valid(quote.bid) {
        var sum = 0.0
        for name in quote {
            # expect-error(phase, "payload.unguarded")
            sum += getattr_(quote, name)
        }
        return sum
    }
}

fn unguarded_whole(quote: Quote) -> f64 {
    when valid(quote) {
        var sum = 0.0
        # expect-error(phase, "payload.unguarded")
        for name, value in quote { sum += value }
        return sum
    }
}

test field_loops {
    assert field_names(Quote(bid: 1.0, ask: 2.0)) == ["bid", "ask"]
    assert legs(Quote(bid: 1.0, ask: 2.0)) == [1.0, 2.0]
    assert eval both(quote: [Quote(bid: 1.0, ask: 2.0)]) == [[1.0, 2.0]]
    assert eval sum_valid(quote: [delta<Quote>(bid: 1.0), delta<Quote>(ask: 2.0)]) == [1.0, 3.0]
    assert eval sum_whole(quote: [delta<Quote>(bid: 1.0), delta<Quote>(ask: 2.0)]) == [_, 3.0]
    assert eval sum_atomic(quote: [Quote(bid: 1.0, ask: 2.0)]) == [3.0]
}
```

`field_names` has one entry for each field, in the struct's order, and
`legs` is a `list<f64, 2>`: the number of passes is the number of fields,
which the type gives. `both` is unrolled where the graph is built, and
its result is a connection of `list<f64, 2>` (EXPR-17). In `sum_valid`
the loop reads nothing of `quote` and needs no guard of it, and each pass
tests and reads its own field: with `bid` published
alone it gives 1.0, and 3.0 once `ask` has published. `sum_whole` binds
every field's value, so it needs `all_valid(quote)`, and gives nothing in
the first cycle. `sum_atomic` binds them too: an atomic publishes whole,
so `valid(quote)` is its guard, and `all_valid(quote)` there rejects
(`endpoint.argument`, TIME-9). `unguarded_field` rejects: `valid(quote.bid)` proves
`bid` alone, so the pass that reads `ask` has no guard, and the pass that
reads `bid` has one. `unguarded_whole` rejects: the form with two names
reads `quote` whole, and `valid(quote)` admits no whole read (TIME-1).
Over a `ref quote: Quote`, `for name in quote { count += 1 }` is accepted,
as it reads nothing, and `for name, value in quote { }` rejects
(`ref.read`, FN-16). Two further rejections: `for name in quote { }` in
`start` (`input.lifecycle`, TIME-5), and `[for name, value in entry: value]`
over a struct whose fields are a `str` and an `i64`, passes of two types
(`type.mismatch`). Conformance planned.

## Generators

SOURCE-1 is agreed. SOURCE-2 to SOURCE-4, the timing of a `yield`, are
proposed, but for the sentences of SOURCE-2 and SOURCE-3 that begin
"Agreed:".

- **SOURCE-1.** A temporal `fn` whose body has a `yield` is a source: a node
  that produces its output and has no temporal parameters. It injects
  `clock`, `logger`, and `global_state`, and not `out`,
  `scheduler`, or `alarm`: `yield time: value` writes its output and sets
  its next evaluation. It must not inject `buffer_pool`: no source reads a
  pool (TIME-13, condition 4). It declares `cache` and `state` (TIME-6),
  which are what it keeps from one `yield` to the next: a `cache` is
  rebuilt on every start, and a `state` is recorded. A source with no
  declaration and no hook has a body of statements, `yield` among them. One
  with an `inject`, a `cache`, a `state`, a `start`, or a `stop` has its
  declarations, then `start`, then one block that holds every `yield`, then
  `stop`, and nothing else; the block is `{ ... }`, a `while`, or a `for`. Its
  statements may use `const` configuration, `if`, `while`, and `for`. A
  `let` there holds a working value and is evaluated again on each pass of
  a loop, and a `for` evaluates the expression after `in` once
  (CTRL-17); a source declares no `var`. A source has no `when`. A source
  declares a result, which is what it exists to publish: one with no
  result arrow rejects; SOURCE-8 proposes the code. `stop`, where
  present, always runs when the node ends, whatever state the generator is
  in: finished, suspended at a `yield`, or not yet begun.

  Codes, each with its primary location:

  - `source.statement`: in a source with a declaration or a hook, a statement
    outside its one block, a second block, a hook out of order, or a `yield`
    in a hook; in any source, a `var`, or an `inject` of `out`, `scheduler`,
    `alarm` or `buffer_pool`; the statement. A `when` is none of these: it is
    `source.when`.
  - `source.when`: a `when` in a source, wherever it stands, one outside the
    one block and one inside a block among them, which is then not
    `node.nested` (TIME-5); the `when`.
  - `source.input`: a temporal parameter of a source; the parameter.

- **SOURCE-2.** The first evaluation begins the body. Yield evaluates its time
  once, then payload once, before target validation. A duration is relative to
  current evaluation time; a datetime is absolute. Negative duration fails.
  Resolve duration addition with checked arithmetic. Agreed: a time whose
  type is a generic parameter is accepted where the declaration's
  `requires` leaves that parameter no type but `duration` or `datetime`,
  `requires T == duration` or `requires T in {duration, datetime}`: the
  body is judged under what it requires (GEN-7, D1), and each instance has
  one of the two.

  Codes, each with its primary location:

  - `yield.time_type`: a time of a type that this rule does not admit; the
    time.
  - `yield.negative_duration`: a negative duration, once both operands of the
    `yield` have been evaluated.

- **SOURCE-3.** Targets strictly increase across the invocation, including
  skipped past targets. The first has no predecessor. Agreed: a past
  absolute target is skipped, nothing is published for it and the body
  goes on to its next `yield`, so that a source replaying recorded values
  over a run that starts part way through them gives those from the run's
  start on; a current target publishes now; a future target retains its
  payload and suspends, and on wake it publishes and resumes after the
  `yield`.
  Agreed: a source in a captured part that fails ends with the part, and
  a publication it had still to make, in that cycle or later, is not made
  (ERR-8); in a new part its body begins again; a source that is captured
  itself takes no connection, so its failure is its end.

  Codes, each with its primary location:

  - `yield.non_increasing_time`: a target that does not exceed the one before
    it.

- **SOURCE-4.** A bare return or body completion finishes the source. Locals
  survive suspension but are reconstructible, not recorded state. After restore
  the body restarts. A valued return and yield inside a value expression reject.
  While repeats while its condition holds; omitted condition is unbounded.
- **SOURCE-5.** Proposed: a `return` with a value in a source has the code
  `source.return_value`, in the category `phase`. Its primary location is the
  value. The rejection, SOURCE-4's, is proposed too.
- **SOURCE-6.** Proposed: a `yield` inside a block or an `if` whose value is
  used has the code `yield.in_value`, in the category `phase`. Its primary
  location is the `yield`. The rejection, SOURCE-4's, is proposed too.
- **SOURCE-7.** Proposed: a `yield` directly in a `const fn`, or inside an
  anonymous function, whatever function encloses it, has the code
  `yield.outside_source`, in the category `phase`: neither is a source's own
  body (SOURCE-1, FN-1, FN-14). Its primary location is the `yield`.
- **SOURCE-8.** Proposed: a source with no result arrow, which SOURCE-1
  rejects, has the code `source.result`, in the category `phase`. Its primary
  location is the source's name.

Accepted illustration of SOURCE-1, complete module:

```hgl
module examples.source

export fn two_values() -> i64 {
    yield 1s: 7
    yield 1s: 9
}

export fn greeting(const every: duration = 1s) -> str {
    inject logger
    start { log_info(logger, "greeting starts") }
    {
        yield every: "hello"
        yield every: "world"
    }
    stop { log_info(logger, "greeting ends") }
}

export fn counter(const every: duration = 1s, const limit: i64 = 3) -> i64 {
    inject logger
    cache count: i64 = 0
    while count < limit {
        count += 1
        yield every: count
    }
    stop { log_info(logger, convert<str>(count)) }
}

export fn replay(const values: list<f64>, const every: duration = 1s) -> f64 {
    inject logger
    start { log_info(logger, "replay starts") }
    for value in values {
        let doubled = value * 2.0
        yield every: doubled
    }
    stop { log_info(logger, "replay ends") }
}
```

`two_values` has no declaration and no hook: its body is its statements.
`greeting` has an injectable and both hooks and no loop, so its yields stand
in an anonymous block between them. `counter` keeps `count` from one `yield`
to the next as a `cache`, which `stop` reads. In `replay` the block is a
`for`, and `doubled` is a working value evaluated on each pass. Deliberate
rejections, each of the category `phase`: a `when` in a source; a `yield` in
`start` or `stop`; in `greeting`, a `yield` outside the block, or a second
block; `var seen = 0` in any of them; `inject out`; `inject buffer_pool`;
a temporal parameter; and a source with no result arrow,
`fn ticking() { yield 1s: 7 }`, whose `yield` has no output to write
(SOURCE-1; SOURCE-8, proposed: `source.result`).

Proposed timing in `two_values`: the second delay is relative to the resumed
evaluation, so publications occur one and two seconds after the initial
evaluation. Conformance planned.

Accepted illustration of SOURCE-3 and ERR-8, complete module.

```hgl
module examples.closing_prices
fn price_at(x: i64) -> i64 {
    when { return 12 // x }
}
fn close_at(const t: datetime) -> i64 {
    yield t + 3us: 7
    yield t + 5us: 8
}
fn session(x: i64, const t: datetime) -> i64 {
    let p = price_at(x)
    return if p > 0 { close_at(t) } else { -1 }
}
fn status(value: i64, problem: error) -> i64 {
    when modified(problem) && valid(problem) {
        if modified(value) { return -9 }
        if problem.code == "numeric.division_by_zero" { return 0 }
        return -8
    }
    when modified(value) && valid(value) { return value }
}
fn day(x: i64, const t: datetime) -> i64 {
    let c = capture(session, x, t)
    return status(c.value, c.error)
}
fn stamped(const t: datetime) -> i64 {
    inject clock
    {
        yield t + 3us: 7
        let at = clock.evaluation_time
        if at == t + 3us { yield t + 5us: 3 }
        else if at == t + 4us { yield t + 5us: 4 }
        else { yield t + 5us: 5 }
    }
}
```

Start `day` at `t` with `x` equal to 2. Give it 0 at 3us and 2 at
4us, both times measured from `t`. At 3us the division fails before
the source runs. The capture reports the error and `status` gives 0.
`session` ends, its source with it, and 7 is not published. At 4us the
tick of `x` makes a new `session`, whose source begins its body: it
skips the target at 3us, which is past, and at 5us `status` gives 8.
With the zero at 4us instead and no other change after the first input,
`status` gives 7 and 0 at 3 and 4us and nothing at 5us, since no input
makes a new `session`. Calling `session` without the capture lets the
failure end the run (ERR-7, RUN-4).

Now call `stamped(t)` in place of `close_at(t)` in `session`. Give
`x` the values 2 at the start, 0 at 3us and 2 at 5us. The error
still gives 0 at 3us. The source of the new `session` begins at 5us,
skips the past target, reads its clock and publishes 5 at once. With
the 2 at 4us instead it begins there and publishes 4 at 5us. With no
input after the 0 it publishes nothing. Conformance planned.

## Core boundary

Core supplies child lifecycle, scheduling, captures, and publication. Source
operand ordering and suspension semantics are compiler-language obligations.
