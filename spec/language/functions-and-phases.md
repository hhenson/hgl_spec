# Functions and phases

Status: agreed function roles, classification, defaults, lifting, and
anonymous-function scope. The `ref` mode (FN-16) is agreed. FN-17, a
parameter that takes a function, and the pack of FN-8 declared `for` one
are agreed. FN-18, configuration parameters, is agreed, and so is FN-19,
a pack as a value. The native endpoint packs of FN-8 are agreed. FN-20,
what a declaration expects of a call, is agreed. FN-21, that a parameter
a function type writes is a plain one, is proposed. FN-22 and FN-23, how
the alternatives of a `requires` (GEN-34) resolve against a function
type, are proposed. FN-24, whether two anonymous functions written
separately are one function, is proposed. FN-25, a place that holds a
`T?` or a `result` given to a `var` parameter of T, is proposed. That
`final` stands before `impl` is agreed (GEN-52). That it is a word there
alone is proposed (GEN-53).

## Terms

Each term means what the rule named beside it defines. An entry is a
short reading of that rule and adds none. A rule links a term where it
first uses it.

| Term | Reading | Rule |
| --- | --- | --- |
| Sink | A node that has no result | FN-3 |
| Lifted | Of a value function or a value candidate called in composition with a temporal argument: it becomes a node, and its temporal arguments the node's inputs | FN-6 |
| Pack | A parameter that captures the arguments the fixed parameters leave. A positional pack captures those given by position, all of one type, `values: ...i64`, or each of its own, `items: ...Ts`. An ordinary named pack captures those given by name, `named: ...{Fields}`. A named pack declared for a function, `args: ...{As for f}`, captures those a call of that function takes, given by position or by name. In a body the parameter is a pack value, entries under keys, and a loop over keys makes another | FN-8, FN-19 |
| Type pack | A generic parameter written `...Ts`: a sequence of types. A pack written of one, `items: ...Ts` or `named: ...{Fields}`, binds it to the types of what it captures | GEN-1, FN-8 |
| Key | What an entry of a pack is read by: its name, a constant `str`, or, for an entry that has no name, its position, a constant `i64` | GEN-17, FN-8 |
| Function type | The type of a parameter that takes a function, written as a declaration's signature is: `fn(f64) -> f64` takes a function composed where a graph is built, and `const fn(f64) -> f64` a value function | FN-17 |
| Template | A function type, read as the signature the function given must fit: its parameter types in order, the names it writes, and its result | FN-17 |
| Bare | Of a generic function or an operator given to a parameter that takes a function: its name alone, `scale`, with no generic arguments written | FN-17 |
| Pass | One turn of a loop that is unrolled, a statement or a loop form: its body, or its expression, is taken once for each key, field, element or number the loop is over | CTRL-7, CTRL-12, CTRL-15, CTRL-16, EXPR-17, FN-19 |

## Grammar

```ebnf
function_decl = { warning_annotation, NL },
                [ "export" | [ "final" ], "impl" ], [ "const" ], "fn",
                callable_name, [ generic_parameters ],
                [ configuration_parameters ], function_signature,
                [ requires_clause ], { expect_clause }, function_body ;
expect_clause = "expect", expression, "raises", STRING_LITERAL ;
configuration_parameters = "{", configuration_entry,
                           { ",", configuration_entry }, [ "," ], "}" ;
configuration_entry = configuration_parameter | order_statement ;
order_statement = "ordered", ":", ( "false" | requires_clause ) ;
configuration_parameter = [ "const" ], IDENTIFIER, ":", type,
                          [ "=", const_expression ] ;
function_signature = "(", [ parameters ], ")", [ "->", [ "ref" ], type ] ;
parameters = parameter, { ",", parameter }, [ "," ] ;
parameter = [ "ref" ], IDENTIFIER, ":", type, [ "=", const_expression ]
          | "const", IDENTIFIER, ":", value_type, [ "=", const_expression ]
          | "var", IDENTIFIER, ":", type
          | [ "const" ], IDENTIFIER, ":", pack, [ "=", const_expression ]
          | IDENTIFIER, ":", function_type ;
pack = "...", type, [ cardinality ]
     | "...", "{", type, [ "for", IDENTIFIER, [ "without", without_names ] ], "}",
       [ cardinality ] ;
without_names = IDENTIFIER, { ",", IDENTIFIER } ;
function_type = [ "const" ], "fn", "(", [ function_type_parameters ], ")",
                [ "->", [ "ref" ], type ] ;
function_type_parameters = function_type_parameter,
                           { ",", function_type_parameter }, [ "," ] ;
function_type_parameter = [ IDENTIFIER, ":" ], type | pack ;
function_body = "=>", expression | block ;
function_expr = "fn", "(", [ lambda_parameters ], ")", [ "->", type ],
                ( "=>", expression | block ) ;
lambda_parameters = lambda_parameter, { ",", lambda_parameter }, [ "," ] ;
lambda_parameter = IDENTIFIER, [ ":", type ] ;
```

GEN-45, proposed, has `order_statement`. GEN-52 has `final`, and GEN-53,
proposed, where it is an ordinary name.
Parameter role is checked from the containing declaration. The production
admits `const` and a default on a pack, which FN-8 rejects. A `var`
parameter has no default, and is neither `const` nor a pack, and FN-15
says which types it has. A
`ref` parameter is neither `const` nor a pack, and FN-16 says which
functions take the mark.
Local source/native declaration matching is defined in the native chapter.

## Rules

- **FN-1.** A `const fn` is a value function. It computes ordinary values for
  one invocation: its parameter and result types are ordinary value types.
  Three kinds of parameter are the exception: one of a capability's type
  (TIME-8); in a native value function, a fixed endpoint parameter or an
  endpoint pack (FN-8, TIME-9); and
  one that takes a function (FN-17), which holds no value.
  It is not inherently pure or compile-time-only. Parameter-level `const`
  instead fixes configuration: a `const` parameter takes what is fixed when
  the graph is built. In composition that is any ordinary value. In a hook
  and in a value function it is a constant expression: a const expression
  as UNIT-13 has it, which here may also read generic value parameters and
  the enclosing function's own `const` parameters. So it is of literals,
  enum members, constants (UNIT-13) and those parameters, and of
  constructors, calls of value functions and operators, and an `if`, on
  those: `pick(double(WIDTH))` for a constant `WIDTH`. These expressions admit a
  field of, or an entry at a constant index of, a constant, a generic value
  parameter, an enclosing `const` parameter, or another read admitted by
  this rule. One that reads no parameter is evaluated as a constant's
  expression is, and a failure in evaluating it rejects as a constant's
  does (`constant.failure`, ERR-9). One that reads a `const` parameter of
  the enclosing function is evaluated where the function runs, for each
  call, and fails there as any expression does.
  A temporal `fn` has temporal non-const parameters and a temporal result;
  an omitted result arrow means outputless.
  A parameter that takes a function is neither temporal nor `const`, in a
  temporal function as in a value function: it is no connection and no
  value, and is fixed where the call is compiled (FN-17).
  An operator is neither: each of its candidates is one or the other (GEN-4).

  Codes, each with its primary location:

  - `argument.constant`: in a hook or a value function, a `const` parameter
    given what is no constant expression; the argument.
  - `node.in_value_function`: `state`, `cache`, `inject`, `start`, `when` or
    `stop` in a `const fn` whose body is HGL, or in an anonymous function of
    kind `const fn`, one written in a hook among them (FN-7, FN-9, FN-17a);
    the keyword. A native one is NATIVE-3's.

- **FN-2.** An ordinary temporal body with no node-only construct describes
  composition: the function is a graph. `state`, `cache`, `start`, `when`,
  `stop`, `yield`, or an `inject` of any capability but `global_state`
  classifies that complete body as runtime: the function is a node. A graph
  may inject `global_state` (FN-9). An anonymous function is never a node:
  FN-17a says what its body is. Classification precedes phase
  checking, even if the trigger occurs in an invalid nested position. Generic
  selection, target choice, and optimizer decisions cannot change the role.
  A node's body is its `state`, `cache`, and `inject` declarations and then
  its `start`, `when`, and `stop` hooks, and nothing else: a local that
  every hook reads is a `cache`, and work done once belongs in `start`.
  A source, a body with `yield`, is a node of the other form, whose
  declarations, hooks, and statements SOURCE-1 gives.

  Codes, each with its primary location:

  - `node.statement`: a statement of a node's body that is no declaration and
    no hook, in a node that is no source; the statement.

