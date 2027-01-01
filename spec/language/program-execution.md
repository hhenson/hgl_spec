# Program execution

Status: RUN-1 to RUN-4 and RUN-6 are agreed. RUN-5 is reviewed. Tool-specific
configuration formats are outside this language contract.

## Grammar

```ebnf
run_statement = run_expression | eval_expression ;
run_expression = "run", [ operator_configuration ], run_target ;
run_target = ( IDENTIFIER | qualified_name ), [ generic_arguments ],
             call_suffix ;
```

`eval_expression` is in [tests and eval](tests-and-eval.md),
`operator_configuration` and `call_suffix` in
[expressions](expressions-and-bindings.md), and `generic_arguments` in
[generics](generics-and-operators.md). The target is a call of an entry in
an application (RUN-1), and of what TST-5 names in a test, and the
configuration, where one is written, the run's (RUN-6). A run statement
stands among the own statements of a test or of an application and in no
function body (RUN-3); as an expression,
`run_expression` is written among an integration test's own statements and
nowhere else (TST-17).

## Rules

- **RUN-1.** A module describes computations. An entry is a temporal function
  with no temporal parameters. A dispatch and a mesh each have one
  (GEN-39a, MESH-1), so neither is an entry. An application (UNIT-14) runs
  an entry: its run statement is `run call` or `eval call`, where the call
  is of an entry, written as any call is and giving the entry's const
  arguments. The statement gives no configuration: the run's is supplied
  to it (RUN-6). The run records the deltas of the entry's result, if any,
  as its output. Core's
  [execution contract](https://github.com/hhenson/hgl_core/blob/main/spec/execution.md)
  gives its type and what it holds (CRUN-8); in a test it is a trace
  (TST-16).

  Codes, each with its primary location:

  - `run.entry`: the call of an application's run statement that is of no
    entry; the call.

- **RUN-2.** Resolve and type-check the entry's arguments, the
  configuration, required interfaces, and selected native providers before
  starting the graph. The adaptor bound to each instance of a service or
  of a channel that the run calls is among them (SVC-11). What starts an application supplies its run's
  configuration (RUN-6), and may replace an argument of its entry with a
  constant checked against the type it replaces: what the application
  writes is the default. It does not change the word of the run statement.
  Missing/unknown configuration and incompatible providers fail admission.
- **RUN-3.** The word of a run statement is its mode: `eval` evaluates the
  call in simulation, and `run` runs it in real time, where it admits
  outside events. A run
  statement is written only among the own statements of a test or of an
  application: `eval` in either, `run` in an application and in an
  integration test (TST-17). No function body writes one, a helper a test
  declares included (TST-1): where a trace is consumed or discarded does
  not move where the eval that makes it is written, and a helper takes a
  trace an eval of the test made, a run's output beside it in an
  integration test (TST-16, TST-17), and creates none of its own.
  Written outside the own statements of a test or of an application, in a
  module, in an application before a declaration of it (UNIT-14), in a
  declaration expression such as a const initializer or a parameter or
  field default, or in a function body, a run statement rejects
  (`run.position`). Core's
  [execution contract](https://github.com/hhenson/hgl_core/blob/main/spec/execution.md)
  says what a run in each mode does: its bounds, what a start or an end
  left out means, and how a configuration gives its end, as an instant or
  as a length from its start, and a host's stop of a real-time run
  (CRUN-2); the earliest start and the smallest
  step between two cycles (CRUN-3); and when a cycle runs, in simulation
  (CRUN-4) and in real time (CRUN-5). A source file does not read the host
  clock to choose its own semantics.

  Codes, each with its primary location:

  - `run.position`: the word.

- **RUN-4.** Each run has independent runtime-owned state, captures,
  capabilities, store, and lifecycle. For each run, the configuration and
  bounds are checked, then the entry's `const` arguments, explicit and
  defaulted, are evaluated (CRUN-2, CRUN-3, CRUN-6), then wiring evaluates
  the entry's graph function whole (FN-3, FN-9). Wiring precedes the
  construction of the nodes, and there is no wiring while the run is
  under way. A failure in wiring ends the application at startup: the run
  has no cycle and no output, and no capture sees it (ERR-8). Construction
  makes the nodes that wiring laid out. Each time a child starts, for a branch,
  for a member or after a captured failure (ERR-8), it is made from that
  wiring and evaluates nothing of its graph function again (CTRL-2,
  CTRL-7). Start and stop follow the
  required graph order. A failure keeps its phase, construction, start,
  evaluation or stop, and one in wiring is reported as construction
  (CRUN-6). Normal teardown is required after failure. End-of-run is not
  an extra tick. An application and a test's eval are run under this one
  contract.
- **RUN-5.** Interpretation and native compilation must preserve the same
  observable traces, effects, failures, and cleanup. Optimizations cannot invent
  publications, erase required equal ticks, or change capability lifetimes.
  Where a rule leaves an order open, as between two nodes of one rank
  (TIME-2) or two members of one `map` (core's MAP-12), each order is
  right: two targets may differ in what depends on it, and so may two runs
  of one program.
  No particular generated code, cache, file format, or tool invocation is required.
- **RUN-6.** A run has one configuration, a value of core's `RunConfig`.
  The program does not make it. `RunConfig` is the type of the capability
  `run_config` (TIME-8): no expression constructs one, no `let` holds one
  that it built, and no function returns one. A run statement in a test
  gives its run's configuration as an operator is given its own (EXPR-10),
  in braces after the word: `eval{start: a, end: b} call`. Each entry
  names a field of the configuration, and its value is value code of that
  field's type; a field no entry names is left out. An entry that names no
  field is an argument that names no parameter (`argument.unknown`). An
  application's run statement gives none: what starts the application
  supplies its run's configuration, and the application gives the fields
  that leaves out their defaults, `inject run_config{length: 3s}`, written
  the same way, among the statements before its run statement (UNIT-14).
  A field neither gives is left out. `run_config` reads the configuration
  as supplied, what starts the application over those defaults, and not
  as the run resolves it: a start left out is null there. It is read in the
  statements that follow its `inject`, where no other capability is, but
  for the name of a pool that a `bind` gives to an option (UNIT-14,
  TST-17, TIME-13). An application
  injects `run_config`, and so does an integration test (TST-17), whose
  runs' configuration what runs the test supplies. A test that is no
  integration test does not, and neither does a function: one that needs a
  bound of the run takes it as a `const` argument. An `end` or a `length`
  that what starts an application gives replaces a default of either. In
  an integration test that injects `run_config`, an entry of a run
  statement's configuration is that statement's own value for its field,
  and a field the statement does not name is the injected configuration's.
  `inject run_config` where it has no place rejects (`inject.position`),
  and so do braces on an `inject` of any other capability
  (`inject.configuration`) and a configuration on an application's run
  statement (`run.configuration`).

  Codes, each with its primary location:

  - `run.configuration`: the brace.
  - `inject.position`: an `inject run_config` in a function, or in a test that
    is no integration test; the name `run_config`. In a `const fn` whose body
    is HGL, and in an anonymous function of kind `const fn`, it has this code
    and not `node.in_value_function` (FN-1). In a native const implementation
    it is `native.const_inject` (NATIVE-3).
  - `inject.configuration`: the brace.

Accepted illustration, a module and two applications over its entry:

```hgl
module examples.entry

export fn heartbeat(const every: duration = 1s) -> datetime {
    inject clock
    while {
        yield every: clock.evaluation_time
    }
}
```

```hgl
application examples.entry.backtest

use examples.entry::{heartbeat}

inject run_config{length: 3s}

eval heartbeat(every: 500ms)
```

```hgl
application examples.entry.live

use examples.entry::{heartbeat}

run heartbeat()
```

`backtest` evaluates the entry in simulation, and its output is the run's:
from the earliest start for three seconds, where what starts it gives no
bound of its own. `live` runs the same entry in real time, from the
present until its host stops it where it is given no bound (core's
CRUN-2). What starts
either may give `every` another value (RUN-2), and gives the run its
configuration (RUN-6). The timing of a `yield` remains
proposed. Each yield captures its payload before waiting, so its datetime
is the earlier evaluation time, not the future publication time. This
distinction is an observable source rule, not an implementation detail.
Conformance planned.

Accepted illustration, a module and an application that sets the run's store
before its run (UNIT-14):

```hgl
module examples.limited

export fn counted(const every: duration = 1s) -> i64 {
    inject global_state
    cache count: i64 = 0
    while count < get<i64>(global_state, "limit") {
        count += 1
        yield every: count
    }
}
```

```hgl
application examples.limited.three

use examples.limited::{counted}

inject run_config{start: @2026-01-05T09:30:00Z}
inject global_state
put(global_state, "limit", 3)
put(global_state, "opened", run_config.start)

eval counted()
```

The store holds `"limit"` when the graph is built, so `counted` reads 3 from
its first evaluation and the run's output is 1, 2 and 3, a second apart.
`"opened"` holds the start the run is given: the application's default,
or the one what starts it supplies (RUN-6).
With no `put` the first `get` fails the source: the key is absent, and the
comparison takes the value (ERR-15).
Deliberate rejections in the application: `inject clock`;
`has(global_state, "limit")`, a call that is no `put`; a `put` after the run
statement; and the two store statements in a module
(`application.statement`). Conformance planned.

Deliberate rejections: `run heartbeat(every: 1)`, an entry given an `i64`
for a `duration`; in an application that declares
`fn scaled(price: f64) -> f64 => price * 2.0`, the run statement
`run scaled(price: 1.0)`, a call of a function with a temporal input,
which is no entry (`run.entry`); `RunConfig(length: 3s)`,
a call of a capability's type, which no call constructs
(`call.not_callable`); `inject run_config{until: 3s}`, an entry that names
no field (`argument.unknown`); `eval{length: 3s} heartbeat()` as an
application's run statement (`run.configuration`); `inject clock{step: 1s}`
in `heartbeat` (`inject.configuration`); `inject run_config` there
(`inject.position`); an application with no run
statement, or a second one (`application.run_count`); a run statement in a
module, or one that a declaration follows, or one in a function body, a
helper a test declares included (`run.position`); `export fn` in an application
(`application.export`); `use examples.entry.live::{heartbeat}`, an
import of an application (`application.import`); and a second file headed
`application examples.entry.live`, or one headed `module
examples.entry.live` (`application.duplicate_path`).

## Core boundary

Core specifies the run: its configuration type, bounds, clocks, lifecycle
order, store, output, outside-event delivery, and stop/failure mechanics.
Compiler/runner documentation specifies CLI options, configuration-file
syntax, packaging, and presentation of entry output.