- **FN-3.** Iteration and conditionals follow the containing phase. They do
  not alone classify a body as runtime. A composition body cannot read current
  input payloads. There a temporal parameter, and the result of a temporal or
  lifted call, is a connection: the argument of a call, the operand of a
  symbol, a condition, a bound local, or what is returned. Where an
  ordinary value or a compile-time constant
  is required, a `switch` label, a `const` parameter's argument, a generic
  argument, a size, a tuple's index, a range's bound (EXPR-16), the option
  of a `capture` (ERR-8), or the condition of a `while` (CTRL-15), a
  connection rejects. An ordinary value of type T is accepted where
  composition expects a connection of T, and is wired as a constant, one
  publication when the graph starts: a literal, a constant (UNIT-13), a
  `const` parameter, or an all-scalar call (FN-6).
  A runtime hook can call value helpers but cannot silently
  construct a temporal child call. In a hook a temporal parameter that is
  not `ref` (FN-16) is a value of its declared type, read as in a value
  function, a child of it (TIME-9)
  where that child is admitted (TIME-1); TIME-9 has the operations on the endpoint
  itself. Mixed incompatible phase work is rejected.
  A composition body calls any function. A value function called there is
  lifted when an argument is temporal (FN-6). Otherwise it is evaluated in
  wiring, before the run. Wiring evaluates the whole of a graph function
  once, in the order written: every statement, each branch of a temporal
  `if`, each case of a temporal `switch`, each candidate of a `dispatch` that
  a call of it can choose, its block among them (GEN-39e, which leaves their
  order open), each implementation that an instance of a mesh can choose, once
  for the instance (MESH-2), and the body of a graph function
  given to an operator that makes children, core's `map` among them (CTRL-2,
  CTRL-7). Where a node or a value function is given there, wiring lays out
  the node, or lifts the value function to one (FN-6, FN-17a), without
  running its body. The lifted function runs in evaluation on the child's
  inputs. A node starts, evaluates and stops as usual (TIME-5). Neither runs
  where no child is made. Wiring evaluates a graph's body whether or not the
  branch is ever selected or the child ever made, and a failure there ends
  the application at startup (RUN-4). Nothing ordinary is evaluated again
  while the program runs: a child that starts is made from what wiring laid
  out, and has the same nodes and the same configuration each time it starts
  and for each member. Where these chapters say that an ordinary value is
  evaluated, fixed, read or known where or when a graph is built, or that a
  loop is unrolled or a branch composed there, they mean in wiring. Where
  they say that a child or a client is built while the run is under way
  (SVC-4, SVC-9, SVC-55), they mean that its nodes are made and started then,
  from that wiring.

  The condition of an `if`, the selector of a `switch` and what a `for`
  loops over, where each is an ordinary value, are evaluated so too, and
  once in each pass where a loop's body holds them. Such an `if` or
  `switch` composes the one branch it selects (CTRL-1, CTRL-15), and wiring
  evaluates nothing of the others. The bounds of a range are evaluated
  once, before its first pass (EXPR-16, CTRL-17). The condition of a
  `while` is tested each time the loop decides whether to take another
  pass, and can change between passes (CTRL-15).

  A runtime body calls only value functions, as a value function does, and as
  value code does, a test's outside an `eval` or a `run` and an application's
  statements (TST-3, UNIT-14). Any body calls an operator; in a runtime body
  or a value function the call selects a value candidate, and in value code
  the candidate selected must be one (GEN-5).

  *A node whose result nothing uses is wired out.* A [sink](#terms) is
  always in the graph that it is wired in. A node with a result is in it
  only where that result is used, directly or through other nodes, in one
  of these ways:

  1. A sink takes it, by a passive input (TIME-3) or a `ref` one too.
  2. It is the result of the function that a run statement or an `eval`
     names (RUN-1, TST-5), or an output or a status that an adaptor assigns
     (SVC-10, SVC-49).
  3. It is the result of a child graph whose host is in the graph (TIME-2).
  4. It is given to a call of a `subscribe`, a `request`, a `publish` or a
     `channel` (SVC-9), as the argument or as a channel's `reset` (SVC-47),
     or it is the key of an ask of a mesh. Every such call, one of a channel
     with no parameter too (SVC-14), and every such ask is in the graph
     whether or not its own result is read (MESH-3, condition 5).
  5. A host that is in the graph depends on it (TIME-2, condition 3): it is
     the condition of an `if`, the selector of a `switch`, the keys or any
     argument, one that no node reads among them.

  Any other node with a result is wired out: it does not start, evaluate,
  fail or stop. That holds of a call written as a statement, of one whose
  result is bound and never used, of a lifted call (FN-6) and of a source
  (SOURCE-1). Where equal calls share a node, a use of one of them is
  enough. What a node does beside its result, a line that it prints or a
  `put` into the store (core's CAP-6), is no use of the result: it keeps no
  node in the graph, and it is not done where the node is wired out. Core's
  `null_sink(value)` is a sink that does nothing: given the result of a
  node, it keeps that node in the graph.

  The host of a child graph, that of an `if`, a `capture` or a `map` among
  them, is in the graph where its result is used. It is also in it where a
  child graph that it can make holds a sink, or a call or an ask of item 4,
  at any depth. By item 3 what each of its child graphs returns then counts
  as used in that child graph, though nobody reads it outside. A graph that
  is called in place is none (TIME-2, condition 1): its result is used only
  where the caller uses it.

  A call whose node is wired out is checked and wired as any other: its
  arguments, its `expect` lines where it is compiled (FN-20), the `bind` of
  a service that it reads (SVC-11). A call that wiring evaluates has no node,
  and runs. A node in the graph starts and stops with the graph it belongs
  to (TIME-5, RUN-4), in a branch only while that branch is selected
  (CTRL-2), and its inputs and scheduled wakes say when it evaluates (TIME-2,
  TIME-3). A call inside the operand of `type` composes no node (TYPE-18).

  *Equal calls share one node.* In one graph lifetime, equal calls of a
  node are one node with one output, if it has any (FN-9). A lifted call
  of a value function or of an operator's candidate is such a call (FN-6).
  Two calls are equal where they select the same declaration or candidate
  with the same generic arguments, and every input and the whole
  configuration match. One difference gives two nodes, though the body
  ignores the argument that differs. The shared node has one identity in
  an error's context (ERR-4), and a use of the same output through either
  call designates the same endpoint (TIME-10). A result taken whole in one
  place and as a nullable in another (ERR-15) is one call's: the two
  connections keep their types. Two uses of one connection in the same form
  are one endpoint in a graph lifetime. So where `quote` gives a
  `result<i64, error>` and `g` takes an `i64?`, `g(quote(x))` written twice
  is one `g`. Two inputs that happen to hold equal prices are still two.

  Bindings are compared after defaults are applied (UNIT-8):

  | Binding | Matches where |
  | --- | --- |
  | An input, one given in braces among them (FN-18) | It is the same endpoint. Two endpoints that hold equal values are two inputs |
  | An input left out that is never valid | The other is left out too. An input that publishes null is another |
  | A `const` argument, or a scalar argument of a lifted call | The two values are identical |
  | A function | It is the same function with identical captures (FN-14, FN-17). One that a parameter gives on is still the function it was given. FN-24 has two anonymous functions written separately |
  | A pack | Its entries match in order, each key and its binding (FN-8, GEN-17). Entries that a pack gives on to another call are compared as that call binds them (FN-19) |

  Two lifted calls are equal only where they also wait for the same
  inputs. A slice in brackets waits for an end or a step where a call by
  name takes its default (GEN-21h, condition 4). So with `n` a connection
  of `i64`, `xs[::n]` and `slice(xs, step: n)` are two nodes, and
  `xs[::n]` written twice is one.

  Two values are identical where their types are the same and their
  contents are, down to each element and field: a set's by membership, and
  a dictionary's by key and value. At every depth the sign of a
  floating-point zero counts, and any two NaNs match (UNIT-13). This is not
  `==`: an `error` is compared by its code, its message and its context, one
  with no context differing from one that has it (ERR-4). An ordinary value
  wired as a constant is an input: in one graph lifetime identical values
  so wired are one endpoint, however each is written, a default among them
  (UNIT-8).

  *What is not shared.* A call of a graph composes its body, whose nodes
  share under this rule in the graph that calls it. Each composition of a
  temporal `if`, a temporal `switch` or a `map` has children of its own, and
  a result of its own if it has any (CTRL-2, CTRL-7, core's MAP-7), and each
  `capture` a child and a boundary of its own (ERR-7, ERR-8). Each
  composition of a `reduce` has its own calls of the combining function, and
  a step that restarts begins with fresh state (core's RED-2). The result of
  a `reduce` may be its seed itself, so two equal ones need not give two
  endpoints. A result used twice is still one connection. Inside a child
  equal calls share. A child shares no node made in it, and no constant wired
  in it, with the graph around it, with another child, or with an earlier
  lifetime of its own. A connection passed into it stays the same endpoint.
  Each call of a service is a client of its own (SVC-3, core's CSVC-14): two
  equal calls of a `request` make two requests. Each call of a mesh asks for
  itself, and equal ones read one member (MESH-2). Clients read a `feed`, and
  the stream of a `subscribe` key, as SVC-4 and SVC-5 say, and SVC-13 counts
  the calls of a channel.

  *A graph may call itself where an ordinary value ends the calls.* Wiring
  composes only the branch that an ordinary `if` or `switch` selects
  (CTRL-1, CTRL-15). A graph that always calls itself rejects where it is
  declared. The paragraphs after the examples say which calls count.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.graph_recursion

  fn settle(go: bool, n: i64) -> i64 {
      # expect-error(type, "graph.recursive")
      if go { settle(go, n) } else { n }
  }

  fn nest(const depth: i64, x: i64) -> i64 {
      if depth == 0 { x } else { nest(depth - 1, x) }
  }

  fn three(x: i64) -> i64 => nest(3, x)
  ```

  In `settle` the condition is a connection. The `if` is temporal, and
  wiring evaluates both its branches. So the call is always wired and
  `settle` rejects, though nothing calls it. In `nest` the condition is
  an ordinary value and wiring composes one branch. `three` wires `nest`
  four times and returns its input: `x: [5, _, 6]` gives `[5, _, 6]`.
  A graph that calls `nest(-1, x)` passes the source check. Its depth
  never reaches zero, so its wiring fails at startup
  (`graph.depth_limit`).

  Deliberate source rejection (`graph.recursive`), bounded fragment, two
  graphs of one module:

  ```hgl
  fn ping(x: i64) -> i64 => pong(x) + 1
  fn pong(x: i64) -> i64 => ping(x)
  ```

  `ping` and `pong` always call each other. The pair is reported once, at
  the call of `pong` in `ping`, the first of the two. The pair is a
  fragment and no rejection case: the module that remains without a
  case's owner must compile (TST-13, TST-14), and `pong` without `ping`
  does not. Conformance planned.

  Accepted fragment, bounded, a candidate a test declares:

  ```hgl
  operator same<T>(x: T) -> T
  impl fn same<T>(x: T) -> T => x

  fn wired(x: i64) -> i64 => same(x)

  test closed {
      impl fn same(x: i64) -> i64 => wired(x)
      assert true
  }
  ```

  `same(x)` in `wired` counts the generic candidate, which the module as
  released selects and which does not call `wired`. The candidate of
  `closed` calls `wired` and closes no round through it: `wired` is
  accepted where it is declared, whatever a test declares. Conformance
  planned.

  For the source check, count calls of graphs whose declarations are known
  where the calling graph is declared. A graph of another module is known
  there only if the caller's module imports that module. So graphs whose
  calls lead back to one another are all of one module. Count a call of a
  generic graph whatever its generic arguments are, and a call of an
  operator where the declaration settles which graph candidate it calls
  (GEN-7). The candidate counted is the one selected where the call is
  written: in a declaration of the module, the one the module as
  released selects, and in a declaration of a test, the one that test
  selects, the candidates the module's tests declare among them
  (TST-1). So a candidate a test declares closes no round through a
  declaration of the module. Count a graph called by `capture` as the
  same graph called
  directly (ERR-7). Giving a function as an argument makes no call of it
  here. A call through a function parameter does not count (FN-17). Nor does
  a call of a `dispatch`, which GEN-39g judges, or one of a mesh: its members
  may read one another, and MESH-6 says what a circle of them gives.

  Such a call is *always wired* unless it is in the operand of `type`
  (TYPE-18), in an anonymous function's body, in a branch of an ordinary
  `if` or a case of an ordinary `switch` (including `default`), or in a
  loop body, including the expression a loop repeats (EXPR-17, FN-19a). A
  call is also left out where an earlier `return` can skip it, including
  one in an ordinary branch, case or loop. Ignore returns inside `type` and
  anonymous functions. The expression a `return` gives is evaluated before
  it returns. A `return` in a temporal branch or case can skip later work
  in that same branch or case only (CTRL-5, CTRL-14, CTRL-15). The check
  uses no condition's value, even a literal's.

  A graph is rejected where declared if a sequence of one or more
  always-wired calls leads from it back to itself, even if nothing calls it
  (`graph.recursive`). Only such a sequence gives this code. The bound on
  generic instances still applies at compilation (GEN-13d).

  The rejection is reported once for each set of graphs that so reach one
  another. A set holds every graph that reaches
  one of its graphs and is reached from it, so two sets share no graph. A
  graph alone is a set where it so calls itself. Graphs `a` and `b` that
  call each other and a graph `c` that calls itself are two sets, with a
  report each. A graph that calls itself and is also on a way round through
  other graphs is in their set, and has no report of its own. The report
  names the graphs on the way round through the call it is at.

  *Wiring that nests too deep fails at startup.* An implementation bounds
  the number of graph calls being wired one inside another. A completed
  call no longer counts. Exceeding the bound fails wiring at startup
  (`graph.depth_limit`, RUN-4, ERR-8). The bound is low enough that wiring
  fails with this code before the stack ends, on every supported platform.

  Codes, each with its primary location:

  - `graph.recursive`: once for each set of graphs that reach one another by
    always-wired calls; the first such call to a graph of the set, in the
    set's first graph in the order of ERR-22.
  - `call.role`: a temporal function called from a value function or a runtime
    hook; the callee's name. TST-3 and UNIT-14 have value code's.
  - `connection.as_constant`: a connection where composition requires an
    ordinary value or a constant; the expression. So is one given to a
    function that declares a `var` parameter, which is not lifted (FN-15), to
    a value function's configuration parameter (EXPR-14), or to a call on the
    store that a graph injects (FN-9), and one read by the condition of a
    graph's `expect` (FN-20). An assignment into a connection that no temporal
    candidate of `setitem_` or `setattr_` takes is `operator.no_candidate`
    instead (GEN-5, GEN-21).

- **FN-4.** A temporal/value pair may share a name. A call written in
  composition takes the definition it matches directly, before one it
  matches only by lifting, as among an operator's candidates (GEN-5, R8): a
  call with a temporal argument takes the temporal definition, and an
  all-scalar call (FN-6) takes the value definition. An eval's target
  takes the temporal definition if one exists; runtime/value evaluation
  chooses the value definition. A bad selected
  signature is an error, not fallback to the other role. Two definitions
  of the same exact role remain duplicates.
  An operator's candidates are no such pair: GEN-5 selects among them.
- **FN-5.** `const` is a modifier only in a position admitting that modifier.
  Otherwise it is an ordinary name, including for an operator or function.
  `const(argument)` is an ordinary call resolved by the usual naming and
  phase rules; it has no intrinsic function-role selection behavior.
- **FN-6.** A selected value helper, a `const fn` or a value candidate of an
  operator, with temporal arguments in composition is lifted: temporal
  arguments become inputs; scalar arguments and omitted defaults bind as
  configuration. Equal lifted calls share a node (FN-3). A supplied
  temporal argument remains an
  input even when its parameter has a default. A configuration parameter
  (FN-18) takes no temporal argument (EXPR-14). Any input notification activates
  the node; FN-11 defines admission and binding. Each admitted evaluation
  publishes its result, including an equal result. An outputless helper lifts
  to a sink. FN-15 excepts a helper that marks a parameter `var`.
  All-scalar calls execute directly and invent no source timing. Ordinary
  validity is not `all_valid`.
  In value code, a test's outside an `eval` or a `run` and an
  application's statements, nothing is lifted (TST-3, UNIT-14).
- **FN-7.** A composition return selects a connection; a runtime return
  publishes and exits the function's current evaluation, including any later
  `when` handlers. Completing a runtime handler without a write produces no
  tick. A value return yields an ordinary
  value. `return` with no value ends a function that declares no result;
  in a temporal function that declares one it ends the evaluation and
  publishes nothing itself: a write already made through `out` stands
  (TIME-7), and with none there is no tick. A `const fn` that declares a
  result returns a value of that type:
  `return` with no value rejects there, as `return value` does in a function
  that declares no result. A body that ends in an expression returns that
  expression, as an arrow body does: `{ value }` and `=> value` are one
  body. In a function that declares no result the expression is a statement
  and its value is dropped; only `return value` rejects there. A `const fn`
  that declares a result ends every path in `return value` or in its body's
  value: one that can reach its end with no value rejects
  (`return.missing`). Whether it can is judged from the body's form, as
  CTRL-11 judges whether a `var` is assigned: a loop's body may run no
  times, whatever its condition, so `while true { return 1 }` ends no
  path.
  An anonymous function takes its kind and the context for its parameter
  and result types from the parameter it is given to (FN-17) or its direct
  call (FN-10). A direct call in composition gives the anonymous function
  kind `fn`. Elsewhere it gives it kind `const fn`. An expression that must
  be a compile-time constant (UNIT-13) is no composition, wherever it
  stands: a direct call in it is `const fn`. The argument of a `const`
  parameter in composition is no such expression, since it may be any
  ordinary value (FN-1): a direct call there is `fn`. In a direct call each
  argument gives the type its parameter leaves unwritten. An unwritten
  result takes the type the call's place expects. If the call's place
  supplies no type either, the result is the type of the body's value, or
  no result where the body gives none (as in FN-17c). Inference creates no
  callable value type.

  Codes, each with its primary location:

  - `return.missing`: the function's name, or the anonymous function (FN-17c).

- **FN-8.** A [pack](#terms) is one parameter that takes many
  arguments: those the fixed parameters leave. A positional pack takes
  the ones given by position, and an ordinary named pack the ones given
  by name.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.packs

  const fn sum(scale: i64, values: ...i64) -> i64 {
      var total = 0
      for value in values { total += value }
      return total * scale
  }

  const fn count<...Ts>(items: ...Ts) -> i64 {
      var n = 0
      for arg in arg_keys(Ts) { n += 1 }
      return n
  }

  const fn names<...Fields>(named: ...{Fields}) -> str {
      var out = ""
      for arg in arg_keys(Fields) { out += arg + " " }
      return out
  }

  const fn both<...Ts, ...Fields>(label: str, items: ...Ts, named: ...{Fields}) -> str =>
      label + " " + names(...named)

  # expect-error(type, "pack.duplicate")
  const fn two_packs(first: ...i64, second: ...str) -> i64 => 0

  # expect-error(type, "pack.order")
  const fn late(values: ...i64, scale: i64) -> i64 => 0

  test packs {
      assert sum(2, 3, 4) == 14
      assert sum(2) == 0
      assert count(1, "a", 2.5) == 3
      assert names(bid: 1.0, size: 3) == "bid size "
      assert both("q", 1, 2.5, size: 3, side: "bid") == "q size side "
  }
  ```

  `sum` takes `2` as `scale`, and its pack takes what is left: `3` and
  `4`, or nothing. `count`'s pack takes each argument with its own
  type, so `Ts` is `i64`, `str` and `f64`. `names`'s pack takes `bid`
  and `size` under the names the call writes. In `both` the positional
  pack takes `1` and `2.5`, and the named pack `size` and `side`.
  `two_packs` has two positional packs, and in `late` a fixed parameter
  follows a pack.

  1. Packs capture the arguments the fixed parameters leave, in the order
     of the call, but for the pack of condition 8.
  2. `...T` captures the positional ones: all of type T, or each of its
     own type when T is a declared [type pack](#terms).
  3. An ordinary named pack `...{Fields}` captures each entry under its
     source name, where `Fields` is a type pack among the generic
     parameters of the same declaration, named bare. A name that is no
     such type pack rejects (`pack.undeclared`).
  4. Packs have no defaults (`pack.default`), cannot be const
     (`pack.const`), and follow all fixed parameters (`pack.order`).
  5. A declaration has at most one positional pack and at most one named
     pack: a second of either kind rejects (`pack.duplicate`), since
     nothing would say which of the two an argument is for. A positional
     pack beside a pack declared for a function (FN-8b) rejects the same
     way: every argument after that function is the function's own
     (FN-18), so the positional pack could never be given.
  6. Cardinality and reflection follow the generic chapter (GEN-10c,
     GEN-17).
  7. A native value function's packs may borrow endpoints (FN-8a). A
     named pack may be declared for a parameter that takes a function,
     and then takes that function's arguments, by position or by name
     (FN-8b): FN-8c gives its keys, and FN-8d its `without`.
  8. FN-8e says what an ordinary named pack or a named endpoint pack
     (FN-8a) takes, and in which order, where a function type of the same
     declaration also writes its type pack.

  FN-8a. **Endpoint packs of a native value function.** A native value
  function may borrow endpoints in either pack. It can then ask whether
  an input is valid.

  1. For an ordinary payload type T, `args: ...endpoint<T>` takes
     positional endpoints of T.
  2. For a type pack As of the declaration, `args: ...endpoint<As>`
     takes one endpoint per position and binds As to their payload
     types in order.
  3. For a type pack Ks of the declaration, `kwargs: ...{endpoint<Ks>}`
     binds Ks to each named endpoint's payload type under its original
     name, in argument order. Where a function type of the declaration also
     writes Ks, the names and their order are those of the function given
     (FN-8e, condition 8).
  4. `As[k]` or `Ks[k]` thus names the payload type at key `k` (GEN-17).
  5. Each borrow has the lifetime of this call (TIME-9).
  6. The same matching and cardinality rules apply, including when the
     other pack takes ordinary values or there are fixed parameters.
  7. An empty capture binds an empty type pack wherever its cardinality
     admits zero.

  Accepted illustration and deliberate rejections, complete module
  (FN-3, FN-19c, TIME-9). Here the example native `count_ready` returns
  how many of its borrowed inputs are valid when called.

  ```hgl
  module examples.borrowed_packs

  native const fn count_ready<...As, ...Ks>(
      const label: str, args: ...endpoint<As>, kwargs: ...{endpoint<Ks>},
  ) -> i64

  native const fn inspect<...Vs, ...Ks>(values: ...Vs, inputs: ...{endpoint<Ks>}) -> i64

  native const fn ready(args: ...endpoint<f64>) -> i64

  fn count_inputs<...As, ...Ks>(args: ...As, kwargs: ...{Ks}) -> i64 {
      when valid([]) {
          return count_ready("quote", ...args, ...kwargs)
      }
  }

  fn quote(price: f64, open_size: i64) -> i64 =>
      count_inputs(price, size: open_size, side: "bid")

  fn early(trigger: i64, x: i64) -> i64 {
      when modified(trigger) && valid([]) { return inspect(7, reading: x) }
  }

  fn none(x: f64) -> i64 {
      when modified(x) { return count_ready("empty") + ready() }
  }

  fn literal(x: i64) -> i64 {
      # expect-error(phase, "endpoint.argument")
      when modified(x) { return inspect(7, reading: 3) }
  }

  fn mixed(x: f64, y: i64) -> i64 {
      # expect-error(type, "type.mismatch")
      when modified(x) { return ready(x, y) }
  }

  # expect-error(type, "endpoint.position")
  const fn held(x: endpoint<i64>) -> i64 => 0

  # expect-error(type, "endpoint.position")
  native const fn lent(x: i64) -> endpoint<i64>
  ```

  In `quote` the native receives one positional endpoint of `f64` and
  the named endpoints `size` of `i64` and `side` of `str`, in that
  order. Once `price` and the constant input `side` have published, a
  call returns 2 if `size` has never published, then 3 after it does.
  `"quote"` supplies the fixed constant parameter. `inspect` takes
  ordinary positional values and borrowed named inputs: `early` does
  not require `x` valid, so it may borrow it before it is valid.
  `none`'s packs capture nothing. `literal` gives the borrowed position
  a literal (`endpoint.argument`, TIME-9), and `mixed` gives `ready` an
  endpoint of `i64`. A result
  `-> endpoint<i64>`, or an ordinary HGL parameter `x: endpoint<i64>`,
  puts the borrow outside its admitted position (`endpoint.position`,
  TYPE-12): core's
  [endpoint escapes](https://github.com/hhenson/hgl_core/blob/main/tests/conformance/language/rejected/endpoint_escapes.hgl)
  has both. Other conformance is planned.

  FN-8b. **A pack declared for a function.** A named pack may be
  declared for a parameter that takes a function (FN-17),
  `args: ...{As for f}`. A declaration then takes a function together
  with the arguments to call it with.

  1. It takes the arguments a call of `f` takes, positional or named,
     matched to `f`'s parameters as that call's are (EXPR-2, FN-4).
  2. The matching settles which parameter each argument is for, and
     nothing of its type.
  3. `As` holds, under each [key](#terms) (FN-8c), the type of that
     argument, which need not be the parameter's own: the declaration's
     `requires` says what it may be (GEN-17).
  4. A parameter that has a default and is given no argument is not in
     `As`.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.pack_for_function

  const fn scaled(price: f64, factor: f64 = 2.0) -> f64 => price * factor

  const fn given<R, ...Ps, ...As>(f: const fn(...{Ps}) -> R, args: ...{As for f}) -> str {
      var out = ""
      for arg in arg_keys(As) { out += arg + " " }
      return out
  }

  const fn fits<R, ...Ps, ...As>(f: const fn(...{Ps}) -> R, args: ...{As for f}) -> bool
      requires each arg in arg_keys(As) { As[arg] == Ps[arg] } => true

  const fn surplus() -> bool {
      # expect-error(type, "argument.unexpected")
      return fits(scaled, 1.0, 2.0, 3.0)
  }

  const fn unknown() -> bool {
      # expect-error(name, "argument.unknown")
      return fits(scaled, rate: 1.0)
  }

  const fn missing() -> bool {
      # expect-error(type, "argument.missing")
      return fits(scaled)
  }

  const fn text() -> bool {
      # expect-error(constraint, "requires.unmet")
      return fits(scaled, "a")
  }

  test pack_for_function {
      assert given(scaled, 1.0, 3.0) == "price factor "
      assert given(scaled, 1.0, factor: 3.0) == "price factor "
      assert given(scaled, 1.0) == "price "
      assert given(scaled, "a") == "price "
      assert fits(scaled, 1.0)
  }
  ```

  `given` returns the keys of `As`. `1.0` and `3.0` are matched to
  `price` and `factor` as the arguments of `scaled(1.0, 3.0)` are, by
  position or by name. The call that gives `factor` nothing has no such
  key (condition 4). `scaled` has no third parameter, none named
  `rate`, and no default for `price`, so those three calls reject as
  the calls of `scaled` would (condition 1). `given(scaled, "a")` is
  accepted: `"a"` is for `price`, and `As` holds `str` under that key
  (conditions 2 and 3). `fits` asks each argument to be of its
  parameter's type, so there `"a"` rejects (`requires.unmet`, GEN-3).

  FN-8c. **The keys of a pack declared for a function.** Each argument
  such a pack takes has a key: the name of the parameter it is matched
  to; a position, where `f`'s own positional pack takes it; or the name
  the call gives it, where `f`'s own named pack does. `Ps` is the type
  pack the function type writes, `f: fn(...{Ps}) -> R` (GEN-17).

  1. An argument takes the name of its parameter as its key (GEN-17),
     whether the call gave it by position or by name.
  2. One that `f`'s own positional pack takes has no name, and its key
     is its position in that pack.
  3. `Ps` has an entry at each such position, of that pack's element
     type: as many as the call gives the pack, and none where it gives
     none.
  4. One that `f`'s own named pack takes keeps the name the call gives
     it as its key, and `Ps` has an entry under that name, of the type
     that pack gives the entry: the argument's own, where the pack is
     of a type pack.
  5. A function's own pack has no entry in `Ps` otherwise.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.pack_for_keys

  const fn total(scale: f64, values: ...f64) -> f64 => scale

  const fn tagged<...Fields>(first: i64, named: ...{Fields}) -> i64 => first

  const fn keys_of<R, ...Ps, ...As>(f: const fn(...{Ps}) -> R, args: ...{As for f}) -> str {
      var out = ""
      for arg in arg_keys(As) {
          if arg == 0 { out += "0 " } else if arg == 1 { out += "1 " } else { out += arg + " " }
      }
      return out
  }

  const fn fits<R, ...Ps, ...As>(f: const fn(...{Ps}) -> R, args: ...{As for f}) -> bool
      requires each arg in arg_keys(As) { As[arg] == Ps[arg] } => true

  const fn text() -> bool {
      # expect-error(constraint, "requires.unmet")
      return fits(total, 2.0, "a")
  }

  test pack_for_keys {
      assert keys_of(total, 2.0, 3.0, 4.0) == "scale 0 1 "
      assert keys_of(total, 2.0) == "scale "
      assert keys_of(tagged, 1, label: "a", size: 2) == "first label size "
      assert fits(total, 2.0, 3.0, 4.0)
      assert fits(tagged, 1, label: "a")
  }
  ```

  `2.0` is matched to `scale` and takes that name as its key, though
  the call gave it by position. `3.0` and `4.0`, which `total`'s own
  pack takes, have the keys 0 and 1, and `Ps` has an `f64` at each, so
  `fits` holds for them and not for `"a"` at the key 0. With `2.0`
  alone the pack takes nothing, and neither `As` nor `Ps` has a
  position. `label` and `size` keep the names the call gives them.
  `tagged`'s own pack is of a type pack, so `Ps` has `str` under
  `label`, the argument's own type, and `fits` holds.

  FN-8d. **`without`.** A pack declared for a function may leave out
  parameters of that function, which the declaration gives the function
  itself.

  1. `without` names the parameters the matching leaves out, which the
     declaration gives the function itself: one,
     `args: ...{As for f without key}`, or several,
     `without key, index`.
  2. Each name after it is a generic value parameter of the
     declaration: a constant `str`, which is one parameter's name, or a
     constant `set<str>`, which is the names of as many as it holds.
  3. A name `f` has no parameter for leaves nothing out.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.pack_without

  const fn labelled(key: str, price: f64, weight: f64 = 1.0) -> str => key

  const fn rest<R, ...Ps, ...As, const skip: str = "key">(
      f: const fn(...{Ps}) -> R, args: ...{As for f without skip},
  ) -> str {
      var out = ""
      for arg in arg_keys(As) { out += arg + " " }
      return out
  }

  const fn fewer<R, ...Ps, ...As, const skip: set<str>>(
      f: const fn(...{Ps}) -> R, args: ...{As for f without skip},
  ) -> str {
      var out = ""
      for arg in arg_keys(As) { out += arg + " " }
      return out
  }

  const fn pair<R, ...Ps, ...As, const one: str, const two: str>(
      f: const fn(...{Ps}) -> R, args: ...{As for f without one, two},
  ) -> str {
      var out = ""
      for arg in arg_keys(As) { out += arg + " " }
      return out
  }

  const fn named_key() -> str {
      # expect-error(name, "argument.unknown")
      return rest(labelled, key: "a", price: 2.5)
  }

  test pack_without {
      assert rest(labelled, 2.5) == "price "
      assert rest(labelled, "a", 2.5) == "price weight "
      assert rest{skip: "price"}(labelled, "a") == "key "
      assert rest{skip: "other"}(labelled, "a", 2.5) == "key price "
      assert fewer{skip: {"key", "weight"}}(labelled, 2.5) == "price "
      assert pair{one: "key", two: "price"}(labelled, 3.0) == "weight "
  }
  ```

  Each function returns the keys of `As`. `rest` leaves out `key`
  unless a call says otherwise, so `price` is the first parameter left,
  and `2.5` is for it. In the second call `"a"` is for `price` and
  `2.5` for `weight`: the matching goes by the parameters left, not by
  an argument's type (FN-8b, condition 2). With `skip` the name
  `price`, `"a"` is for `key`. `labelled` has no parameter `other`, so that call leaves
  nothing out. `fewer` leaves out both names of its set, and `pair` its
  two names, so `3.0` is for `weight`. In `named_key` the matching has
  no parameter `key` to give `"a"`, so the name is unknown there, as a
  call of a function with no such parameter has it (FN-8b,
  condition 1).

  FN-8e. **A named pack that shares a function's type pack.** A
  declaration may write one type pack both in a function type and as an
  ordinary named pack, `f: const fn(...{Ks}) -> R, kwargs: ...{Ks}`.
  `Ks` is then one set of names with their types: the parameters it
  stands for in the function given
  ([GEN-17](generics-and-operators.md#rules), condition 1).

  1. The call gives the named pack exactly the names of those
     parameters, in any order, and each argument is for the parameter of
     its name. A parameter that has a default is given too. `Ks` and the
     pack have the order in which the function given declares them,
     whatever order the call writes. The arguments are evaluated in the
     order written (EXPR-2).
  2. A name that is none of them rejects (`argument.unknown`), at the
     first such name in the order the call writes.
  3. Where every name given is one of them and one is missing, the call
     rejects (`argument.missing`), at the callee's name.
  4. Either report lists the names of those parameters.
  5. A plain function and an
     [operator](generics-and-operators.md#terms) do the same. Where the
     operator's own declaration shares the type pack, the names are
     checked against it before a candidate is selected, so a wrong name
     has the code above and not `operator.no_candidate`
     ([GEN-5](generics-and-operators.md#rules), condition 5).
  6. A name that the callee takes itself, a fixed parameter's or a
     generic value parameter's (EXPR-2), is given to that and never to
     the pack. An operator's are the names that its own declaration
     writes, whatever a candidate calls the same parameter
     ([GEN-4c](generics-and-operators.md#rules)), and every
     [option](generics-and-operators.md#terms) of any of its candidates
     that a named argument may give, which one declared in braces is not
     (FN-18, condition 1). So a call cannot give a function that has a
     parameter of such a name among those `Ks` stands for: with the name
     given a second time it rejects as EXPR-2 has it
     (`argument.duplicate`), and else the pack lacks the name
     (`argument.missing`). A pack declared for the function takes such a
     name (FN-18a, condition 5). GEN-57 proposes whose options count
     where a candidate is `final`.
  7. A cardinality of the pack or of `Ks`
     ([GEN-10c](generics-and-operators.md#rules)) is tested only where the
     names given are exactly those. So a call that leaves one out rejects
     by condition 3, and one that gives every name rejects with
     `pack.cardinality` where `Ks` has more or fewer names than the
     cardinality admits. A parameter that the function type writes itself is
     none of them.
  8. A named endpoint pack of a native value function,
     `kwargs: ...{endpoint<Ks>}` (FN-8a), that shares the type pack is held
     to conditions 1 to 7 too. `Ks` holds the payload types, and `Ks` and the
     pack have the order of the function given.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.pack_shared_with_function

  const fn first(a: i64, b: i64) -> bool => a < b

  const fn within(a: i64, b: i64 = 10) -> bool => a < b

  const fn compare(f: i64, b: i64) -> bool => f < b

  const fn relayed(callback: i64, b: i64) -> bool => callback < b

  const fn strict(exact: bool, b: i64) -> bool => exact

  const fn plain<...Ks>(f: const fn(...{Ks}) -> bool, kwargs: ...{Ks}) -> bool => f(...kwargs)

  const fn single(a: i64) -> bool => a > 0

  const fn two<...Ks>(f: const fn(...{Ks}) -> bool, kwargs: ...{Ks}{2}) -> bool => f(...kwargs)

  const fn order<...Ks>(f: const fn(...{Ks}) -> bool, kwargs: ...{Ks}) -> str {
      var out = ""
      for arg in arg_keys(Ks) { out += arg + " " }
      return out
  }

  operator sample<...Ks>(f: const fn(...{Ks}) -> bool, kwargs: ...{Ks}) -> bool

  impl const fn sample<const exact: bool = false, ...Ks>(
      callback: const fn(...{Ks}) -> bool, kwargs: ...{Ks},
  ) -> bool => exact || callback(...kwargs)

  operator described<...Fs, ...Ks>(f: const fn(...{Fs}) -> bool, kwargs: ...{Ks}) -> str

  impl const fn described<...Ks>(f: const fn(...{Ks}) -> bool, kwargs: ...{Ks}) -> str => "shared"

  const fn listed<K, ...Ks>(f: const fn(...{Ks}) -> bool, kwargs: ...{Ks}) -> list<K>
      requires any T in types(Ks) { T == K } => []

  const fn mixed(a: i64, b: str) -> bool => a > 0

  const fn from_one<...Ks>(f: const fn(a: i64, ...{Ks}) -> bool, kwargs: ...{Ks}{1}) -> bool =>
      f(1, ...kwargs)

  const fn other_names() -> bool {
      # expect-error(name, "argument.unknown")
      return sample(first, size: 1, side: 2)
  }

  const fn one_other() -> bool {
      # expect-error(name, "argument.unknown")
      return sample(first, size: 1, b: 2)
  }

  const fn one_missing() -> bool {
      # expect-error(type, "argument.missing")
      return sample(first, a: 1)
  }

  const fn plain_other() -> bool {
      # expect-error(name, "argument.unknown")
      return plain(first, size: 1, b: 2)
  }

  const fn plain_missing() -> bool {
      # expect-error(type, "argument.missing")
      return plain(first, a: 1)
  }

  const fn two_missing() -> bool {
      # expect-error(type, "argument.missing")
      return two(first, a: 1)
  }

  const fn two_of_one() -> bool {
      # expect-error(type, "pack.cardinality")
      return two(single, a: 1)
  }

  const fn default_left_out() -> bool {
      # expect-error(type, "argument.missing")
      return sample(within, a: 1)
  }

  const fn fixed_by_type() -> bool {
      # expect-error(name, "argument.unknown")
      return from_one(first, a: 1, b: 2)
  }

  const fn name_taken() -> bool {
      # expect-error(type, "argument.missing")
      return sample(compare, b: 2)
  }

  const fn name_twice() -> bool {
      # expect-error(name, "argument.duplicate")
      return sample(compare, f: 1, b: 2)
  }

  const fn option_taken() -> bool {
      # expect-error(type, "argument.missing")
      return sample(strict, exact: true, b: 2)
  }

  const fn candidate_shares() -> str {
      # expect-error(operator, "operator.no_candidate")
      return described(first, size: 1, b: 2)
  }

  test pack_shared_with_function {
      assert sample(first, b: 2, a: 1)
      assert plain(first, b: 2, a: 1)
      assert two(first, b: 2, a: 1)
      assert order(first, b: 2, a: 1) == "a b "
      assert type(listed(mixed, b: "x", a: 1)) == type([1])
      assert sample(within, a: 1, b: 10)
      assert from_one(first, b: 2)
      assert sample(first, a: 2, b: 1, exact: true)
      assert sample(relayed, callback: 1, b: 2)
      assert described(first, b: 2, a: 1) == "shared"
  }
  ```

  `first` gives `Ks` the names `a` and `b`. In
  `sample(first, b: 2, a: 1)`, `2` is for `b` and `1` for `a`, so the
  call computes `1 < 2`. `other_names` and `one_other` each reject at
  `size`, the first name that `first` does not have, though `one_other`
  also gives no `a`. `one_missing` gives no `b` and rejects at
  `sample`. Each report lists `a` and `b`. `plain` accepts and rejects
  as `sample` does. `two_missing` gives no `b`. `two_of_one` gives every
  name that `single` has, one where the pack takes two (condition 7).
  `order` gives the names as `first` declares them (condition 1). In
  `listed` the first type of `Ks` binds K ([GEN-10b](generics-and-operators.md#rules)):
  it is the `i64` of `a`, which `mixed` declares first, though the call
  writes `b` first.
  `default_left_out` gives no `b`, though `within` has
  a default for it (condition 1). The function type of `from_one` writes
  `a` itself, so `Ks` has the one name `b`, which the cardinality admits,
  and `fixed_by_type` rejects at `a`. `compare` has a parameter `f`, the name of `sample`'s own first
  parameter: `name_taken` gives the pack no `f`, and in `name_twice` the
  `f: 1` is for `sample`'s `f`, which has `compare` already (condition 6).

  `exact` is an option of `sample`'s candidate: in
  `sample(first, a: 2, b: 1, exact: true)` it is no name of the pack, and
  the result is true though `2 < 1` is not. In `option_taken` it is the
  option again, so the pack lacks the `exact` of `strict`. `callback` is
  only the candidate's name for `f`, so `sample(relayed, callback: 1, b: 2)`
  gives it to the pack. `described` declares two type packs and its
  candidate one: the candidate is admitted where the names are those of
  `first`, and `candidate_shares` leaves none (GEN-5, condition 5).

  A pack declared for the function refuses an unknown name with the same
  code: `fits(scaled, rate: 1.0)`, in `unknown` of the module
  `examples.pack_for_function`, [FN-8b](#rules). Unlike this pack it also
  takes arguments by position and may leave out a parameter that has a
  default: `given(scaled, 1.0)` there. Conformance planned.

  Accepted illustration, bounded fragment, a named endpoint pack
  (condition 8). Conformance planned:

  ```hgl
  const fn mixed(a: i64, b: str) -> bool => a > 0

  native const fn borrowed<K, ...Ks>(
      f: const fn(...{Ks}) -> bool, kwargs: ...{endpoint<Ks>},
  ) -> list<K> requires any T in types(Ks) { T == K }

  fn borrows(n: i64, text: str) -> list<i64> {
      when modified(n) {
          let none = borrowed(mixed, b: text, a: n)
          return none
      }
  }
  ```

  `n` and `text` are temporal inputs of the node `borrows`, and its hook lends
  both (TIME-9e). `Ks` is `a: i64` and then `b: str`, as `mixed` declares
  them, so K is `i64`, though the call writes `b` first. The `let` writes no
  type, so the order alone decides K: in the order of the call it would be
  `str`, and the `return` would reject (`type.mismatch`).

  Codes, each with its primary location:

  - `pack.default`: the `=`.
  - `pack.const`: the `const`.
  - `pack.order`: the fixed parameter's name.
  - `pack.undeclared`: the name in the braces.
  - `pack.duplicate`: the second pack's parameter.
- **FN-9.** Capabilities belong to nodes: a node declares each with `inject`
  and uses it in its hooks, and a source in its body (SOURCE-1). An
  application injects `global_state`, which it uses only to set the run's
  store before its run statement (UNIT-14), and `run_config` (RUN-6), and no
  other. A graph injects `global_state` and no other, and uses it in wiring
  (FN-3): each call on it is evaluated once, before the run, in the order
  written, and is given no connection (`connection.as_constant`). That holds
  in a branch of a temporal `if` or `switch` and in a function given to
  core's mapping operators (CTRL-2, CTRL-7): the call is evaluated whether or
  not the branch is ever selected, and not again when a child starts. The
  store then holds what the application put there before its run statement
  and what earlier calls in wiring put (UNIT-14). A value that must be read
  as it is when a child starts is read by a node, in its `start` or in a
  handler. A value function injects none. What it needs of one is its
  argument: a value the node reads from it, `clock.evaluation_time`, or the
  capability itself, given to a parameter of its type (TIME-8). Constructed
  nodes own their own output and scheduler. A node that equal calls share
  (FN-3) has one `state` and one `cache`, runs `start` and `stop` once in its
  lifetime (TIME-5), and evaluates at most once a cycle (TIME-2). So two
  equal calls of a source read one stream, and a write that the node makes is
  made once, however many calls share it.
- **FN-10.** An arrow body consumes the complete expression up to its enclosing
  delimiter or significant newline. A comma at the surrounding argument/list
  level ends the body; a comma in a nested expression does not. Existing
  newline-continuation rules still apply. Operators and calls within that
  expression belong to the body. A bare anonymous function may stand as a
  whole argument for a parameter that takes a function (FN-17). It must be
  parenthesized to be called, indexed, followed by a member selection or
  used as an operand on either side of an operator. Parentheses settle
  where the body ends. They do not turn the function into a value (FN-17).
- **FN-11.** A lifted argument with a declared default does not require a valid
  input: bind the default when that input is invalid. Otherwise, an argument
  whose value contract admits null does not require a valid input: bind null
  when it is invalid. Every other input must satisfy ordinary `valid(input)`.
  A valid value, including a valid null, is supplied as published. A
  connection of `T?` or of a `result<T, error>` given to a parameter of
  T, a T that is not nullable, rejects (ERR-12, ERR-15), and a default
  makes neither fit: it stands for an invalid input, not for a published null or failure. A struct,
  a tuple, a fixed list or a window is supplied only where it is
  `all_valid` as well, whatever its default or null contract: one
  that is valid and not all valid binds no fallback, its default included,
  and the helper is not invoked. A window's value is not read before
  that (TYPE-11). So it is at every depth: while a child of the
  argument, or a child of a child however deep, is a struct, a tuple, a
  fixed list or a window that is valid and not all valid, the helper is
  not invoked, whether that child is optional or not. A child here is a
  field, a position, an element of an unsized list or an entry of a
  dictionary. Fallback changes admission/binding, not activation, and
  invents no input tick. GEN-21h, condition 4, says what a slice in
  brackets waits for.
- **FN-12.** Aggregate lifting passes the current ordinary aggregate value to
  one helper invocation, not separate elementwise invocations. The value is
  passed where it may be read whole (TIME-1). An unsized `list<T>` and a
  dictionary need `valid`; lifting adds no required size, and no element
  or entry need be valid. One that is valid and not all valid, a
  struct, a tuple, a fixed list or a window, holds the helper back
  (FN-11). A position of an unsized list that holds no
  value is passed as TIME-1's table reads it, NaN for an `f64`; where the
  element type has no value for it, the invocation fails
  (`value.unset_read`). A struct, a tuple, a fixed-size list and a window
  are passed where FN-11 supplies them, and an optional child that is
  not valid is passed as null. Unchanged
  inputs supply retained values; they need not publish together.
  The value passed is an ordinary value (TYPE-12): at any depth of the
  argument's type but inside the argument of a `delta`, an `atomic<S>`
  is passed as its S, and a `rolling_window<V, Max, Min>` as the
  `list<V>` of the values it holds, oldest first (TYPE-9, TYPE-11). So
  a connection of `dict<str, atomic<Order>>` is given to a value
  function that takes a `dict<str, Order>`, a
  `tuple<i64, atomic<Order>>` to one that takes a `tuple<i64, Order>`,
  a `Box<atomic<Order>>` to one that takes a
  `Box<Order>`, and a `dict<str, rolling_window<f64, 5>>` to one that
  takes a `dict<str, list<f64>>`. The argument of a `delta` is passed
  as it is written, since `delta<atomic<Order>>` and `delta<Order>` are
  two types: where a `struct Both<T>` has a field `change: delta<T>`
  beside its `value: T`, a `Both<atomic<Order>>` is no `Both<Order>`,
  and a value function that takes a `Both<Order>` does not take it
  (`type.mismatch`). An `atomic` inside is one child, valid or not, and
  is passed as any child is: an entry of a dictionary that is not valid
  is left out (TIME-1). A window inside holds the helper
  back while it is valid and not all valid (FN-11). This is the value
  the connection holds, which a hook reads and writes whole as the
  same type (TYPE-9), and no fit of one connection for another: a
  temporal parameter of `dict<str, Order>` does not take a connection
  of `dict<str, atomic<Order>>` (`type.mismatch`), and as connections
  the arguments of a type stay distinct (TYPE-3).
- **FN-13.** Each invocation observes a stable ordinary argument value or an
  admitted read-only view. Retained results must remain independent of later
  temporal changes. Lifting does not turn a borrowed view into an owned value
  or extend its permitted lifetime.
- **FN-14.** An anonymous function's scope is the scope around it plus its
  parameters (UNIT-12). From the functions and blocks around it, its body
  uses only parameters, generic parameters, `let` locals, and iteration
  bindings. Use of an enclosing `var`, `state`, `cache`, or injected
  capability rejects. A parameter marked `var` (FN-15) is a `var` here:
  its use rejects as a `var` local's does, since the place it names may
  change between where the function is written and where it is called.
  A `let` of it holds the value it has there, and is what the body uses.

  Codes, each with its primary location:

  - `name.captured`: an anonymous function that uses an enclosing `var`,
    `state`, `cache` or injected capability; the use.

- **FN-15.** A parameter marked `var` is a place that the function may change:
  a call gives it a place such as a `var`, and that place holds what the
  parameter held when the function returned. A value function, a `const fn` or
  a native one, may mark a parameter `var`:
  `const fn bump(var count: i64, by: i64)`. So may a value candidate of an
  operator (GEN-6).

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.var_parameters

  const fn bump(var count: i64, by: i64) { count += by }

  const fn counted() -> i64 {
      var total = 1
      let before = total
      bump(total, 4)
      return total * 10 + before
  }

  const fn by_key() -> i64 {
      var counts: dict<str, i64> = {"a": 1}
      bump(counts["a"], 2)
      return counts["a"]
  }

  const fn of_a_let() -> i64 {
      let total = 1
      # expect-error(name, "binding.immutable")
      bump(total, 4)
      return total
  }

  const fn of_a_literal() {
      # expect-error(type, "argument.place")
      bump(1, 4)
  }

  test var_parameters {
      assert counted() == 51
      assert by_key() == 3
  }
  ```

  `bump(total, 4)` leaves 5 in `total`. `before` was taken from the place
  earlier, and is still 1. A `let` is read-only, and a literal is no place.
  Conformance planned.

  1. The parameter's type is an ordinary value type or `endpoint<T>`, and no
     capability's (TIME-8), which no place holds (`parameter.var`).
  2. The parameter is always given: it has no default, and is not left out
     where its type is written `T?` (UNIT-8).
  3. A `var` parameter may be given on to a `var` parameter of a function the
     body calls.
  4. In the function the parameter is a `var`, whose first value is the
     place's once every argument of the call is evaluated (EXPR-2), an
     argument that changes the place included.

  FN-15a. **The place a call gives.** A call gives a `var` parameter a place,
  as the left of an assignment is (EXPR-3): a `var`, a `state`, or a `cache`,
  or a place inside one, that holds an ordinary value of the parameter's type.

  | Given | Outcome |
  | --- | --- |
  | An entry of a dictionary, `counts[key]`, for a key the dictionary has | It is a place |
  | The same for a key it has not, where the dictionary is an ordinary value | The call fails with `value.missing_key`. GEN-21 says what a place in a connection does |
  | A place reached through a `T?`, `o.x` for a `var o: P?` | It is a place as well, and the call fails with `value.null` where the `T?` holds null (GEN-20g) |
  | What is read-only: a `let`, a parameter that is not `var`, a constant, or an iteration binding | It rejects (`binding.immutable`) |
  | What is no place: a literal or what a call gives | It rejects (`argument.place`) |
  | A list of a fixed size, a `var pair: list<i64, 2>`, for a `var xs: list<i64>` | It rejects (`argument.place`), whatever the function does with it: the parameter's type is another, and could leave a list of another size there (EXPR-3). A parameter that is not `var` takes it (TYPE-10). A read-only one, a `let pair`, is the row of what is read-only: it rejects with `binding.immutable` alone |

  FN-25 proposes what a place that itself holds a `T?` or a `result` is.

  FN-15b. **What the call does.** The call assigns the place.

  1. The place is looked up once, when every argument is evaluated. The
     expressions it names, its indices and keys, are evaluated in written
     order with the call's other arguments (EXPR-2). An index outside its
     list, a key its dictionary has not and a `getitem_` candidate that fails
     each fail the call after every argument.
  2. What the parameter holds when the function returns is what the place is
     given, and a call with several gives each place its value in the order of
     the parameters.
  3. For a list, write back at the position resolved at that lookup, even if
     an earlier write changes the end from which a negative index counted
     (EXPR-7).
  4. A function that fails leaves the place holding what its parameter held
     when it failed: no change it had made is undone. Condition 5 has the
     exception.
  5. A place that a program's candidate reads, `track[0]` for a type that
     declares `getitem_`, is given as a temporary that the matching `setitem_`
     or `setattr_` writes back, and a call that fails writes none back
     (GEN-20).
  6. The call changes the place and no value: a value taken from the place
     before the call is as it was (TYPE-5).

  FN-15c. **Where such a call stands.** A function or a candidate that
  declares a `var` parameter is not lifted (FN-6).

  1. A call of it stands in a value function, in a runtime hook, in a source's
     statements (SOURCE-1), in a test's value code (TST-3), or in composition
     where the place holds an ordinary value.
  2. No argument of such a call is a connection (`connection.as_constant`). An
     assignment into a connection that no temporal candidate takes has the code
     `operator.no_candidate` instead (GEN-5b, GEN-21f).
  3. The function is no target of an `eval` (`eval.target`).

  FN-15d. **A `var` parameter of `endpoint<T>`.** It is an output. A native
  value function alone declares one, as it does any endpoint parameter (FN-1,
  TYPE-12).

  1. The parameter takes `out`, or a place in it, and the function may write
     it. A call that gives `out` or such a place stands in a `when`
     (`out.lifecycle`, TIME-7).
  2. An input given to it rejects, as what is read-only does
     (`binding.immutable`).
  3. An `endpoint<T>` parameter that is not `var` takes an input or `out` and
     writes neither (TIME-9).

  FN-15e. **Operators.** An operator may mark a parameter `var` where no
  candidate of it can take that parameter any other way.

  1. Every candidate then marks it (GEN-6), so the operator has value
     candidates alone, but for the temporal candidates GEN-21 gives `setitem_`
     and `setattr_`.
  2. One the operator leaves unmarked a value candidate may mark.
  3. The mark ranks no candidate (GEN-5b says which it excludes): a call of an
     operator is resolved as any other, and the candidate it resolves to says
     which of its arguments are places.

  FN-15f. **A temporal candidate of `setitem_` or `setattr_`.** A temporal
  `fn` and a temporal candidate declare no `var` parameter (`parameter.var`),
  but for a temporal candidate of `setitem_` or `setattr_` that is a graph,
  which marks the parameter its operator marks and no other (GEN-21).

  1. Such a candidate is the exception to where a call of FN-15c stands and to
     what it is given (GEN-21). Its call stands in composition, the place it
     is given is a graph's `var` or a place in one, a connection, and its
     other arguments may be connections.
  2. Its `var` parameter's type is the connection's, an `atomic<S>` among
     them.
  3. In its body the parameter is a graph's `var` (EXPR-4), and the connection
     it denotes where the body ends is what the place is rebound to; GEN-21
     says what a `return` gives.
  4. Such a candidate is a graph, no native one unless it is core's, and no
     node (`parameter.var`).

  Codes, each with its primary location:

  - `argument.place`: a `var` parameter given what is no place: a literal,
    what a call gives, a slice (EXPR-35), or any other expression that nothing
    assigns, an index or a member read of one among them, `make_track()[0]`;
    the argument. An index or a member read whose root is one EXPR-3 admits, a
    `var` or a `state`, and that reads nothing GEN-20's table has read-only,
    is a place, whichever candidate reads it: one of a type that declares the
    read and not the write is `operator.no_candidate` (GEN-20). One read
    through a `T?` is a place too (GEN-20g). One whose root is read-only,
    `row[0]` of a `let`, or that reads what the table has read-only, a delta's
    property, is `binding.immutable`. A list of a fixed size given to a `var`
    parameter of type `list<T>` has this code too (FN-15a), but a read-only
    one, which is `binding.immutable`; the argument. Given to a parameter that
    is not `var` it is admitted.

- **FN-16.** A node (FN-2, NATIVE-3) may mark a temporal parameter `ref`,
  `ref low: f64`, and its result, `-> ref f64`. The mark stands for an
  endpoint and not for what it holds: the parameter names the endpoint of the
  connection given, and the result designates one (TIME-10).

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.ref_marks

  fn chosen(high: bool, ref low_price: f64, ref high_price: f64) -> ref f64 {
      when modified(high) {
          if high { return high_price }
          let held = low_price
          return held
      }
  }

  fn plain(high: bool, low_price: f64, high_price: f64) -> f64 =>
      chosen(high, low_price, high_price)

  fn read(ref price: f64) -> f64 {
      when {
          # expect-error(phase, "ref.read")
          return price + 1.0
      }
  }

  # expect-error(function-kind, "ref.position")
  const fn of_a_value(ref price: f64) -> f64 => 0.0
  ```

  `chosen` is woken by `high` alone, and its readers then follow the endpoint
  it returned. `plain` is a graph: it gives `chosen` ordinary connections of
  `f64` and passes the reference on unmarked. `read` needs the value of a
  `ref` parameter, and `of_a_value` is no node. Conformance planned.

  1. The mark is a mode, as `var` is (FN-15), and no part of the type
     (TYPE-12): a caller and the type checker see the T after it. A connection
     of T is given to a `ref` parameter, and a `ref` result is a connection of
     T to whoever reads it.
  2. A graph that returns what a `ref` result gives passes the reference on,
     unmarked (FN-7), and so does the `.value` of a capture (ERR-7).
  3. The mark takes no part in selecting a candidate (GEN-5, GEN-12).
  4. A parameter that is not `ref` may be designated too, and a body may both
     read and designate it.

  FN-16a. **Where the mark may stand.** In each row that rejects the code is
  `ref.position`.

  | Mark on | Outcome |
  | --- | --- |
  | What a value function, a graph or an operator declares | It rejects. An operator gives the parameters every candidate takes, and a candidate that is a node marks its own |
  | A `signal` parameter | It rejects: a signal has no payload to designate (TYPE-12) |
  | A parameter or a result whose type is a `rolling_window`, `ref prices: rolling_window<f64, 5>` | It rejects |
  | The result of a function type, `fn(i64) -> ref i64` | It may stand there and asks nothing: a function fits the type by its T, whether its own result is marked or not (FN-17b, condition 6) |
  | The result of a `const fn(...)` type | It rejects where the type is written: the type takes a value function, which has no connection to designate |

  FN-16b. **A `ref` parameter is not read.** A `ref` parameter and its
  children, `xs[i]` and `quote.bid`, are endpoints, not values: the endpoint
  operations take them (TIME-9), `delta_value` aside, and a `return` to a
  `ref` result designates them.

  1. A read of the value or of the `delta_value` of one rejects when the
     program is compiled (`ref.read`, but in `start` the code that the table
     below has).
  2. A `let` that writes no type holds one and reads nothing, the whole
     parameter as a child of it (ERR-14): after `let chosen = low`,
     `return chosen` designates as `return low` does, and a use of `chosen`
     that requires a value is that read.
  3. `removed_value` (TYPE-11) of a window that is a child of a `ref` parameter
     or of `out` of a `ref` result, as a field of a struct given by `ref` is,
     rejects as `delta_value` does.

  Which code a read has depends on where it stands:

  | Where | The code of these reads |
  | --- | --- |
  | In a handler's condition, in its body or in `stop` | `ref.read` is the only one |
  | In `start`, a read of a `ref` parameter or a child of one | `input.lifecycle` alone (TIME-5) |
  | In `start`, a read of `out` or a place in it | `out.lifecycle` alone (TIME-7) |
  | Elsewhere | The rules for a read in that place apply to a `ref` parameter or to `out` of a `ref` result too (TIME-5, FN-20) |

  None of these reads is checked for admission (TIME-1, TIME-4, TIME-5) or for
  the place of the read (TYPE-11).

  FN-16c. **What a `return` designates.** A `return` to a `ref` result is
  given an expression that names an endpoint: a temporal input of the node,
  `ref` or not, or a child of one, `items[idx]`.

  1. No payload is read, so nothing needs admitting (TIME-1), and a child is
     an endpoint whether or not it is valid.
  2. A value that names no endpoint rejects there (`type.mismatch`).
  3. Returning a whole `ref` parameter samples its current designation when
     the `return` executes. If the input later designates another target, the
     result keeps the sampled designation until the node writes its result
     again.
  4. A `ref` parameter that holds no reference gives the result the empty
     designation. TIME-10a, condition 4, says what a reader then has.
  5. Readers follow the publications of the target sampled. TIME-10f says when
     the result wakes an active `ref` follower, and what the expiry of the
     endpoint designated does.
  6. Returning an ordinary input or a child path designates the logical
     endpoint named by the path. Readers follow a later rebinding of that
     endpoint without waking the node for it.

  FN-16d. **A path with an index.**

  1. Where the path indexes a list that grows, the index is kept as the
     `return` gave it and names a position of the list as it then is, as a
     graph's selection by a constant index does (GEN-21a, conditions 4 and 5):
     `return prices[-1]` designates the last position, and readers follow the
     new last position as the list grows or shrinks, without waking the node.
  2. An index read from an input is its value when the `return` runs: a later
     tick of that input moves nothing until the node returns again, where a
     graph follows an index that is a connection (GEN-21a, condition 3).
  3. An index the list does not reach gives the empty designation until the
     list reaches it (TIME-10).

  FN-16e. **`out` of a `ref` result.**

  1. A `ref` result designates one endpoint whole: an assignment to a part of
     its `out`, `out.bid = x` or `out[0] = x`, rejects (`binding.immutable`).
  2. `out = items[idx]` designates as `return items[idx]` does, and is
     rejected where the `return` would be.
  3. Otherwise `out` of a `ref` result is as a `ref` parameter is, but that it
     is the node's own result (TIME-9): the endpoint operations take it,
     `delta_value` and `modified` aside, and a read of its value rejects.
  4. In a `when` or in `stop`, `modified(out)` rejects as it does for any
     result (`out.tick_read`), and `delta_value(out)` with `ref.read`. The
     same holds for a place in it.

  Codes, each with its primary location:

  - `ref.position`: `ref` on a parameter or the result of what is no node, a
    value function, a graph or an operator, on a `signal` parameter (TYPE-12),
    or on a parameter or a result whose type is a `rolling_window`; the `ref`.
    On a configuration parameter it is `parameter.configuration` (FN-18).
  - `ref.read`: in a handler's condition, in its body or in `stop`, a read of
    the value or the `delta_value` of a `ref` parameter, of `out` of a `ref`
    result or of a place in either, or of `removed_value` of a window in
    either; in an `expect` condition, a read of the value of a `ref` parameter
    or of a child of one (FN-20); the read. In a handler or in `stop`,
    `modified` of `out` of a `ref` result or of a place in it is
    `out.tick_read` (TIME-9).

- **FN-17.** A parameter may take a function, so that a declaration
  calls or composes what its caller chooses. The function is fixed
  where the call is compiled, and is no value.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.function_parameters

  const fn apply(f: const fn(i64) -> i64, x: i64) -> i64 => f(x)

  const fn add_one(x: i64) -> i64 => x + 1

  fn smoothed(price: f64) -> f64 {
      state last: f64 = 0.0
      when {
          last = (last + price) / 2.0
          return last
      }
  }

  fn twice(f: fn(f64) -> f64, value: f64) -> f64 => f(f(value))

  fn calmer(price: f64) -> f64 => twice(smoothed, price)

  fn child(x: i64) -> i64 => x
  fn configured(const n: i64) -> i64 => n

  fn graph_body() -> i64 => (fn(x: i64) -> i64 => child(x))(7)

  # expect-error(phase, "connection.as_constant")
  fn graph_arg() -> i64 => configured((fn(x: i64) -> i64 => x)(7))

  const fn computed(n: i64) -> i64 {
      let g = n
      # expect-error(type, "function.argument")
      return apply(g, 2)
  }

  const fn held() -> i64 {
      # expect-error(type, "function.value")
      let g = add_one
      return 1
  }

  const fn held_anonymous() -> i64 {
      # expect-error(type, "function.value")
      let g = fn(z: i64) -> i64 => z
      return 1
  }

  const fn held_operator() -> i64 {
      # expect-error(type, "function.value")
      let h = convert
      return 1
  }

  # expect-error(type, "pack.function_type")
  const fn positional<...Ts>(f: const fn(...Ts) -> i64) -> i64 => 1

  test function_parameters {
      assert add_one(2) == 3
      assert apply(add_one, 2) == 3
      assert apply(fn(x) => x + 2, 3) == 5
      assert (fn(x) => x + 1)(7) == 8
      assert eval calmer(price: [4.0, 8.0]) == [1.0, 3.0]
  }
  ```

  `apply` takes a value function of one `i64`: `add_one`, or an
  anonymous function, whose `x` is an `i64` from the parameter's type.
  `twice` takes a function composed in a graph: `calmer` composes two
  nodes of `smoothed`, each with its own state.

  In the test, `(fn(x) => x + 1)(7)` calls a `const fn` and returns 8.
  In `graph_body` and `graph_arg` each direct call composes a `fn` (FN-7).
  The argument `7` is wired as a constant. In `graph_body` the anonymous
  function can call `child` with that connection. In `graph_arg` its
  result is a connection, which `configured` cannot take for its `const`
  parameter (FN-3, `connection.as_constant`).

  In `held`, `held_anonymous` and `held_operator` the initializer gives
  the function or operator itself. All three reject at the initializer
  (`function.value`). In `computed`, `g` is a binding's value, and so
  no function known where the call is compiled (`function.argument`).

  1. Its type, a [function type](#terms), is written as a declaration's
     signature is: `f: fn(f64, f64) -> f64` takes a function of two
     `f64` that gives an `f64`, one composed where a graph is built,
     and `f: const fn(f64) -> f64` a value function.
  2. The argument is one of three: the name of a declared function, of
     a service or of a mesh, the last two with options after it where the
     caller writes them (SVC-3a, MESH-1); the name of an operator, whose
     candidate the function type's parameter types select (GEN-5); or an
     anonymous function, which takes its parameter and result types from
     the function type (FN-7), and its kind: its text says none.
  3. The function is known where the call is compiled.
  4. A function type is written only as a parameter's type, and the
     argument is none of a connection, a binding's value, or anything
     computed while the program runs (`function.argument`).
  5. The one pack a function type writes is a named pack, `fn(...{Ps})`
     (GEN-17): a positional pack there, `fn(...Ts)`, rejects
     (`pack.function_type`).
  6. What each kind takes is FN-17a's, and how the function given fits
     the type FN-17b's and FN-17c's. A generic function or an operator
     is given as FN-17d says, and a body uses the parameter as FN-17e
     says.
  7. An anonymous function, like the name of a declared function or of an
     operator, must be called or given to a parameter that takes a
     function. A name with generic arguments and no call
     (`function_reference`, FN-17d) may stand only as such an argument. Any
     other use, including a local's initializer with or without a type,
     rejects with `function.value` at the name or the anonymous function.

  FN-17a. **The kind: `fn` or `const fn`.** A `fn(...)` takes what a
  graph composes, and a `const fn(...)` what computes a value. The kind
  decides how the function given is taken.

  1. An anonymous function given where `fn(...)` is expected has a body
     that is composed where the graph is built, as a graph's is, and may
     call a temporal function. A node-only construct (FN-2) rejects there
     (`node.in_composition`), a `yield` with its own code (SOURCE-1). The
     function injects `global_state` and no other capability, as a graph
     does (FN-9).
  2. Given where `const fn(...)` is expected its body is value code,
     and such a call rejects there (`call.role`).
  3. A value function given where `fn(...)` is expected is
     [lifted](#terms) there (FN-6).
  4. A temporal function given where `const fn(...)` is expected rejects
     (`type.mismatch`).

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.function_kinds

  const fn apply(f: const fn(f64) -> f64, x: f64) -> f64 => f(x)

  const fn double(x: f64) -> f64 => x + x

  fn smoothed(price: f64) -> f64 {
      state last: f64 = 0.0
      when {
          last = (last + price) / 2.0
          return last
      }
  }

  fn twice(f: fn(f64) -> f64, value: f64) -> f64 => f(f(value))

  fn doubled(price: f64) -> f64 => twice(double, price)

  fn steadier(price: f64) -> f64 => twice(fn(p) => smoothed(p) * 0.5, price)

  const fn temporal() -> f64 {
      # expect-error(type, "type.mismatch")
      return apply(smoothed, 2.0)
  }

  const fn calls_temporal() -> f64 {
      # expect-error(function-kind, "call.role")
      return apply(fn(x) => smoothed(x), 1.5)
  }

  test function_kinds {
      assert eval doubled(price: [1.0, 2.0]) == [4.0, 8.0]
      assert eval steadier(price: [4.0, 8.0]) == [0.25, 0.75]
  }
  ```

  `doubled` lifts the value function `double` twice (FN-6). In
  `steadier` the anonymous function is given where `fn(f64) -> f64` is
  expected, so its body is composed as a graph's is: each of the two
  calls of it composes a node of `smoothed` and the halving of what
  that publishes. `apply` expects a value function. `smoothed` is a
  temporal one, and the anonymous function given to `apply` has a body
  of value code that calls it.

  FN-17b. **The template: parameter types and names.** A function type
  is a [template](#terms) of the signature it takes. The function given
  has its parameter types, and its parameter names where it writes
  them.

  1. The function given has the function type's parameter types, in
     order, and its result type. A value function lifted there
     (FN-17a, condition 3) has each parameter's type as lifting passes
     it (FN-12): a `const fn(book: dict<str, Order>) -> i64` fits
     `fn(dict<str, atomic<Order>>) -> i64`.
  2. Where it writes a parameter's name,
     `fn(key: str, value: f64) -> f64`, the function given has a
     parameter of that name at that position; where it writes none,
     `fn(str, f64) -> f64`, the function's own names are free.
  3. A function that does not fit the template rejects as a value of
     another type does (`type.mismatch`).
  4. The parameters a named pack stands for (GEN-17) are taken as they
     are, marks included, and a pack declared for the function gives
     each its argument as a call of the function does (FN-8).
  5. Whether a parameter the function given marks `var`, `const` or
     `ref` fits one the function type itself writes is a proposal
     (FN-21).
  6. A `ref` on a result is a mode and no part of the type (FN-16), so
     it takes no part in the fit: a node whose result is `-> ref i64`
     fits `fn(i64) -> i64`, and a function whose result is plain fits
     `fn(i64) -> ref i64`. The mark on a function type's result asks
     nothing of the function given.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.function_template

  const fn apply(f: const fn(i64) -> i64, x: i64) -> i64 => f(x)

  const fn at_price(f: const fn(price: i64) -> i64, x: i64) -> i64 => f(x)

  const fn add_one(x: i64) -> i64 => x + 1

  const fn priced(price: i64) -> i64 => price * 2

  const fn halved(x: f64) -> f64 => x / 2.0

  const fn other_name() -> i64 {
      # expect-error(type, "type.mismatch")
      return at_price(add_one, 2)
  }

  const fn other_type() -> i64 {
      # expect-error(type, "type.mismatch")
      return apply(halved, 2)
  }

  const fn other_result() -> i64 {
      # expect-error(type, "type.mismatch")
      return apply(fn(x) => "a", 2)
  }

  test function_template {
      assert apply(add_one, 2) == 3
      assert apply(priced, 2) == 4
      assert at_price(priced, 2) == 4
  }
  ```

  `apply`'s type writes no name, so `add_one` and `priced` both fit
  it. `at_price`'s is a tighter template: it takes a function whose
  parameter is named `price`, which `priced` is and `add_one`, naming
  its parameter `x`, is not. `halved` takes an `f64` where the template
  has an `i64`, and the anonymous function gives a `str` where it has
  an `i64`.

  FN-17c. **The result.** A function type says whether the function it
  takes gives a result, and of what type.

  1. A function type that writes no result, `fn(i64)`, takes a function
     that gives none, and only such a one: one that gives a result does
     not fit it (`type.mismatch`).
  2. One whose result is a type parameter that admits none (GEN-1),
     `fn(i64) -> R`, also takes a function that gives none, and binds R
     to none; where R needs a type, a function that gives none does not
     fit (`type.mismatch`).
  3. Where the function type's result is a type parameter nothing else
     has resolved, an anonymous function that writes no result gives
     what its body gives: the type of its value, `fn(x) => x + 1`, or
     none where the body gives no value, `fn(x) => record(x)` for a
     `record` that gives none.
  4. Among an operator's candidates what its body gives selects (GEN-5,
     R5).
  5. Several `return`s of an anonymous function that writes no result
     give the one type their values have, as the two branches of an
     `if` do (CTRL-10): a `return null` beside a `return` of a T makes
     it `T?`, and values of two types reject (`type.mismatch`). A body
     that returns a value on one path is held on every path as a
     function of its kind that declares a result is (FN-7): one that
     can reach its end with no value rejects (`return.missing`), and in
     value code so does a `return` with no value (`type.mismatch`).
  6. A part of its body's value that has no type rejects where it is
     written, as it does in any place that expects no type: a `null`
     (`null.context_type`, TYPE-14), a sequence whose entries give none
     (`sequence.context_type`, EXPR-9), and a call that leaves a
     generic parameter unresolved (`generic.unresolved`, GEN-2). The
     call the function is given to reports nothing more. A nullable
     place changes none of this: it does not decide such a result
     (GEN-2c, condition 1).

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.function_results

  const fn add_one(x: i64) -> i64 => x + 1

  const fn record(x: i64) { }

  const fn each_of(f: const fn(i64), x: i64) -> i64 {
      f(x)
      return x
  }

  const fn visited<R>(f: const fn(i64) -> R, x: i64) -> i64 {
      f(x)
      return x
  }

  const fn mapped<R>(f: const fn(i64) -> R, x: i64) -> R => f(x)

  const fn listed<R>(f: const fn(i64) -> R, x: i64) -> list<R, 1> => [f(x)]

  const fn positive(x: i64) -> i64? => mapped(fn(v) {
      if v > 0 { return v }
      return null
  }, x)

  const fn gives_result() -> i64 {
      # expect-error(type, "type.mismatch")
      return each_of(add_one, 2)
  }

  const fn gives_none() -> list<i64, 1> {
      # expect-error(type, "type.mismatch")
      return listed(record, 2)
  }

  const fn no_type() -> i64? {
      # expect-error(type, "null.context_type")
      return mapped(fn(x) => null, 2)
  }

  test function_results {
      assert each_of(record, 2) == 2
      assert visited(record, 2) == 2
      assert visited(add_one, 2) == 2
      assert visited(fn(x) => record(x), 2) == 2
      assert mapped(fn(x) => x + 1, 2) == 3
      assert mapped(fn(x) => "a", 2) == "a"
      assert listed(add_one, 2) == [3]
      assert positive(2) == 2
      assert positive(-2) == null
  }
  ```

  `each_of`'s template writes no result, so it takes `record` and not
  `add_one`. `visited` and `mapped` write `R` as a result alone, so it
  admits none (GEN-1b): `visited` takes `record`, binding `R` to none,
  and `add_one`, and an anonymous function whose body gives none.
  `mapped`'s anonymous functions write no result: `R` is `i64` for
  `x + 1` and `str` for `"a"`. `listed` writes `list<R, 1>`, where `R`
  needs a type, so `record` does not fit it. `positive`'s anonymous
  function returns an `i64` on one path and `null` on the other, so `R`
  is `i64?`. In `no_type` the body's value is a `null` that nothing
  gives a type: the `i64?` place does not decide `R`, and the `null`
  rejects where it is written.

  FN-17d. **A generic function, or an operator, given.** A generic
  function or an operator is given with generic arguments written, or
  [bare](#terms), where the function type must decide them.

  1. A generic parameter of the function type binds from the function
     given, as it binds from any argument's type (GEN-2).
  2. A generic function is given with its generic arguments,
     `scale<f64>`, a name with its generic arguments and no call
     (`function_reference`), which is written only as such an argument,
     or bare, `scale`.
  3. Given bare, it takes them from the function type, where that
     type's parameter and result types, as the call's other arguments
     have resolved them, decide every one.
  4. Where they do not, nothing is guessed: the call rejects
     (`generic.unresolved`) and writes the arguments.
  5. An operator is given in both ways too. `convert<f64>` supplies the
     first of its generic parameters as a call does (GEN-8), the
     function type resolves the rest, and its candidate is selected
     among those that fit both (GEN-5).
  6. Where the function type takes its parameters as a pack (GEN-17),
     `f: const fn(...{Ps}) -> f64`, the types that select are those the
     call's other arguments give those parameters.
  7. Where they give none, nothing selects, whether the operator has
     one candidate or several: the call rejects (`generic.unresolved`).
  8. How the alternatives of a `requires` take part is a proposal
     (FN-22, FN-23).

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.function_generic

  const fn apply(f: const fn(i64) -> i64, x: i64) -> i64 => f(x)

  const fn apply_to<V>(f: const fn(V) -> V, x: V) -> V => f(x)

  const fn widened(f: const fn(i64) -> f64, x: i64) -> f64 => f(x)

  const fn anything<R, ...Ps>(f: const fn(...{Ps}) -> R) -> i64 => 1

  const fn inspect<...Ps>(f: const fn(...{Ps}) -> f64) -> i64 => 1

  const fn scale<T>(x: T) -> T requires T in {i64, f64} { return x + x }

  const fn undecided() -> i64 {
      # expect-error(type, "generic.unresolved")
      return anything(scale)
  }

  const fn unselected() -> i64 {
      # expect-error(type, "generic.unresolved")
      return inspect(convert)
  }

  test function_generic {
      assert apply(scale<i64>, 2) == 4
      assert apply(scale, 3) == 6
      assert apply_to(scale, 3.5) == 7.0
      assert widened(convert<f64>, 8) == 8.0
      assert anything(scale<i64>) == 1
  }
  ```

  Given bare to `apply`, `const fn(i64) -> i64` leaves `scale` only
  `i64` for its T. Given bare to `apply_to`, `3.5` makes V an `f64`, and so
  T. `convert<f64>` writes the type converted to, and the function
  type's `i64` resolves the other generic argument and selects the
  candidate. `anything`'s function type takes any signature and so
  decides nothing of `scale`'s T. `inspect`'s is a pack alone, with
  nothing to select a candidate of `convert` by.

  FN-17e. **The parameter in a body.** In the body the parameter stands
  for the function it was given. The body calls it or gives it on, and
  knows of it only what the function type writes.

  1. In the body the parameter is called as the function it was given,
     `f(a, b)`, and is given on to another parameter that takes a
     function; it is not read, stored, or returned (`function.value`):
     `let g = f` rejects.
  2. When a pack declared for a function (FN-8) supplies a whole
     function argument through selection to its matched parameter in
     that function's call, the selection passes on the function fixed
     at the call site. The receiving parameter must take that function
     under this rule.
  3. The call gives its arguments by position, or by a name the
     function type writes: the body knows the template and nothing of
     the function given, so a name the type does not write names no
     parameter (`argument.unknown`).

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.function_body

  const fn apply(f: const fn(i64) -> i64, x: i64) -> i64 => f(x)

  const fn again(f: const fn(i64) -> i64, x: i64) -> i64 => apply(f, apply(f, x))

  const fn named(f: const fn(x: i64) -> i64) -> i64 => f(x: 4)

  const fn swapped(f: const fn(left: i64, right: i64) -> i64) -> i64 => f(right: 1, left: 5)

  const fn add_one(x: i64) -> i64 => x + 1

  const fn less(left: i64, right: i64) -> i64 => left - right

  const fn unnamed(f: const fn(i64) -> i64) -> i64 {
      # expect-error(name, "argument.unknown")
      return f(4, x: 4)
  }

  const fn stored(f: const fn(i64) -> i64) -> i64 {
      # expect-error(type, "function.value")
      let g = f
      return 1
  }

  test function_body {
      assert again(add_one, 1) == 3
      assert named(add_one) == 5
      assert swapped(less) == 4
  }
  ```

  `again` gives `f` on to `apply`, twice. `named` and `swapped` call
  their parameter by the names its type writes. `unnamed`'s type writes
  no `x`, so `x: 4` names no parameter there, though `add_one` names
  its parameter so.

  Accepted illustration and deliberate rejection, bounded fragment
  (condition 2), with `apply` and `add_one` of the module:

  ```hgl
  const fn halved(x: f64) -> f64 => x / 2.0

  const fn picked<R, ...Ps, ...As>(g: const fn(...{Ps}) -> R, args: ...{As for g}) -> R {
      let given = {for arg in arg_keys(Ps): args[arg]}
      return g(...given)
  }
  ```

  `picked(apply, add_one, 2)` is 3: `add_one` is the argument for
  `apply`'s `f`, the selection `args["f"]` passes it on, and
  `g(...given)` gives it to `f`. `picked(apply, halved, 2)` rejects
  (`type.mismatch`): `halved` does not fit `f`'s template (FN-17b).

  Conformance, for this rule and its sub-rules: core's
  [rejected function parameters](https://github.com/hhenson/hgl_core/blob/main/tests/conformance/language/rejected/function_parameters.hgl)
  has a parameter stored (`function.value`) and a positional pack in a
  function type (`pack.function_type`). Core has further cases under
  this rule, and what it lacks is planned.

  Codes, each with its primary location:

  - `function.argument`: the argument.
  - `pack.function_type`: the pack.
  - `node.in_composition`: `state`, `cache`, `start`, `when`, `stop`, or an
    `inject` of any capability but `global_state`, in an anonymous function of
    kind `fn` (FN-7), or in an adaptor's body (SVC-10); the keyword.

- **FN-18.** A declaration may declare configuration parameters, in braces
  between its name and its parameters, where a call writes its configuration
  (EXPR-10): `const fn rounded{places: i64 = 2}(value: f64) -> f64`. They are
  the settings of a function, which a call gives by name and apart from its
  arguments.

  Accepted illustration, complete module:

  ```hgl
  module examples.settings

  const fn scaled{factor: i64, offset: i64 = 0}(value: i64) -> i64 =>
      value * factor + offset

  fn raised(value: i64) -> i64 => scaled{factor: 3, offset: 1}(value)

  test settings {
      assert scaled{factor: 2}(5) == 10
      assert eval raised(value: [1, 2]) == [4, 7]
  }
  ```

  The first call leaves `offset` to its default. In `raised` the two settings
  are bound when the graph is built, and `value` is the one input of the
  lifted call. Deliberate rejections: `scaled(5)`, which gives `factor`
  nothing (`argument.missing`), and `scaled{factor: 2}(5, offset: 1)`, a named
  argument in the parentheses (`argument.unknown`). Conformance planned.

  1. A configuration parameter is given only in a call's configuration, by its
     name, `rounded{places: 3}(x)`. No positional argument reaches it, and a
     named argument in the parentheses does not name it (`argument.unknown`).
  2. It is otherwise a parameter as any other: an ordinary value in a value
     function, a connection in a temporal one, or, marked `const`, what is
     fixed when the graph is built (FN-1), and is read in the body by its
     name.
  3. Where a graph calls a value function, its configuration parameter is
     bound when the graph is built and is no input of the lifted call: a
     connection given to it rejects (EXPR-14).
  4. One with a default may be left out of a call, with its braces where no
     other is given; one with none is given at every call (`argument.missing`).
  5. Configuration parameters stand in any order, one that may be omitted
     before one that may not (UNIT-8).

  FN-18a. **What may be a configuration parameter.**

  1. What a call's types, its `requires`, its selection of a candidate, or a
     pack's `without` read is a generic value parameter (GEN-6), known when
     the call is compiled; what only the body reads is a configuration
     parameter. Both are given in the braces.
  2. A native declaration declares them as any other does (NATIVE-1), and a
     candidate declares those of its operator (GEN-6).
  3. None is `ref`, `var`, a pack, or one that takes a function
     (`parameter.configuration`). A `ref` or a `var` on one is given that code
     and no other, in a node as in a value function: `ref.position` (FN-16) and
     `parameter.var` (FN-15) are the codes of a parameter in the parentheses.
  4. Its name is no other parameter's and no generic parameter's of the
     declaration.
  5. Where a declaration has a pack declared for a function (FN-8), every
     argument in the parentheses after that function is the function's own. So
     what the declaration itself takes by name is a configuration parameter or
     a generic value parameter (GEN-6), and no name of the function's can
     collide with one of the declaration's.
  6. A function that declares a configuration parameter with no default does
     not fit a function type (FN-17), since the type gives that parameter
     nothing.
  7. The `timeout` of a `request` and the options of an adaptor are
     configuration parameters that are fixed when the graph is built with
     `const` written or not, and are never connections (SVC-7, SVC-10).

  Codes, each with its primary location:

  - `parameter.var`: a `var` parameter that is no configuration parameter and
    is one of a temporal function or of a temporal candidate, or one whose
    type is a capability's (FN-15); the `var`. The one parameter that its
    operator marks is admitted in a graph that is a candidate of `setitem_` or
    `setattr_` and is no native one that a program declares (GEN-21).
  - `parameter.configuration`: a configuration parameter that is `ref`, `var`,
    a pack, or one that takes a function, in whatever declaration; the mark,
    the pack or the function type.

- **FN-19.** A [pack](#terms) is a value where the program is
  compiled: a pack parameter in its body, or one the body makes. A body
  reads an entry of one, makes one, and gives one to a call, so that a
  declaration passes on arguments it does not name.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.pack_values

  const fn scaled(price: f64, factor: f64) -> f64 => price * factor

  const fn passed_on<R, ...Ps, ...As>(f: const fn(...{Ps}) -> R, args: ...{As for f}) -> R
      requires each arg in arg_keys(As) { As[arg] == Ps[arg] }
  {
      let given = {for arg in arg_keys(Ps): args[arg]}
      return f(...given)
  }

  const fn price_of<R, ...Ps, ...As>(f: const fn(...{Ps}) -> R, args: ...{As for f}) -> f64 =>
      args["price"]

  const fn rate_of<R, ...Ps, ...As>(f: const fn(...{Ps}) -> R, args: ...{As for f}) -> f64 =>
      args["rate"]

  const fn no_rate() -> f64 {
      # expect-error(type, "pack.name")
      return rate_of(scaled, 2.0, 4.0)
  }

  const fn stored<...Fields>(named: ...{Fields}) -> i64 {
      # expect-error(type, "type.mismatch")
      var held = named
      return 1
  }

  test pack_values {
      assert passed_on(scaled, 2.0, 4.0) == 8.0
      assert passed_on(scaled, factor: 4.0, price: 2.5) == 10.0
      assert price_of(scaled, 2.0, 4.0) == 2.0
  }
  ```

  In `passed_on`, `given` has an entry for each parameter of `f`, and
  `f(...given)` gives each as the named argument of its name: the first
  call computes `scaled(price: 2.0, factor: 4.0)`. `args["price"]` is
  the `f64` under that key. The pack `rate_of` is given for `scaled`
  has no `rate`, so its instance rejects at the call. `stored` binds a
  pack with `var`.

  1. `args[arg]`, with `arg` a constant [key](#terms), a name or a
     position (GEN-17), is the entry under that key, of the type
     `As[arg]`; a key the pack has not rejects (`pack.name`). In a pack
     declared by position, a position below zero counts from the end
     (GEN-17a, condition 5), and one outside the pack rejects with the
     same code. The call says how many entries such a pack has, so a
     position is judged for each call. It rejects at the call written
     outside every such body, as an instance does (GEN-7p), also where
     the declaration has no generic parameter: at `latest()` in the
     module `examples.elements`,
     [EXPR-7](expressions-and-bindings.md#rules).
  2. A pack is bound with `let` and given to a call; nothing else holds
     one, and none is a connection's value.
  3. A pack is made as FN-19a says and given to a call as FN-19b says.
     FN-19c says what giving one on is in a node hook, and FN-19d what a
     slice of one is. FN-19e is the same loop where it gives a struct's
     fields.

  FN-19a. **A pack made by a loop.** A loop over keys makes a pack,
  with an entry for each key or, by an `if`, for some of them.

  1. A pack is made by a loop over keys:
     `{for arg in arg_keys(Ps): expr}` has an entry under each key, the
     value of the expression in that [pass](#terms), with that pass's
     type.
  2. Where the expression is an `if` on a constant (CTRL-16), or a
     chain of them by `else if`, a pass in which every condition is
     false and the last `if` has no `else` gives no entry: the pack has
     none under that key.
  3. Every condition of such a chain is a constant.

  Accepted illustration, complete module:

  ```hgl
  module examples.pack_made

  fn tagged<R, ...Ps, ...As, const key: str = "key">(
      f: fn(...{Ps}) -> R,
      args: ...{As for f without key},
  ) -> R {
      let given = {for arg in arg_keys(Ps):
          if arg == key { "fixed" } else if arg in arg_keys(As) { args[arg] }}
      return f(...given)
  }

  fn weighted(price: f64, weight: f64 = 1.0) -> f64 => price * weight

  fn labelled(key: str, price: f64) -> str => key

  fn two(price: f64) -> str => tagged(labelled, price)

  fn four(price: f64) -> f64 => tagged(weighted, price)

  test pack_made {
      assert eval two(price: [1.5]) == ["fixed"]
      assert eval four(price: [1.5]) == [1.5]
  }
  ```

  In `tagged`, the pass for `key` takes the first branch alone, a
  `str`, and reads no `args["key"]`, which the pack has not; the pass
  for `price` takes the second (CTRL-16), so `two` composes
  `labelled(key: "fixed", price: price)`. In `four`, `weight` is a
  parameter of `weighted` that the call leaves out, so the pack `args`
  has no such key: its pass takes no branch and gives no entry, and
  `weighted` takes its own default.

  FN-19b. **A pack given to a call.** `...` before a pack gives its
  entries to a call as arguments: those under names by name, and those
  under positions by position.

  1. A pack is given to a call with `...`, `f(...given)`, among
     whatever other arguments the call writes, as a type pack is among
     type arguments (GEN-10).
  2. Its entries are bound after those arguments: each under a name to
     the parameter of that name, and those under positions, in order,
     to the parameters nothing has yet given, from the first, the
     callee's positional pack taking what remains. Several packs given
     to one call are bound as one pack that holds the entries of each:
     every entry under a name first, whichever pack holds it, and then
     those under positions, in the order the packs are written.
  3. So an entry keeps the parameter the matching of FN-8 gave it
     (FN-8b).
  4. The call is then checked as any other (EXPR-2): an entry that
     names no parameter, a parameter given twice, and one left with
     nothing reject as they do there. In a generic body, what a
     `requires` of the callee asks of the entries is judged as of any
     other argument (GEN-7c).
  5. A struct's construction is such a call: `point(...fields)` gives
     each entry under a name to the field of that name, and an entry
     under a position rejects as a positional argument does there
     (TYPE-5).

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.pack_given

  struct Point {
      x: f64
      y: f64
  }

  const fn scaled(price: f64, factor: f64) -> f64 => price * factor

  const fn ratio(price: f64, lots: f64) -> f64 => price / lots

  const fn total(scale: f64, values: ...f64) -> f64 {
      var sum = 0.0
      for value in values { sum += value }
      return sum * scale
  }

  const fn passed_on<R, ...Ps, ...As>(f: const fn(...{Ps}) -> R, args: ...{As for f}) -> R
      requires each arg in arg_keys(As) { As[arg] == Ps[arg] }
  {
      let given = {for arg in arg_keys(Ps): args[arg]}
      return f(...given)
  }

  const fn tripled<...Fields>(named: ...{Fields}) -> f64 => scaled(...named, factor: 3.0)

  const fn doubled_sum<...Ts>(items: ...Ts) -> f64 => total(2.0, ...items)

  const fn both<...Ts, ...Fields>(items: ...Ts, named: ...{Fields}) -> f64 => ratio(...items, ...named)

  const fn made<...Fields>(fields: ...{Fields}) -> Point => Point(...fields)

  const fn placed<...Ts>(items: ...Ts) -> Point => Point(...items)

  const fn twice_given() -> f64 {
      # expect-error(name, "argument.duplicate")
      return tripled(price: 2.0, factor: 4.0)
  }

  const fn left_out() -> f64 {
      # expect-error(type, "argument.missing")
      return tripled()
  }

  const fn unknown() -> f64 {
      # expect-error(name, "argument.unknown")
      return tripled(price: 2.0, rate: 1.0)
  }

  const fn by_position() -> Point {
      # expect-error(type, "argument.unexpected")
      return placed(1.0, 2.0)
  }

  test pack_given {
      assert tripled(price: 2.0) == 6.0
      assert doubled_sum(1.0, 3.0) == 8.0
      assert doubled_sum() == 0.0
      assert passed_on(total, 2.0, 1.0, 3.0) == 8.0
      assert made(x: 1.0, y: 2.0) == Point(x: 1.0, y: 2.0)
      assert both(4.0, price: 8.0) == 2.0
  }
  ```

  `tripled` writes `factor` itself and its pack gives `price`. In
  `doubled_sum`, `2.0` is bound to `scale` first, and the entries at 0
  and 1 go to `total`'s pack. In
  `passed_on(total, 2.0, 1.0, 3.0)`, `2.0` is matched to `scale` and
  takes that name as its key, and `1.0` and `3.0` have the keys 0 and 1
  (FN-8c): `f(...given)` binds `scale` by its name, and then the
  entries at 0 and 1 to `total`'s pack, so the call computes
  `total(2.0, 1.0, 3.0)`. `made` gives `x` and `y` to the fields of
  those names. In `both(4.0, price: 8.0)` the two packs are bound as
  one: `price` takes the entry under its name first, though its pack is
  written second, and the entry at 0 then goes to `lots`, the first
  parameter nothing has given. The rejections, each at the call that makes the
  instance (GEN-7): `factor` given twice, `price` left with nothing,
  `rate` naming no parameter, and positions given to a struct.

  FN-19c. **A pack given on in a node hook.** In a node hook, a pack of
  temporal inputs given to an endpoint pack lends the inputs
  themselves, and reads none of them.

  1. In a node hook, spreading a temporal input pack into an endpoint
     pack gives each matched entry's endpoint (TIME-9), including an
     input that is invalid.
  2. This binding requires no payload read.
  3. An entry matched to an ordinary value parameter follows the hook's
     payload-read rules (FN-3, TIME-1).

  Accepted illustration: `count_inputs` of FN-8a's module. Its hook
  gives `...args` and `...kwargs` to the endpoint packs of
  `count_ready`, which so borrows `size` before it has published, and
  counts it as not valid.

  FN-19d. **A slice of a pack.** A pack declared by position has slices
  (EXPR-35), so that a declaration takes its first entries itself and
  passes on the rest.

  1. `xs[a:b:c]` of a pack declared by position, `xs: ...T` or
     `xs: ...Ts`, or of a slice of one, is the pack of the entries that
     EXPR-35 takes, with their types, in the order of the walk. Their
     keys count from 0 again.
  2. It is a form of the language and no call of `slice` (GEN-19f), since
     a pack is no value of a type. `a`, `b` and `c` are compile-time
     constants, as a key is.
  3. It is bound with `let` or given to a call,
     `let rest = xs[1:]` and `f(...xs[1:])`, as any pack is (FN-19,
     condition 2).
  4. In a node hook it lends the inputs as the pack does, and reads none
     of them (FN-19c).
  5. Any other pack has no slice, whatever it holds: one declared with
     braces, `...{As for f}` among them, or one a loop makes. There
     `args[1:]` rejects (`type.mismatch`).

  Accepted illustration: `after_first` of the module `examples.slices`,
  [EXPR-35](expressions-and-bindings.md#rules). Given 1, 2 and 3 it
  calls `total(2, 3)`, and given nothing `total()`.

  FN-19e. **The same loop gives fields.** In a struct's body (TYPE-26b) and
  in a struct's value (TYPE-28) a loop over names is unrolled as the loop of
  FN-19a is, and its passes give fields in place of entries.

  1. It is written with a body in braces,
     `for name in field_names(R) { name: R[name] }`, and is over a list of
     names that is known where the program is compiled:
     - the fields' names of a struct, `field_names(R)`, a word that TYPE-29
       proposes;
     - the keys of a pack, `arg_keys(Ps)`, each of them a name: an entry
       under a position rejects;
     - a compile-time constant of `list<str>`: a literal, a constant or a
       generic value parameter.
  2. The loop's name is a constant `str` in each pass (CTRL-16).
  3. A pass may choose by an `if`, or a chain of them by `else if`. Every
     condition is a constant expression (CTRL-16): of the loop's name, generic
     value parameters, constants and literals, a `name in field_names(L)` or
     `key in arg_keys(Ps)`, or a test of a type, `R[name] is f64` (EXPR-34).
     The branch selected is the only one checked.
  4. A pass in which no branch is selected, or whose branch is empty, gives
     no field.
  5. It holds fields and such `if`s alone: no statement, no `...S` and no
     other loop.
  6. Where the list names a generic parameter, the passes are those of each
     application and instance. Where it names none, they are those of the
     declaration: what a pass gives under no condition is checked there, and
     so is a branch whose conditions name none. A branch that a condition
     naming a generic parameter selects is checked in each application and
     instance (GEN-7j, GEN-7t).

  Accepted illustration: `Pick` of the module `examples.picked_fields`, in
  [TYPE-26b](types-and-values.md#agreed-value-rules). Proposed
  illustrations, for the word `field_names` (TYPE-29): `Joined` of
  `examples.joined_rows` and `Without` and `Numbers` of
  `examples.chosen_fields`, there too.

  Conformance, for this rule and its sub-rules: core's
  [generic instances](https://github.com/hhenson/hgl_core/blob/main/tests/conformance/runtime/generic_instances.hgl)
  run a pack that a loop over keys makes and a call is given by name
  (FN-19a, FN-19b). Core has further cases under this rule, and what it
  lacks is planned.
- **FN-20.** A function or a candidate may state, after its signature and its
  `requires`, what it expects of a call:
  `expect places >= 0 raises "numeric.out_of_range"`, any number of lines.
  As the program runs, the first line whose condition is false raises an
  `error` of its code (ERR-5), which a value function that gives a
  `result<U, error>` gives as its `err` (FN-20b). Where a false condition is
  evaluated as the call is compiled, the call rejects with that code (FN-20d).

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.expected_calls

  const fn share(total: i64, parts: i64) -> i64
      expect parts > 0 raises "numeric.out_of_range"
  {
      return total // parts
  }

  fn shared(total: i64, parts: i64) -> i64 => share(total, parts)

  const fn of_none() -> i64 {
      # expect-error(constraint, "numeric.out_of_range")
      return share(10, 0)
  }

  test expected_calls {
      assert share(10, 2) == 5
      assert eval shared(total: [10], parts: [5]) == [2]
      assert raises("numeric.out_of_range") { eval shared(total: [10], parts: [0]) }
  }
  ```

  `share(10, 0)` rejects: the call gives a constant for the one parameter that
  the condition reads. In `shared` the value is known only as the program
  runs, and a `parts` of 0 fails the lifted node before the body of `share`
  divides. Conformance planned.

  1. The condition is a `bool` expression of the declaration's parameters, its
     configuration and its generic value parameters, of constants, and of
     calls of value functions and operators on them.
  2. The code is a string literal that is an accepted code of the module
     (`error_code.unknown`, ERR-16), and a line that names none is incomplete
     (`syntax.expected_token`).
  3. An `expect` takes no part in selection (GEN-5): it is checked of the call
     a candidate has been selected for, and never admits, excludes or ranks
     one.
  4. A declaration with no body, an operator's or a native one, takes no
     `expect`.
  5. `expect` is a contextual name (LEX-10): it begins a clause only here, and
     is an ordinary identifier everywhere else.

  FN-20a. **What a parameter is in a condition.** A parameter is its value
  there, in a node and a graph as in a value function: a temporal input is
  read as the argument of a lifted function is (FN-12), and is no endpoint.

  1. A `ref` parameter of a node is the exception: it has no value to read
     (FN-16), so a condition that reads one, or a child of one, rejects where
     it is declared (`ref.read`), whatever a call gives it.
  2. A condition is no hook, so an endpoint operation of core given a parameter
     there, `valid(floor)` or `delta_value(floor)`, rejects
     (`endpoint.argument`, TIME-9). One given a `ref` parameter does too:
     `delta_value(low)` of a `ref low` has that code in an `expect` condition,
     and `ref.read` in a `when` or in `stop`.

  FN-20b. **As the program runs.** The lines are then guards, checked in the
  order written, each when the table says. The first whose condition is false
  raises an `error` of its code, whose message is `expect` and the condition as
  written, and the lines after it are not evaluated. It is raised as the error
  of a `result<T, error>` given where its T is expected is (ERR-5).

  | Declaration | When its lines are checked |
  | --- | --- |
  | A value function | At each call, before its body, and so at each evaluation where it is lifted (FN-6) |
  | A graph | Where the graph is built. A condition there reads only what is fixed then (FN-1): a connection rejects (`connection.as_constant`) |
  | A node, a line that reads no input | Once, as the node starts, before the `start` hook's own statements |
  | A node, a line that reads an input | Each time the node evaluates, before its first `when` condition (TIME-3), with the values its inputs hold |

  1. What raising is, ERR-5 says for the place. A node fails, a graph's
     building or a hook's phase fails, and a value function has an execution
     failure (ERR-1).
  2. A value function that gives a `result<U, error>` gives the error as its
     own failure instead, an `err(...)` that is result data unless its caller
     raises it.
  3. One that gives a `result<U, E>` of another E takes no `expect`: the line
     rejects where it is declared (`result.propagation_type`), as a
     `result<T, error>` given where its T is expected rejects there.

  FN-20c. **A node's line that reads an input.**

  1. It is checked where every input it reads is valid, and `all_valid` where
     that is a struct, a tuple, a fixed list or a window (FN-12), and is
     passed over in an evaluation where one is not.
  2. Such a line is no handler: it subscribes to no input and wakes nothing.
  3. It is checked at every wake of the node, one at which no handler runs
     included. Node-wide validity counts the line with the handlers, by the
     inputs it reads (TIME-4). So an input that a handler requires and the line
     does not read does not hold the check back.

  FN-20d. **Where the call is compiled.** A condition is evaluated there, as a
  constant's expression is (UNIT-13), where a call by name or by symbol gives a
  compile-time constant (GEN-8) for every parameter that it reads, or leaves it
  to a default that is a value (UNIT-8).

  1. The first line, in the order written, whose condition is false there
     rejects the call with its own code, a source rejection of category
     `constraint`, whatever the function gives.
  2. The rejection is at the call (TST-13), and its report gives the condition
     as written and names the line of the declaration that states it, which
     tells two lines of one code apart.
  3. A condition whose evaluation fails there rejects nothing: the guard fails
     as the program runs (ERR-9).
  4. In a generic body the call is judged where its callee and those constants
     are known (GEN-7): where the body is declared, with no call of it needed,
     if the callee is fixed there and no constant the condition reads names a
     generic parameter (D1); and else in each instance, of the candidate the
     instance selects (I2) and of a constant that a generic parameter gives
     (I8).
  5. A call of a function that a parameter holds (FN-17) is checked as the
     program runs only.

  FN-20e. **A condition that has no value where the call is compiled.**

  1. A condition is evaluated there only where its value needs no provider,
     which checking does not load (NATIVE-7). A condition that calls a native
     value function or a native candidate of an operator (NATIVE-1), itself or
     through a function it calls, has no value there. The line is evaluated
     nowhere there and rejects nothing, whatever a provider would give, and is
     a guard as the program runs, as every line is.
  2. A native of core whose result core's specification fixes for its
     arguments, `>=` of two `i64` among them, is no such call.
  3. An optional temporal input that a call leaves out has no value there
     either: it is never valid. A `null` written for an input whose type is a
     `V?` of a V that is no ordinary value type, or for an optional `signal`
     input, leaves it out too (UNIT-8). A line that reads it is evaluated
     nowhere, and is passed over in every evaluation.
  4. A `null` given to an input of an ordinary `T?` is a constant (FN-3), and
     is checked.
- **FN-21.** Proposed: a parameter a function type writes (FN-17b) is
  a plain one, and the function given has a plain parameter there. One
  it marks `var`, `const`, or `ref` does not fit the template
  (`type.mismatch`): the body's call, `f(x)`, could not give it the
  place, the constant, or the designation its mark requires (FN-15,
  FN-1, FN-16). This is of a parameter the function type writes, and
  not of one a named pack stands for (FN-17b, condition 4).

  Proposed illustration, bounded fragment, with `apply` of FN-17: a
  function that marks its parameter does not fit a template that writes
  a plain one. With `const fn bump(var count: i64) -> i64`,
  `apply(bump, 2)` rejects (`type.mismatch`), since `apply`'s `f(x)`
  gives no place.
- **FN-22.** Proposed: where the declaration's `requires` gives
  alternatives for how an argument's type relates to its parameter's,
  GEN-34 selects the unique best alternatives compatible with the
  complete function type (FN-17d) and the types known across the call.
- **FN-23.** Proposed: a type from a less specific alternative (FN-22)
  may select a candidate or resolve a generic where a more specific
  alternative would contradict the known input or result types.
- **FN-24.** Proposed: for the comparison of functions in FN-3, two
  anonymous functions written separately are two functions, though their
  text is the same.
- **FN-25.** Proposed: a `var` parameter of T (FN-15) takes a place that
  holds an ordinary `T?`, as `bump(o)` for a `var o: i64?`.

  1. The parameter's first value is the T, read as ERR-12 has it. The
     call fails with `value.null` where the place holds null, and what the
     parameter holds when the function returns is written back.
  2. A compound assignment gives its place so too, `o += 1` (EXPR-18).
  3. So does an assignment into a part of a place whose type takes the
     syntax from a candidate, `track[0] = 1.0` for a `var track: Track?`:
     it selects among the candidates of `setitem_` or `setattr_` by GEN-5,
     as a read does among its own (GEN-19g), and one whose `var` is a
     `Track` is given the `Track`.
  4. Selection is GEN-5's and unchanged: a `T?` taken as its T is a read
     (GEN-5d), and the mark ranks no candidate (GEN-5b).
  5. A place that holds a T is none for a `var` parameter of `T?`, which
     could leave a null there (`argument.place`).
  6. A place that holds a `result` is none for a `var` parameter of its T
     or of the `T?` (`binding.immutable`), by a call, a compound
     assignment or condition 3's. A parameter of the `result` itself takes
     the place whole.

  Proposed illustration and deliberate rejections, complete module.
  Conformance planned:

  ```hgl
  module examples.nullable_place

  struct Track { points: list<f64> }

  impl const fn setitem_(var container: Track, key: i64, value: f64) {
      container.points[key] = value
  }

  const fn bump(var count: i64) {
      count = count + 1
  }

  const fn clear(var count: i64?) {
      count = null
  }

  const fn added(p: i64?) -> i64? {
      var o: i64? = p
      o += 1
      bump(o)
      return o
  }

  const fn bumped(p: i64?) -> i64? {
      var o: i64? = p
      bump(o)
      return o
  }

  const fn opened(track: Track?) -> Track? {
      var next: Track? = track
      next[0] = 1.0
      return next
  }

  const fn cleared() -> i64 {
      var n: i64 = 1
      # expect-error(type, "argument.place")
      clear(n)
      return n
  }

  const fn through_result(r: result<i64, error>) -> result<i64, error> {
      var n = r
      # expect-error(name, "binding.immutable")
      bump(n)
      # expect-error(name, "binding.immutable")
      clear(n)
      return n
  }

  const fn opened_result(track: result<Track, error>) -> result<Track, error> {
      var next = track
      # expect-error(name, "binding.immutable")
      next[0] = 1.0
      return next
  }

  test nullable_place {
      assert added(1) == 3
      assert raises("value.null") { let lost = added(null) }
      assert raises("value.null") { let lost = bumped(null) }
      assert opened(Track(points: [5.0])).points[0] == 1.0
      assert raises("value.null") { let lost = opened(null) }
  }
  ```

  `o += 1` and `bump(o)` each read the `i64` that `o` holds and write one
  back, and `o` is an `i64?` still. In `cleared`, `clear` could leave a
  null in `n`, an `i64`. In `through_result` neither `bump`, whose
  parameter is the T, nor `clear`, whose parameter is the `T?`, takes the
  place of a `result` (condition 6).

Accepted illustration, complete module, configuration parameters (FN-18):

```hgl
module examples.configuration_parameters

const fn rounded{places: i64 = 2}(value: f64) -> f64 {
    var scale = 1.0
    for step in [1, 2, 3, 4, 5, 6] {
        if step <= places { scale = scale * 10.0 }
    }
    return convert<f64>(convert<i64>(value * scale)) / scale
}

const fn two_places() -> f64 => rounded(3.14159)

const fn three_places() -> f64 => rounded{places: 3}(3.14159)

fn sampled{const every: duration}(value: f64) -> f64 {
    inject scheduler
    state last: f64 = 0.0
    start { schedule(scheduler, every) }
    when modified(value) { last = value }
    when scheduled() && valid([]) {
        schedule(scheduler, every)
        return last
    }
}

fn slow(price: f64) -> f64 => sampled{every: 1s}(price)
```

`two_places()` is 3.14, `places` taking its default, and
`three_places()` is 3.141. `sampled` has a `const` configuration
parameter with no default, fixed when the graph is built, so every call
gives it: `slow` samples `price` each second.
Deliberate rejections: `rounded(3.14159, 3)`, a second positional
argument that no parameter is left to take (`argument.unexpected`);
`rounded(3.14159, places: 3)`, a named argument that names no parameter
of the parentheses (`argument.unknown`); `sampled(price)`, which gives
`every` nothing (`argument.missing`); and
`const fn twice{places: i64}(places: i64) -> i64`, whose configuration
parameter takes the name of a parameter.
A `ref` or `var` mark on a configuration parameter is
`parameter.configuration` at the mark, whatever declares it:
`const fn sample{ref option: i64}() -> i64 => 0` rejects with it and
not with `ref.position`, which `const fn sample(ref option: i64) -> i64 => 0`
is given, and `fn held{var every: duration}(value: f64) -> f64 => value`
with it and not with `parameter.var`. Conformance planned.

Accepted illustration, complete module, ranges and loop forms (EXPR-16,
EXPR-17):

```hgl
module examples.loop_forms

const fn squares(n: i64) -> list<i64> => [for i in 0..<n: i * i]

const fn below(n: i64) -> i64 {
    var sum = 0
    for i in 0..<n { sum += i }
    return sum
}

const fn bounds_order() -> i64 {
    var order = 0
    var total = 0
    for i in ({
        order = order * 10 + 1
        1
    })..<({
        order = order * 10 + 2
        4
    }) {
        total += i
    }
    return order * 10 + total
}

const fn fixed_items() -> list<i64, 2> => [10, 20]

const fn doubled_dict(prices: dict<str, f64>) -> list<f64> =>
    [for key, price in prices: price * 2.0]

fn doubled(prices: list<f64, 3>) -> list<f64, 3> => [for i in 0..<3: prices[i] * 2.0]

fn shifted(offset: i64) -> list<i64, 2> => [for item in fixed_items(): item + offset]

fn shifted_unsized(const xs: list<i64>, offset: i64) -> list<i64> =>
    [for x in xs: x + offset]

fn first_fixed<N>(items: list<i64, N>) -> i64 => items[0]

fn ladder(offset: i64, const n: i64) -> list<i64> => [for i in 0..<n: offset + i]

fn raised(offset: i64) -> i64 {
    let n = 3
    var sum = offset
    for i in 0..<n { sum = sum + i }
    return sum
}
```

`squares(4)` is `[0, 1, 4, 9]`, `below(4)` is 6, and `bounds_order()`
is 126 (the start bound evaluates before the end bound, before the first
pass); `squares(0)` is the empty list (EXPR-16, EXPR-17).
`doubled_dict({"a": 1.0, "b": 2.0})` binds `key` and `price` for each
entry and returns a `list<f64>` of `2.0` and `4.0` in no promised order
(EXPR-17). `doubled` is
unrolled where the graph is built, three multiplications whose
connections are the entries of a `list<f64, 3>`. `shifted` iterates the
ordinary `list<i64, 2>` from `fixed_items()` before the first pass and
returns a connection of `list<i64, 2>` because `item + offset` is a
connection; with all-ordinary entries,
`[for item in fixed_items(): item * 2]` would be the ordinary list
`[20, 40]` (EXPR-17). `shifted_unsized` iterates a
`const list<i64>` whose count is known only when the graph is built, so
its connected result is `list<i64>` with no size (EXPR-17). The bound of
`ladder` is a `const` parameter and that of `raised` a local, each fixed
where the graph is built, so both loops are unrolled there (EXPR-16).
`eval ladder(offset: [1, 5], n: 3)` is `[[1, 2, 3], [5, 6, 7]]`, a
`list<i64>` with no size, and `eval raised(offset: [1])` is `[4]`.
Deliberate rejections:
`let r = 0..<3`, a range bound as a value (EXPR-16);
`for i, j in 0..<3 { }`, two names over a range (`type.mismatch`,
CTRL-12, EXPR-16);
`[for price in {"a": 1.0}: price]`, one name over a dictionary
(`type.mismatch`, EXPR-17, CTRL-12);
`first_fixed([for x in xs: x + offset])` for `const xs: list<i64>`,
where the connected loop gives `list<i64>` with no size when compiling
(`type.mismatch`, EXPR-17);
`first_fixed([for i in 0..<n: i + offset])` with `n` the local of
`raised`, which is no compile-time constant though a literal gives it its
value (`type.mismatch`, EXPR-16, EXPR-17); and, in a graph,
`[for i in 0..<n: prices[i]]` with `n` a connection, whose value is not
known where the graph is built (`connection.as_constant`, EXPR-16, FN-3).
Conformance planned.

Accepted declaration fragments, what a declaration expects of a call
(FN-20):

```hgl
const fn rounded{places: i64 = 2}(value: f64) -> f64
    expect places >= 0 raises "numeric.out_of_range"
    expect places <= 15 raises "numeric.out_of_range"
{
    return value
}

fn clipped(price: f64, floor: f64, const scale: f64 = 1.0) -> f64
    expect scale > 0.0 raises "numeric.out_of_range"
    expect floor >= 0.0 raises "order.floor"
    expect price >= 0.0 raises "order.price"
{
    when modified(price) {
        if price < floor { return floor * scale }
        return price * scale
    }
}

fn floored(price: f64, floor: f64?) -> f64
    expect floor != null raises "order.floor"
{
    when modified(price) && valid(price) { return price }
}

const fn stepped(step: i64) -> result<i64, error>
    expect step > 0 raises "numeric.out_of_range"
{
    return ok(step)
}

native const fn allowed(lot: i64) -> bool

const fn sized(lot: i64) -> i64
    expect lot > 0 raises "numeric.out_of_range"
    expect allowed(lot) raises "order.lot"
{
    return lot
}
```

The module of these declares
`errors { "order.floor", "order.price", "order.lot" }` (ERR-16).

| Call | Observation |
| --- | --- |
| `rounded{places: -1}(x)` | Rejects where it is compiled, with `numeric.out_of_range`: `places` is given a constant, and the first line is false |
| `rounded{places: 16}(x)` | Rejects where it is compiled, with the same code. The rejection is at the call, and its report gives `places <= 15` and names the line of `rounded` that states it, so the second line is told from the first |
| `rounded{places: n}(x)`, `n` a parameter of the function that calls it | Compiles. A call with `n` below 0 or above 15 fails with `numeric.out_of_range`, and the body is not run |
| `rounded{places: n}(x)` in a graph, `x` a connection | The lifted call is checked each time it is evaluated, and a false line fails its node |
| `clipped(price, floor, scale: 0.0)` | Rejects where it is compiled, with `numeric.out_of_range` |
| `clipped(price, -1.0)` | Rejects where it is compiled, with `order.floor`: the input is given a constant (FN-3) |
| `clipped(price, floor, scale: n)`, `n` a `const` parameter of the graph | The node fails as it starts where `n` is not above zero, before any tick |
| `clipped(price, floor)`, before `floor` has a value | The second line is passed over in each evaluation, and nothing fails where `price` is not below zero |
| `clipped(price, floor)`, `price` ticking -2.0 before `floor` has a value | The node fails with `order.price` in that evaluation. The third line reads `price` alone, so it is checked though the handler, which requires `floor` valid as well, does not run (TIME-4) |
| `clipped(price, floor)`, `floor` holding -1.0 at a tick of `price` | The node fails with `order.floor` in that evaluation, before its `when` is checked |
| `clipped(price, floor)`, `floor` ticking -1.0 in a cycle where `price` does not | Nothing fails in that cycle: no handler subscribes to `floor`, so the node is not woken. It fails at the next tick of `price` if `floor` still holds a value below zero |
| `floored(price)` | Compiles. `floor` is left out: it is never valid and no constant (UNIT-8), so the line is passed over in every evaluation and nothing fails |
| `floored(price, null)` | Rejects where it is compiled, with `order.floor`: the input is given the constant `null` |
| `let r = stepped(n)`, `n` a parameter that holds 0 | Nothing fails: `r` is an `err` whose error has the code `numeric.out_of_range`, and `is_err(r)` is true. `let s: i64 = stepped(n)` raises it where it is written (ERR-5) |
| `stepped(0)` | Rejects where it is compiled, with `numeric.out_of_range`, as a call of any other function does |
| `sized(0)` | Rejects where it is compiled, with `numeric.out_of_range`: the first line needs no provider |
| `sized(5)` | Compiles, whatever a provider's `allowed` gives: the second line is evaluated nowhere where the call is compiled (NATIVE-7). As the program runs the call fails with `order.lot` where `allowed(5)` is false |

In a generic body, `const fn bad<T>(x: T) -> f64 => rounded{places: -1}(1.0)`
rejects where `bad` is declared, with `numeric.out_of_range` and with no
call of `bad`: the call names no generic parameter (GEN-7, D1). In
`const fn tidy<const P: i64>(value: f64) -> f64 => rounded{places: P}(value)`
the call is judged in each instance: `tidy<2>(x)` compiles, and
`tidy<16>(x)` rejects at that call with `numeric.out_of_range` (I8).
Deliberate source rejections: `expect valid(floor) raises "order.floor"`
in `clipped`, an endpoint operation given a parameter of a condition
(`endpoint.argument`); `expect low >= 0.0 raises "order.floor"` in a
node whose parameter is `ref low: f64`, a read of a `ref` parameter
(`ref.read`), and `expect delta_value(low) >= 0.0 raises "order.floor"`
there, an endpoint operation in a condition too (`endpoint.argument`);
and an `expect` in
`const fn parse_step(places: i64, text: str) -> result<i64, str>`, whose
failure is no `error` (`result.propagation_type`). Conformance planned.

Accepted declaration fragment, a temporal input with a default (UNIT-8):

```hgl
fn scaled(value: f64, factor: f64 = 2.0) -> f64 => value * factor
```

`scaled(price)` wires `factor` as a constant 2.0. `scaled(price, rate)` wires
the connection `rate`. Deliberate source rejection under FN-16: a `const fn`
parameter marked `ref`, `const fn scale(ref value: f64) -> f64`. Executable
conformance is planned.

Accepted declaration fragment, an input that may be omitted (TYPE-14):

```hgl
fn sampled(value: f64, tick: signal?) -> f64 => value

fn omitted_tick(price: f64) -> f64 => sampled(price)
fn written_null_tick(price: f64) -> f64 => sampled(price, null)
```

`sampled(price)` omits `tick`. The call `sampled(price, null)` gives it
a written `null`. Both bind a never-valid `tick` input (UNIT-8).
Deliberate source rejections: a result of type `rolling_window<f64, 5>?`
(TYPE-14);
`tick: signal = 1`, a default a signal cannot take (TYPE-12). Executable
conformance is planned.

Accepted declaration fragments, a `const` parameter of a value function:

```hgl
native type Store
native const fn held(store: Store, const key: str) -> bool

const fn counted(store: Store) -> bool => held(store, "count")
const fn named(store: Store, const key: str) -> bool => held(store, key)
```

`counted` gives the key as a literal, and `named` its own `const` parameter,
which is fixed wherever `named` is called. Deliberate source rejection:
`const fn found(store: Store, key: str) -> bool => held(store, key)`, whose
`key` is a value of one call (`argument.constant`). Executable conformance is
planned.

Accepted illustration, complete module (FN-1).

```hgl
module examples.fixed_reads

struct Settings {
    pattern: str
    width: i64
}

const SETTINGS: Settings = Settings(pattern: "x", width: 3)
const WIDTH: i64 = 2
const fn take(const p: str) -> str => p
const fn pick(const n: i64) -> i64 => n
const fn width_of(const s: Settings) -> i64 => s.width
const fn double(x: i64) -> i64 => x * 2

const fn from_parameter(const settings: Settings) -> str => take(settings.pattern)
const fn from_pair(const pair: tuple<str, i64>) -> str => take(pair[0])
const fn from_constant() -> str => take(SETTINGS.pattern)
const fn from_nested(const pair: tuple<Settings, i64>) -> str => take(pair[0].pattern)
const fn from_call() -> i64 => pick(double(WIDTH))
const fn from_if() -> i64 => pick(if WIDTH > 0 { 1 } else { 2 })
const fn from_constructor() -> i64 => width_of(Settings(pattern: "y", width: 5))
const fn from_own(const n: i64) -> i64 => pick(double(n))
const fn from_share(const n: i64) -> i64 => pick(10 // n)

test fixed {
    assert from_constant() == "x"
    assert from_call() == 4
    assert from_if() == 1
    assert from_constructor() == 5
    assert from_own(3) == 6
    assert from_share(5) == 2
    assert raises("numeric.division_by_zero") { from_share(0) }
}
```

The first three calls to `take` receive the argument's `pattern` field,
the tuple's first entry, and `"x"` from `SETTINGS.pattern`, respectively.
In `from_nested`, `pair[0].pattern` reads the first tuple entry and then
its `pattern` field. `from_call`, `from_if` and `from_constructor` write
in place what a constant may hold: a call of a value function, an `if`
and a constructor, each on constants. `from_own` calls `double` on its
own `const` parameter, which is fixed wherever `from_own` is called.
`from_share` divides by its own `const` parameter, so the division is
made for each call as the function runs: `from_share(0)` is accepted and
fails there.
Adding either of the following declarations is a deliberate source
rejection. The index, and the argument of `double`, is a value of one
call, so the entry and the call are each refused as a constant argument
(`argument.constant`).

```hgl
const fn indexed(const items: list<str>, index: i64) -> str => take(items[index])
const fn from_value(x: i64) -> i64 => pick(double(x))
```

Conformance planned.

Accepted declaration fragments, a `var` parameter (FN-15):

```hgl
const fn bump(var count: i64, by: i64) {
    count += by
}

const fn set_first(var items: list<i64>, value: i64) {
    items[0] = value
}

const fn total(values: list<i64>) -> i64 {
    var sum: i64 = 0
    for value in values {
        bump(sum, value)
    }
    return sum
}

const fn kept() -> bool {
    var entries: list<i64> = [1, 2]
    let before = entries
    set_first(entries, 9)
    return before == [1, 2] && entries == [9, 2]
}

const fn fill(var rows: list<i64>, count: i64) {
    append(rows, 1)
    append(rows, 6 // count)
}

operator push<C, V>(values: C, item: V)

impl const fn push(var values: list<i64>, item: i64) {
    append(values, item)
}

impl const fn push(var values: dict<str, i64>, item: str) {
    values[item] = 1
}
```

`bump(sum, value)` assigns `sum`, the caller's `var`. In `kept`, the call
gives `entries` a new value, and `before`, which took the list first, is as
it was. For `var rows: list<i64> = []`, `fill(rows, 0)` fails at its second
`append`, where it divides by zero, and `rows` is then `[1]`: what the first
had added stays. `push` is an operator whose candidates each take a place: the
operator's declaration marks none, `push(entries, 3)` resolves by the types
of its arguments to the candidate for a list, and that candidate's mark makes
`entries` a place. For `var counts: dict<str, i64> = {"a": 1}`,
`bump(counts["a"], 2)` leaves `counts["a"]` 3, and `bump(counts["b"], 2)`
fails with `value.missing_key`, where `counts["b"] = 2` adds the key
(EXPR-3). Deliberate source rejections: `bump(1, 2)`, whose first
argument is no place (`argument.place`); `push([1], 2)`, the same once the
candidate is selected; `bump(fixed, 2)` for `let fixed = 0`
(`binding.immutable`); `fn ticking(var value: i64) -> i64`, a temporal
function (`parameter.var`); and, for
`const fn clear(var value: i64?) { value = null }`, the call `clear()`: a
`var` parameter is given though its type is nullable (`argument.missing`).
Executable conformance is planned.

Accepted declaration fragments, bounded (FN-15, EXPR-7), a place looked
up after every argument, with deliberate rejections in `fixed_size`:

```hgl
const fn grow(var xs: list<i64>, var elem: i64) {
    append(xs, 99)
    elem = 42
}

test position {
    var xs: list<i64> = [1, 2]
    grow(xs, xs[-1])
    assert xs == [1, 42, 99]
}

test fixed_size {
    var pair: list<i64, 2> = [1, 2]
    var last = 0
    # expect-error(type, "argument.place")
    grow(pair, last)
    let held: list<i64, 2> = [1, 2]
    # expect-error(name, "binding.immutable")
    grow(held, last)
}

const fn set_flag_with(var flag: bool, value: bool) {
    flag = value
}

test place_after_arguments {
    var seen = 0
    var short = [false]
    assert raises("value.index_out_of_range") {
        set_flag_with(short[5], {
            seen = 1
            true
        })
    }
    assert seen == 1
}
```

In `grow`, `-1` selects position 1 before the append. `pair` has a fixed
size, and is no place for `xs`, which may take any (FN-15a). `held` is
read-only, and that decides its code.
The index `5` is evaluated in its turn, and `short[5]` is looked up
once the second argument has run: the call fails there, and `seen` is
1. Conformance planned.

Accepted illustration, complete module (FN-3, FN-9, TIME-10).
Every constant of `tagged` and `labelled` counts even though each node
reads only `x`. In `digits` the order of the keys determines the last
two digits (FN-8, GEN-17).

```hgl
module examples.equal_calls

fn tagged(x: i64, const tag: i64, const group: i64 = 2) -> i64 {
    when { return x }
}

fn labelled(x: i64, const tag: list<f64>) -> i64 {
    when { return x }
}

fn pick(second: bool, a: i64, b: i64) -> ref i64 {
    when modified(second) {
        if second { return b }
        return a
    }
}

fn read(x: i64) -> i64 {
    when modified(x) { return x }
}

fn reuse(second: bool, x: i64) -> i64 {
    let a = tagged(x, 0)
    return read(pick(second, a, a))
}

fn same(second: bool, x: i64) -> i64 =>
    read(pick(second, tagged(x, 0), tagged(x, 0, 2)))

fn other(second: bool, x: i64) -> i64 =>
    read(pick(second, tagged(x, 0), tagged(x, 1)))

fn other_group(second: bool, x: i64) -> i64 =>
    read(pick(second, tagged(x, 0), tagged(x, 0, 3)))

fn lists(second: bool, x: i64) -> i64 =>
    read(pick(second, labelled(x, [0.0]), labelled(x, [0.0])))

fn digits<...Ks>{trigger: signal}(x: i64, items: ...{Ks}) -> i64 {
    when modified(trigger) {
        var n = x
        for k in arg_keys(Ks) {
            if k == "bid" { n = n * 10 + 1 } else { n = n * 10 + 2 }
        }
        return n
    }
}

fn reordered(second: bool, x: i64) -> i64 {
    let a = digits{trigger: x}(x, bid: x, ask: x)
    let b = digits{trigger: x}(x, ask: x, bid: x)
    return read(pick(second, a, b))
}

fn captured(second: bool, x: i64) -> i64 {
    let a = capture(tagged, x, 0)
    let b = capture(tagged, x, 0)
    return read(pick(second, a.value, b.value))
}

fn kept(second: bool, x: i64) -> i64 {
    let a = capture(tagged, x, 0)
    return read(pick(second, a.value, a.value))
}
```

Each graph takes `second: [false, true, _]` and `x: [7, _, 8]`.
In the second cycle `pick` returns `b`. Neither `a` nor `b` publishes.

| Graph | Result | What the reader sees in the second cycle |
| --- | --- | --- |
| `reuse` | `[7, _, 8]` | The same endpoint |
| `same` | `[7, _, 8]` | The same endpoint since the explicit group matches the default |
| `other` | `[7, 7, 8]` | A new endpoint because only the tag differs |
| `other_group` | `[7, 7, 8]` | A new endpoint because only the group differs |
| `lists` | `[7, _, 8]` | The same endpoint for two equal lists |
| `reordered` | `[712, 721, 821]` | The keys of the pack in the other order give a new endpoint |
| `captured` | `[7, 7, 8]` | The second capture has its own child |
| `kept` | `[7, _, 8]` | Two uses of one capture keep the same value connection |

If `tagged` also has `start { debug_print("started {}", tag) }`,
`same` writes one line and `other` writes two. Conformance planned.

Accepted illustration, complete module, one call taken in two forms
(FN-3, ERR-15):

```hgl
module examples.shared_result

fn quote(x: i64) -> result<i64, error> {
    when {
        debug_print("check {}", x)
        if x < 0 { return err(error(message: "negative price")) }
        return ok(x)
    }
}

fn read(r: result<i64, error>, p: i64?) -> i64 {
    when {
        if is_err(r) && p == null { return -1 }
        if is_ok(r) && p != null && r.value == p { return p }
        return -2
    }
}

fn direct(x: i64) -> i64 => read(quote(x), quote(x))

fn saved(x: i64) -> i64 {
    let r = quote(x)
    return read(r, r)
}

test shared_result {
    assert eval direct([5, -1]) == [5, -1]
    assert eval saved([5, -1]) == [5, -1]
}
```

Each eval prints `check 5` once and `check -1` once. In the second cycle
the one node gives its failure to `r` and a valid null to `p`.
Conformance planned.

Accepted illustration, complete module, a `ref` result (FN-16):

```hgl
module examples.routes

fn route<T>(idx: i64, items: list<T, 3>) -> ref T {
    when modified(idx) { return items[idx] }
}

fn follow(value: f64) -> f64 {
    when { return value }
}

fn routed(idx: i64, items: list<f64, 3>) -> f64 => follow(route(idx, items))
```

`when modified(idx)` selects `idx` alone, so `items` is passive: its ticks
do not wake `route`. `return items[idx]` reads no payload: it designates
the endpoint `items[idx]`, which needs no admission, and `items` is not
marked `ref`. A caller sees `route` take a `list<f64, 3>` and give an
`f64`. With `items[0]` and `items[1]` published, and `idx` publishing 1 and
then 2: while `idx` is 1, a tick of `items[1]` reaches `follow` and one of
`items[0]` does not; after the change to 2, `follow` is silent until
`items[2]` first publishes, and then publishes it. `route` is woken for none
of these ticks. Where what `items[1]` is bound to is re-bound upstream,
`follow` observes the new target, and `route` is not woken. With
`ref items: list<T, 3>`, `route` is accepted as well, and a read of `items`
in its body then rejects. Deliberate source rejections: `ref idx: i64` on
`routed`, a graph (FN-16); for
`fn first(items: list<f64, 3>) -> ref f64`, the body
`when all_valid(items) { return items[0] * 2.0 }`, a value where the `ref`
result takes an endpoint (`type.mismatch`); for
`fn firsts(items: list<f64, 3>) -> ref list<f64, 3>` with `inject out`,
the body `when all_valid(items) { out[0] = items[0] }`, a part of `out`
assigned; and `ref tick: signal` on a node's parameter, a signal, which
has no payload to designate (FN-16). Conformance is planned.

Accepted declaration fragments, bounded (FN-16), a position of a list
that grows:

```hgl
fn latest(poke: i64, prices: list<f64>) -> ref f64 {
    when modified(poke) { return prices[-1] }
}

fn at(idx: i64, prices: list<f64>) -> ref f64 {
    when modified(idx) { return prices[idx] }
}

fn picked(poke: i64, idx: i64, prices: list<f64>) -> ref f64 {
    when modified(poke) && valid(idx) { return prices[idx] }
}
```

| Node | Given | Publishes |
| --- | --- | --- |
| `latest` | `poke: [1, _, _]`, `prices: [[10.0], [10.0, 20.0], [10.0, 20.0, 30.0]]` | `[10.0, 20.0, 30.0]` |
| `latest` | `poke: [1, _]`, `prices: [[10.0, 20.0], [10.0]]` | `[20.0, 10.0]` |
| `at` | `idx: [-3, _]`, `prices: [[10.0, 20.0], [10.0, 20.0, 30.0]]` | `[_, 10.0]` |
| `at` | `idx: [2, _]`, `prices: [[10.0, 20.0], [10.0, 20.0, 30.0]]` | `[_, 30.0]` |
| `picked` | `poke: [1, _, _, 2]`, `idx: [0, 1, _, _]`, `prices: [[10.0, 20.0], _, [11.0, 21.0], _]` | `[10.0, _, 11.0, 21.0]` |

`latest` and `at` are woken in the first cycle alone. The index is kept
as the `return` gave it, and the position it names is that of the list
as it then is: `latest`'s result follows the last position as the list
grows and shrinks, and `at`'s designates nothing until the list reaches
its index. `picked` returns in the first cycle and the fourth. Its
index is the value of `idx` when the `return` runs, so the tick of
`idx` in the second cycle moves nothing: the result stays at position 0
and publishes 11.0 in the third, and designates position 1 from the
fourth. Conformance planned.

Accepted declaration fragments, bounded (FN-16, FN-17b), a `ref` result
and a function type:

```hgl
fn same(x: i64) -> ref i64 {
    when { return x }
}

fn copied(x: i64) -> i64 {
    when { return x }
}

fn applied(f: fn(i64) -> i64, x: i64) -> i64 => f(x)

fn designated(f: fn(i64) -> ref i64, x: i64) -> i64 => f(x)

fn by_ref(x: i64) -> i64 => applied(same, x)

fn by_value(x: i64) -> i64 => designated(copied, x)
```

The mark on a result is no part of the type, so `same` fits
`fn(i64) -> i64` and `copied` fits `fn(i64) -> ref i64`. Given
`x: [7, _, 8]`, `by_ref` and `by_value` each publish `[7, _, 8]`.
Deliberate source rejection:
`const fn cap(f: const fn(i64) -> ref i64, x: i64) -> i64 => f(x)`, a
mark on the result of a `const fn(...)` type, which takes a value
function (`ref.position`, FN-16). Conformance planned.

Accepted declaration fragments showing modifier and ordinary-name positions:

```hgl
const fn const(value: i64) -> i64 => value
const fn example() -> i64 => const(7)
```

The first `const` modifies each declaration; the declared name and call use
ordinary lookup. `example()` returns 7. Executable conformance is planned.

Accepted declaration fragments in value code (FN-7, FN-10, FN-14):

```hgl
const fn apply(f: const fn(i64) -> i64, x: i64) -> i64 => f(x)
const fn given() -> i64 => apply(fn(x) => x + 1, 7)
const fn called() -> i64 {
    let result_of_call = (fn(x) => x + 1)(7)
    return result_of_call
}
const fn shifted(n: i64) -> i64 => apply(fn(x) => x + n, 7)
```

In `given`, the arrow body of the argument ends at the comma. In `called`
it ends at the closing parenthesis. The local holds the result of the call.
Both functions return 8.

In `shifted`, the anonymous function reads the enclosing parameter `n`
(FN-14). The call `shifted(1)` returns 8.
Deliberate source rejections: an anonymous-function parameter named `n` takes
a name already in scope (UNIT-12); a body reading a `var` local of the
enclosing function uses a binding FN-14 excludes. Executable conformance is
planned.

Accepted declaration fragment and deliberate rejections, bounded (FN-7),
a `return` in a loop:

```hgl
const fn first_of(xs: list<i64>) -> i64 {
    for x in xs { return x }
    return 0
}
```

`first_of([])` returns 0: the last `return` ends the path on which the
loop runs no times. Without it the declaration rejects
(`return.missing`). So does
`const fn one() -> i64 { while true { return 1 } }`: the end is judged
from the body's form, and a loop may run no times whatever its
condition. Executable conformance is planned.

| Phase | A temporal argument denotes | Ordinary calls |
| --- | --- | --- |
| Composition | A typed connection | Describe graph work or lift a value helper |
| Runtime hook | A readable admitted payload plus endpoint metadata | Execute value helpers in the current node |
| Value function | Ordinary invocation data | Execute value helpers |
| Value code: a test outside an `eval` or a `run`, an application's statements (TST-3, UNIT-14) | None: no connection is bound there | Execute value helpers; a temporal call rejects |

Accepted eval illustration, complete module:

```hgl
module examples.functions

const fn scale(value: f64, factor: f64 = 2.0) -> f64 => value * factor
fn doubled(value: f64) -> f64 => scale(value)

test lifted_helper {
    assert eval doubled(value: [1.0, _, 3.0]) == [2.0, _, 6.0]
}
```

The function/lifting relationship is agreed (FN-6), and so is the eval
that asserts it (TST-5, TST-6). Deliberate rejection: a temporal call placed
inside `when`. Conformance is planned.

Accepted declaration fragments, a graph and what it admits of a connection
(FN-3), with `scaled` and `scale` above:

```hgl
fn priced(price: f64, const lots: i64) -> f64 {
    let doubled = scale(price)
    if price > 0.0 { scaled(doubled, 3.0) } else { 0.0 }
}
```

`price` is a connection: `scale(price)` lifts the value helper, `doubled`
names the lifted connection, and `price > 0.0` is a temporal condition.
`3.0` and the `0.0` of the other branch are ordinary values where a
connection is expected, each wired as a constant. `lots` is an ordinary
value. Deliberate source rejections: `switch lots { case price: ... }` and
`pair[price]` for a tuple `pair`, a connection where a constant is required
(`connection.as_constant`).

Accepted illustration of FN-3, complete module, nodes whose result nothing
uses:

```hgl
module examples.invoice

fn charge(x: i64) -> i64 {
    start { debug_print("open") }
    when {
        debug_print("charge {}", x)
        return 10 // x
    }
    stop { debug_print("close") }
}
fn receipt(amount: i64) {
    when { debug_print("paid {}", amount) }
}
fn bill(x: i64) -> i64 {
    receipt(x)
    return charge(x)
}

fn invoice(x: i64) -> i64 {
    let amount = charge(x)
    return x
}
fn invoice_kept(x: i64) -> i64 {
    null_sink(charge(x))
    return x
}
fn direct(x: i64) -> i64 {
    let ignored = bill(x)
    return x
}
fn arm(x: i64) -> i64 {
    let ignored = if x > 0 { bill(x) } else { x }
    return x
}
```

Each graph is the target of an `eval` of its own, with the prices of the
second column in successive cycles:

| Graph | Prices | Gives | Prints |
| --- | --- | --- | --- |
| `invoice` | 5, 0, 2 | 5, 0, 2 | Nothing. `charge` is wired out, so nothing divides by zero |
| `invoice_kept` | 5, 0, 2 | No output: the run fails at the second price, with `numeric.division_by_zero` (RUN-4, core's CRUN-6) | `open`, `charge 5`, `charge 0`, `close` |
| `direct` | 5, 0, 2 | 5, 0, 2 | `paid 5`, `paid 0`, `paid 2`. `bill` is called in place: its sink stays, and its `charge` is wired out |
| `arm` | 5, 2 | 5, 2 | `open`, then `paid 5` and `charge 5`, then `paid 2` and `charge 2`, then `close`. The sink keeps the `if` and its condition, and what the branch returns is used in it. The order of the two lines of a cycle is not said |

`charge(x)` as a statement in place of the `let` of `invoice` gives and
prints the same, and is warned of (`statement.no_effect`, ERR-10). With no
`receipt(x)` in `bill`, `arm` prints nothing: neither branch of its `if` then
holds a sink. Conformance planned.

Accepted FN-11 binding illustration using `scale` above, with temporal inputs
supplied for both parameters. Both endpoints start invalid; a dash denotes no
publication and does not invalidate a retained input:

| Cycle | Value publication | Factor publication | Arguments bound for the invocation |
| --- | --- | --- | --- |
| 0 | 1.0 | — | value 1.0, default factor 2.0; invalid factor does not block admission |
| 1 | — | 4.0 | retained value 1.0, published factor 4.0 |

The first invocation computes 2.0 and the second 4.0. Factor is a supplied
temporal argument, so its publication activates evaluation; it is not omitted
configuration. The ordinary all-required-inputs-valid rule would incorrectly
suppress cycle 0 here.

Accepted binding cases for a parameter whose admitted value contract permits
null, with a non-null default D of that contract when stated:

| Declaration contract | Input at an otherwise admitted notification | Bound argument |
| --- | --- | --- |
| Nullable, default D | Invalid | D |
| Nullable, default D | Valid null publication | null |
| Nullable, no default | Invalid | null |

An explicit declaration illustrating that nullable/default contract is:

```hgl
const fn nullable_echo(value: f64? = 2.0) -> f64? => value
```

Nullability uses TYPE-14's `T?` syntax. It is independent of the function-level
`const` marker. Core owns the [lifting observations](https://github.com/hhenson/hgl_core/blob/main/spec/value-function-lifting.md);
executable conformance is planned.

Accepted declaration fragments, bounded (FN-11), a child of a lifted
argument that is valid and not all valid:

```hgl
struct Quote {
    bid: f64
    ask: f64
}

struct Sided {
    bid: f64?
    ask: f64?
}

const fn spread_of(key: str, quote: Quote) -> f64 => quote.ask - quote.bid
const fn spread_pair(entry: tuple<str, Quote>) -> f64 =>
    entry[1].ask - entry[1].bid
const fn spread_a(quotes: dict<str, Quote>) -> f64 =>
    quotes["a"].ask - quotes["a"].bid
const fn bid_or(entry: tuple<str, Sided>) -> f64 {
    let bid = entry[1].bid
    if bid == null { return -1.0 }
    return bid
}

fn direct(key: str, quote: Quote) -> f64 => spread_of(key, quote)
fn paired(entry: tuple<str, Quote>) -> f64 => spread_pair(entry)
fn keyed(quotes: dict<str, Quote>) -> f64 => spread_a(quotes)
fn early(entry: tuple<str, Sided>) -> f64 => bid_or(entry)
```

Each row is an `eval` of one of them, a cell to a cycle:

| Program | Given | Publishes |
| --- | --- | --- |
| `direct` | `key: ["a"]`, `quote: [delta<Quote>(bid: 1.0), delta<Quote>(ask: 3.0)]` | `[_, 2.0]` |
| `paired` | `entry: [("a", delta<Quote>(bid: 1.0)), (null, delta<Quote>(ask: 3.0))]` | `[_, 2.0]` |
| `keyed` | `quotes`, a `delta<dict<str, Quote>>` a cycle, with `updated` in turn `{"a": delta<Quote>(bid: 1.0, ask: 3.0)}`, `{"a": delta<Quote>(ask: 5.0), "b": delta<Quote>(bid: 7.0)}` and `{"b": delta<Quote>(ask: 8.0)}` | `[2.0, _, 4.0]` |
| `early` | `entry: [("a", delta<Sided>(ask: 3.0)), (null, delta<Sided>(bid: 1.0))]` | `[-1.0, 1.0]` |

In its first cycle `direct` is given a `Quote` that is valid and not all
valid, and its helper is not invoked. So it is in `paired`, where that
`Quote` is the tuple's child: the tuple is all valid, its two positions
being valid (TIME-9), and its child is not. `keyed` is held back in its
second cycle by the entry `"b"`, which its helper never reads, and in
its third is given the dictionary as it then is, `"a"` with the `ask`
of the second. Both fields of `Sided` are optional, so one with either
field is all valid: `early` is invoked in its first cycle, with `bid`
null (FN-12). Conformance planned.

Accepted declaration fragments, bounded (FN-12, FN-17b, TYPE-9), an
`atomic` and a window inside the type of a lifted argument, and of a
value a hook reads and writes whole:

```hgl
struct Order {
    id: i64
    qty: i64
}

struct Box<T> {
    value: T
}

const fn qty_a(book: dict<str, Order>) -> i64 => book["a"].qty
const fn second(pair: tuple<i64, Order>) -> i64 => pair[1].qty
const fn boxed(box: Box<Order>) -> i64 => box.value.qty
const fn newest(recent: dict<str, list<f64>>) -> f64 => recent["a"][1]

fn first(book: dict<str, atomic<Order>>) -> i64 => qty_a(book)
fn in_pair(pair: tuple<i64, atomic<Order>>) -> i64 => second(pair)
fn in_box(box: Box<atomic<Order>>) -> i64 => boxed(box)
fn latest(recent: dict<str, rolling_window<f64, 2>>) -> f64 => newest(recent)

fn applied(f: fn(dict<str, atomic<Order>>) -> i64, book: dict<str, atomic<Order>>) -> i64 => f(book)
fn through(book: dict<str, atomic<Order>>) -> i64 => applied(qty_a, book)

fn kept(book: dict<str, atomic<Order>>) -> dict<str, atomic<Order>> {
    when {
        var held: dict<str, Order> = book
        return held
    }
}
```

Each row is an `eval` of one of them, a cell to a cycle:

| Program | Given | Publishes |
| --- | --- | --- |
| `first`, and `through` | `book`, a `delta<dict<str, atomic<Order>>>` a cycle, with `updated` in turn `{"a": Order(id: 1, qty: 5)}` and `{"b": Order(id: 2, qty: 7)}` | `[5, 5]` |
| `latest` | `recent`, a `delta<dict<str, rolling_window<f64, 2>>>` a cycle, with `updated` in turn `{"a": 1.0}`, `{"a": 2.0}` and `{"a": 3.0}` | `[_, 2.0, 3.0]` |

`qty_a` takes a `dict<str, Order>`, and `first` gives it a connection
of `dict<str, atomic<Order>>`: each entry is passed as its `Order`. So
it is for a tuple's position in `in_pair` and for the field of a
generic struct in `in_box`, whose `Box<atomic<Order>>` is passed as a
`Box<Order>`. `latest` passes each window as the list of what it holds:
in its first cycle the window at `"a"` is valid and not all valid, and
the helper is not invoked (FN-11). `through` gives `qty_a` where
`fn(dict<str, atomic<Order>>) -> i64` is expected, and it is lifted
there (FN-17b). In its hook `kept` reads `book` whole into a local
that writes `dict<str, Order>`, and returns that local to its result
of `dict<str, atomic<Order>>`: the value is one type, read or written
(TYPE-9). Deliberate rejections, each `type.mismatch`: for a temporal
`fn taken(book: dict<str, Order>) -> i64`, `taken(book)` with that
`book`, since no connection is given for another; and, for a
`struct Both<T>` with the fields `value: T` and `change: delta<T>`,
`both_qty(both)` with a `both: Both<atomic<Order>>` and a
`const fn both_qty(both: Both<Order>) -> i64`, since the argument of
a `delta` is passed as it is written. Conformance planned.

Accepted FN-12 aggregate illustration, with a temporal unsized list supplied
to this value helper:

```hgl
const fn count_items(values: list<f64>) -> i64 => len(values)
```

The fixture below exposes list membership independently of child payload
validity. The helper reads length only; it never reads an invalid child's
payload. Each admitted row invokes the helper once with the whole list.

| Cycle | Temporal list state | Ordinary valid | all_valid | Invocation / result |
| --- | --- | --- | --- | --- |
| 0 | Invalid parent | false | false | No invocation |
| 1 | Length 2; first child valid, second invalid | true | false | `count_items(list_value)` returns 2 |
| 2 | Second child publishes; length remains 2 | true | true | One invocation returns 2 again |
| 3 | A valid third child joins | true | true | One invocation returns 3 |

Cycle 1 distinguishes ordinary validity from an added full-validity gate;
cycles 2 and 3 distinguish repeated publication and an unsized shape. This
is not an elementwise call to `count_items` with individual floats.

Accepted FN-13 retention illustration, with complete valid list inputs:

```hgl
const fn keep_value(values: list<i64>) -> list<i64> => values
```

| Event | Current input | Independently retained result |
| --- | --- | --- |
| First admitted invocation | `[1, 2]` | R0 is `[1, 2]` |
| Later publication and invocation | `[1, 7]` | R1 is `[1, 7]`; R0 remains `[1, 2]` |

An implementation may use a stable read-only view during the invocation, but
retaining the ordinary result preserves an owning value's independent contents.
Deliberate lifetime rejection, a bounded provider-interface case: a provider
declares a view valid only until the current helper returns; attempting to
retain that same borrowed view beyond the call, without obtaining an owning
value, rejects under FN-13 during lifetime checking. Retaining an admitted
independent owning copy instead is accepted. No new view type or copy API is
implied. Core owns the [concrete observations](https://github.com/hhenson/hgl_core/blob/main/spec/value-function-lifting.md);
executable conformance is planned.

## Core boundary

Core supplies node admission, capabilities, output and source facilities.
Language classification determines which facilities a declaration requires.
Core owns the [lifting observations](https://github.com/hhenson/hgl_core/blob/main/spec/value-function-lifting.md).
