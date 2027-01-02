# Temporal model

Status: agreed publication, handler, state/cache, and capability baseline.
TIME-11, the alarm, and TIME-12, the run-wide keyed store, are agreed.
The validity of a type with children, with `all_valid` (TIME-9), and the
read of its child and of it whole (TIME-1) are agreed. TIME-14, a child of
`out` given to an endpoint parameter, TIME-15, where a use of the run's own
key rejects, TIME-16 and TIME-17, diagnostic codes, and TIME-18, where two
types of a key reject that the program's text does not fix, are proposed.

## Grammar

```ebnf
state_decl = "state", IDENTIFIER, [ ":", value_type ], "=", expression ;
cache_decl = "cache", IDENTIFIER, [ ":", value_type ], "=", expression ;
inject_decl = "inject", injected, { ",", injected }, [ "," ] ;
injected = IDENTIFIER, [ operator_configuration ] ;
lifecycle_block = ( "start" | "stop" ), block ;
when_statement = "when", [ expression ], block ;
```

CTRL-9 places the opening brace of a `when` body. `operator_configuration`
is in [expressions](expressions-and-bindings.md): `run_config` takes one,
and no other capability does (RUN-6).

## Rules

```mermaid
flowchart LR
    C[Composition: typed connections] --> G[Independent graph instance]
    G --> E[Evaluation: publications and effects]
    V[Value helpers] --> C
    V --> E
```

A connection that publishes in a cycle is also said to tick in it, and a
publication a reader sees is a tick. The two words mean the same in every
chapter.

- **TIME-1.** A temporal endpoint has validity, modification at the current
  evaluation time, retained data, and publication-delta observations. This
  rule says what has to be known valid before a hook reads a value, or a part
  of one.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.admitted_reads

  struct Quote {
      bid: f64
      ask: f64
  }

  const fn width(quote: Quote) -> f64 => quote.ask - quote.bid

  fn last_ask(quote: Quote) -> f64 {
      when valid(quote.ask) { return quote.ask }
  }

  fn spread(quote: Quote) -> f64 {
      when all_valid(quote) { return width(quote) }
  }

  fn early(quote: Quote) -> f64 {
      when {
          # expect-error(phase, "payload.unguarded")
          return quote.ask
      }
  }

  test admitted_reads {
      assert eval last_ask(
          quote: [delta<Quote>(bid: 1.0), delta<Quote>(ask: 3.0), delta<Quote>(ask: 3.0)]
      ) == [_, 3.0, 3.0]
      assert eval spread(
          quote: [delta<Quote>(bid: 1.0), delta<Quote>(ask: 3.0), delta<Quote>(ask: 3.0)]
      ) == [_, 2.0, 2.0]
  }
  ```

  In the first cycle `quote` is valid and `quote.ask` is not, so neither node
  publishes. `last_ask` needs the one child it reads. `spread` gives `quote`
  whole to `width` and needs every child. The third cycle publishes an equal
  `ask`, and both nodes publish again. `early` rejects: its header asks for
  `valid(quote)` alone, which admits no child. Conformance planned.

  1. Silence is not a value.
  2. An equal publication may still be a new tick; TIME-7 gives which
     publications are none.
  3. A payload read requires admission/readability; metadata may observe an
     invalid endpoint.

  TIME-1a. **A child.** A child is an element, a field or an entry of a type
  with children (TIME-9).

  1. A child is an endpoint whether or not it is valid: `parts[1]` is given to
     `valid` and passed on as a connection while it is invalid.
  2. In a hook, a read of a child's value, or of its `delta_value`, requires
     that child's admission:

     - `all_valid(parts)` admits every child, but for one read whole as a
       struct, a tuple or a fixed list (TIME-1b, condition 2);
     - `valid(parts[1])` or `valid(quote.bid)` admits that one;
     - `valid(parts)` admits none (TIME-4).
  3. Where the read names its child when the program is compiled, at a
     constant index or key, or a field, one that is not admitted rejects
     (`payload.unguarded`). One that is admitted may still be checked when it
     runs (condition 5).
  4. Elsewhere, `parts[i]`, the read is checked when it runs. A child that is
     not valid, but for an optional one that `all_valid` of its parent admits
     (TIME-9), fails it (`value.unset_read`), or gives an `err` where its
     place takes a `result` and null where it takes a `T?` (ERR-14).
  5. Where `all_valid` of the parent is what admits it, an entry of a
     dictionary or a position of an unsized list is checked when it runs at a
     constant key or index too: `all_valid(book)` admits the entries `book`
     holds, and cannot show that `book["a"]` is among them. `valid(book["a"])`
     shows it, and a read it guards is checked no further.
  6. A child is read only where a value is required of it. A `let` that writes
     no type, `let entry = parts[i]`, holds the endpoint and reads nothing. A
     hook's `var`, `var entry = parts[i]`, requires a value and reads it there
     (ERR-14).
  7. A whole input is held so too, `let held = parts`. A child reached through
     that name, `held[1]`, is `parts[1]` and requires its admission as that
     does (ERR-14).

  TIME-1b. **An input read whole.** A place that requires a value of an input
  converts the temporal value to a constant, the value that an `atomic` of it
  holds.

  1. That conversion takes every part of a struct, a tuple or a fixed list: a
     read of one whole, `label(order)`, `var held = quote` or `return quote`,
     requires `all_valid` of it.
  2. A read of a child that is a struct, a tuple or a fixed list requires
     `all_valid` of that child. `var first = rows[0]`, for
     `rows: list<Quote, 2>`, requires `all_valid(rows[0])`, which
     `all_valid(rows)`, one level deep, does not give.
  3. Where such a read is seen when the program is compiled and `all_valid`
     does not admit it, it rejects (`payload.unguarded`).
  4. Elsewhere, `rows[i]` read whole, it is checked when it runs. One that is
     not all valid, though a field or a position of it is valid, fails it
     (`value.unset_read`), or gives an `err` where its place takes a `result`
     and null where it takes a `T?` (ERR-14).
  5. In the value a whole read gives, an optional child (TIME-9) that is not
     valid is null, and `valid` of that child tells it from a published null
     (TYPE-15).
  6. A `return` or an assignment of an input or of a child, `return quote`,
     `out = quote` or `return rows[0]`, is such a read (TIME-7e) and requires
     the same admission: `all_valid(quote)` for `return quote`, and
     `all_valid(rows[0])` for `return rows[0]`. Passing a change on writes
     `delta_value(quote)` or `delta_value(rows[0])`, which reads no value
     whole and requires `valid(quote)` or `modified(quote)`, and
     `valid(rows[0])` or `all_valid(rows)` for the child (TIME-1a, TIME-4).

  TIME-1c. **A dictionary or an unsized list read whole.** The two hold what
  they hold: a read of one whole requires its `valid` and no more.

  1. A dictionary read whole holds the entries that have a value: a key whose
     entry is not valid is left out.
  2. An entry that is valid and not all valid is not left out. It is a struct,
     a tuple or a fixed list with a part that has no value, or a window that
     holds less than its minimum (TYPE-11). The read of the dictionary whole
     then fails as the read of that entry whole does (`value.unset_read`), or
     gives the form its place takes (ERR-14).
  3. A position of an unsized list that holds no value, a gap or one removed
     (TYPE-16), reads in the whole value as the table has it for the element
     type: as that type's value for "not set" where it has one.

     | Element type | A position that holds no value reads as |
     | --- | --- |
     | `f64` | NaN |
     | `V?` | Null, as an optional child that is not valid is in any whole value (TYPE-15) |
     | Any other: `i64`, `bool`, `str`, `bytes`, a time scalar, a `tenor`, an enum, a struct, a collection | Nothing: the read fails |

  4. Where the element type has none the read fails (`value.unset_read`), or
     gives an `err` where its place takes a `result` and null where it takes a
     `T?`, as a child's read checked when it runs does (ERR-14).
  5. `valid` of the position tells a value published there from none: a
     published NaN from a gap.

  So `updated: {3: 5.0}` on a `list<f64>` that holds `[1.0, 2.0]` leaves one
  read whole as `[1.0, 2.0, NaN, 5.0]`, and `updated: {3: 5}` on a `list<i64>`
  that holds `[1, 2]` leaves one whose whole read fails.
- **TIME-2.** Composition describes a typed graph without reading live
  payloads. Evaluation propagates changes in dependency order, at most once
  per node per cycle. A node's rank is one more than the greatest rank of
  the nodes it depends on, and the least where it depends on none. A cycle
  evaluates nodes in rank order, and the order of two nodes of one rank is
  undefined. A feedback is an edge whose value is delivered in the cycle
  after the one it is published in, a `rolling_window` in it as core's
  CSVC-5 says: for its rank a node does not depend
  on what reaches it through one. No source text writes a feedback
  (EXPR-4). The run inserts one where the timing of a service or of a mesh
  requires it and nowhere else (SVC-23, SVC-24, MESH-3), and core schedules
  the cycle that
  delivers its value (core's CSVC-5). Input activity controls notification; required validity
  controls admission. Mutation of output and mutation of configuration are
  different effects.

  A node can hold child graphs, each a graph of its own that the node, its
  host, evaluates. The graph around the host sees no more than the host.

  1. *What is a child graph.* A branch of a temporal `if` or a case of a
     temporal `switch` (CTRL-2), and what follows one that returns
     (CTRL-5); a member of core's `map` and a step of its `reduce`; a
     member of a mesh (MESH-2); and
     what a `capture` holds (ERR-7). A graph called in place is none: its
     nodes are nodes of the graph that calls it. So are those of a `map`
     over a list of a fixed size, which is one call for each position
     (core's MAP-1).
  2. *Its rank.* A child graph runs whole at the rank of its host: after
     every node of a lower rank in the graph around it, and before every
     node of a higher one. The ranks of its own nodes order them among
     themselves, and nothing outside it. One child graph in another is so
     too, its host being a node of the other.
  3. *What its host depends on.* All that its child graphs take from
     around them: the condition or the selector, the keys, every argument,
     and each connection and each service that one of them reads. That
     holds of a branch that is not selected, and of an argument that no
     node reads.
  4. *What depends on its host.* All that reads a result of a child graph,
     or what one sends or publishes (SVC-39).
  5. Between the members of one `map` no order is promised, and they may
     run at the same time (core's MAP-12). MESH-5 says it of the members of a
     mesh, of which one may read another.
- **TIME-3.** A `when` header says which inputs wake its handler and which
  have to be valid before its body runs. Function-level `when` conditions are
  checked in source order, and the first satisfied condition runs its body
  first.

  Accepted illustration, complete module:

  ```hgl
  module examples.handler_order

  fn priced(price: f64, size: f64) -> f64 {
      inject out
      when modified(price) && valid(price) {
          if price < 0.0 { return 0.0 }
          out = price
      }
      when valid(size) && size > 10.0 { return size }
  }

  test handler_order {
      assert eval priced(price: [1.0, 2.0, -1.0, _], size: [_, 20.0, _, 30.0]) ==
          [1.0, 20.0, 0.0, 30.0]
  }
  ```

  | Cycle | `price` | `size` | What runs | Published |
  | --- | --- | --- | --- | --- |
  | 1 | 1.0 | | The first body. `size` is not valid, so the second does not run | 1.0 |
  | 2 | 2.0 | 20.0 | The first body writes 2.0 and does not return, so the second runs and writes 20.0 | 20.0 |
  | 3 | -1.0 | | The first body returns, and the second header is not reached | 0.0 |
  | 4 | | 30.0 | `price` has not published, so the second body alone | 30.0 |

  The first header names one input in each selector, so it waits for no
  `size`. Conformance planned.

  1. The conditions are checked after the node's `expect` lines that read an
     input (FN-20).
  2. If the first body completes without returning, checking continues with
     the next condition.
  3. A `return` exits the function's current evaluation; later handlers are
     not reached (FN-7).
  4. A `when` nested in another block is rejected.
  5. A selector sets subscription or admission when it stands alone in the
     header or appears as a top-level conjunct. Selectors under negation or
     disjunction leave the default in place.
  6. An operand of an `&&` that carries a configuration is no conjunct
     (EXPR-20), so a selector there leaves the default in place too.

  TIME-3a. **What wakes a handler: `modified`.**

  | Selector in the header | What the handler subscribes to | What the selector asks |
  | --- | --- | --- |
  | None | Every temporal input | No publication: on an input wake the handler checks its admission and condition |
  | `modified()` | Every temporal input | At least one of them has published this cycle |
  | `modified(a, b)` | The named inputs | A publication on at least one of them |
  | `modified([])` | No input: every temporal input is passive for the handler | A wake from the node's scheduler or alarm |

  1. An active input's transition to invalid wakes the node, so
     `when valid([])` can inspect the cleared endpoint.
  2. Each of these satisfies `modified()` and `modified(a, b)`, and wakes an
     active reader, as a publication does: an input that counts as modified
     when its branch starts (CTRL-2), a sampled window, and a duration window
     at an exit (TYPE-11).
  3. Invalidation of an active or passive input never satisfies a modification
     test for that input.
  4. Passivating an input removes it as a wake source. If a probe wakes the
     node in a cycle when passive `data` publishes, `when modified(data)`
     matches. `when modified(data) && is_active(data)` additionally requires
     the input to be active.
  5. In the body of a handler that `modified([])` selects, `modified([])`, as
     a bool, is true, at a wake that lands with an input's tick included: what
     the header selected is taken as nothing modified.
  6. Elsewhere, in another body or under a negation or a disjunction,
     `modified([])` is true in a cycle where no temporal input was modified,
     and so false where one counts as modified as its branch starts.

  TIME-3b. **A wake by the scheduler or alarm.**

  1. It wakes the handlers that subscribe to no input and those whose header
     has `scheduled()` (TIME-9) alone or as a top-level conjunct.
  2. Such a wake alone runs no other handler: one with no `modified` selector
     subscribes to every temporal input, and is run by an input's wake.
  3. A handler of an empty selection, `modified([])`, is *dormant* where
     nothing wakes it. That is so where the node injects neither a scheduler
     nor an alarm. It is so too where the node uses the one it injects neither
     in `start` nor in a handler whose header subscribes to an input and has
     no `scheduled()` alone or as a top-level conjunct.
  4. The selector of a dormant handler is warned of (`node.no_activation`,
     ERR-10). A node that has a dormant handler by design acknowledges the
     warning.
  5. An input's wake checks a header that subscribes to an input and has no
     such `scheduled()` even when no wake of the scheduler or alarm is due, so
     a use under it can ask for the first wake.
  6. The header's selectors alone are read. The handler's admission, the rest
     of its condition and an earlier handler's `return` decide whether its body
     runs, and are not followed; nor is what the use does, or what a function
     given the capability does with it. Any use in `start` or under a header of
     condition 5 counts.

  TIME-3c. **What has to be valid: `valid`.** The validity selector is `valid`
  of inputs by their names, of every input or of none.

  | Selector in the header | What has to be valid |
  | --- | --- |
  | None | Every temporal input, but for a `ref` parameter that holds no reference (TIME-10) |
  | `valid()` | Every temporal input |
  | `valid(a, b)` | Both named inputs, and similarly for more inputs |
  | `valid([])` | No input |
  | None, in a header that is `scheduled()` alone | No input, as with `valid([])`, since it runs at the wake whatever the inputs hold |

  1. An entry of a pack of temporal inputs is an input, and `valid(args[0])`
     names it.
  2. A `valid` that names no input, `valid(out)` or `valid(parts[1])`, a
     child, is no validity selector, and neither is `all_valid` of anything.
     It is a condition of the handler and a guard of what it names (TIME-4),
     and sets no admission: with no validity selector beside it, the default
     stands.
  3. So `when valid(out)` requires every temporal input to be valid, and a
     handler that runs while one is not writes `when valid(out) && valid([])`.
  4. `valid(out, a)` names an input: it requires `out` and `a`, and no other
     input.
- **TIME-4.** A guard is a test, passed on every path to a read, that shows
  that what is read is valid. This rule says which tests are guards, and what
  the handlers of one node ask of its inputs together.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.guarded_reads

  fn or_zero(price: f64) -> f64 {
      when valid([]) {
          if !valid(price) { return 0.0 }
          return price
      }
  }

  fn saved(price: f64) -> f64 {
      when valid([]) {
          let known = valid(price)
          if !known { return 0.0 }
          # expect-error(phase, "payload.unguarded")
          return price
      }
  }
  ```

  In `or_zero` the branch for an invalid `price` returns, so the read after it
  is reached only where `price` is valid. `saved` rejects (TIME-4a,
  condition 5). Conformance planned.

  1. Aggregate subscriptions cover every handler.
  2. Node-wide validity includes only requirements common to executable
     handlers; other guards stay per-handler.
  3. An `expect` line that reads an input (FN-20) counts here with the
     handlers, the inputs it reads being what it requires. Node-wide validity
     includes no input that such a line does not read, so the line is checked
     at a wake where those inputs are valid and a handler's are not. It adds
     no subscription.
  4. A payload read under manual admission must be dominated by a successful
     guard.

  TIME-4a. **What a guard is.** A guard of an input is a test of `valid(input)`
  or of `modified(input)`, on the input by its name, that holds where the read
  stands. TIME-4b has the guard of a child and of a whole read.

  1. The read may stand in the branch that the test holds for, in the right
     operand of the `&&` it guards, or after a branch that returns: the paths a
     null test is followed along (ERR-12).
  2. The test holds too where paths meet, when every path that reaches the read
     has passed a guard of that read that held (ERR-3), as after an `if` each
     of whose branches returns where the input is not valid, and after a block
     that returns where it is not. One path with no guard leaves the read
     unguarded.
  3. A guard in code that may not run, the body of a loop, guards nothing
     after it.
  4. An input is not modified without being valid, so `modified` of it guards
     what `valid` of it does. `modified(a, b)`, which holds where either is,
     guards neither.
  5. A saved bool proves nothing.
  6. A `when` header that has the test alone or as a top-level conjunct guards
     its body, `when all_valid(quote)` and `when modified(a) && valid([])`.

  TIME-4b. **The guard of a child, and of a whole read.** `valid` and
  `all_valid` retain distinct child-validity rules.

  | What is read | Its guard |
  | --- | --- |
  | A child, `parts[1]` (TIME-1) | A test of `all_valid` of its input, or of `valid` or `modified` of the child as the read names it, `valid(parts[1])` |
  | A struct, a tuple or a fixed list whole, a child among them | A test of `all_valid` of what it reads: `all_valid(quote)` for `quote`, `all_valid(rows[0])` for `rows[0]` |
  | A dictionary or an unsized list whole | `valid` or `modified` of it, as of any input |
  | `delta_value` of an input or of a child (TIME-7) | That of any input, `valid(quote)` or `modified(quote)` for `delta_value(quote)`, and for a child that of the child (TIME-1) |

  1. Where paths meet, each path's guard is one of that read:
     `all_valid(parts)` on one and `valid(parts[1])` on the other guard a read
     of `parts[1]`, and `valid(parts[0])` on one of them does not.
  2. A name that holds an endpoint, `entry` after `let entry = parts[1]`
     (ERR-14), stands for that endpoint in a guard and in a read alike:
     `valid(entry)` guards a read of `parts[1]`, and `valid(parts[1])` one of
     `entry`.
  3. A position counted from the end is the position it counts to where the
     type gives the size: of a tuple or a fixed list of two, `valid(parts[1])`
     guards a read of `parts[-1]`. Of an unsized list it does not.

  Codes, each with its primary location:

  - `payload.unguarded`: the read. It is, in a handler's condition, in its
    body or in `stop`, a payload read under manual admission that no guard
    dominates (TIME-5); a read without admission of a field, or of a child at
    a constant index or key, and a whole read of a struct, a tuple or a fixed
    list that its `all_valid` does not admit (TIME-1), one in an instance of a
    body that could not ask `all_valid` of its input among them (GEN-7, I12),
    which is reported at the call that GEN-7p names;
    `delta_value` of a window of a duration where the place takes neither a
    `result` nor a `delta<T>?`; and `removed_value` of any window where the
    place takes no `result` (TYPE-11). A read rejected with `out.tick_read`
    (TIME-9) or `ref.read` (FN-16) never has this code.

- **TIME-5.** State/cache/inject declarations precede executable hooks. At most
  one start and one stop are admitted. State initializers cannot read current
  temporal inputs. `start` reads no temporal input and gives none to an
  endpoint operation: it runs before any has a value. `stop` reads a
  temporal input under manual admission, as a `when` under `valid([])`
  does: no header stands over it, so each payload read is dominated by a
  guard (TIME-4). Every input is passive in `stop`, and `activate` and
  `passivate` there reject (`input.lifecycle`). Start follows
  initialization; stop performs semantic
  finalization. Runtime ownership handles destruction.

  Codes, each with its primary location:

  - `node.nested`: `state`, `cache`, `inject`, `start`, `when` or `stop`
    inside a block of a temporal function (TIME-3); the keyword. A `when` in a
    source is `source.when` (SOURCE-1).
  - `node.declaration_order`: a `state`, a `cache` or an `inject` after a
    `start`, a `when` or a `stop`; the declaration.
  - `node.duplicate_hook`: a second `start` or a second `stop`; the later
    hook.
  - `state.input_read`: a state's initializer that reads a temporal input; the
    read.
  - `input.lifecycle`: a temporal input read, traversed by a `for` (CTRL-12),
    or given to an endpoint operation, in `start`, or given to `activate` or
    `passivate` in `stop`; the use.

- **TIME-6.** State is persistent, recordable node history. Initializers do not
  overwrite restored state. Cache is reconstructible node-local value data,
  initialized on every start using available restored state. Checkpoint support
  is an additional runtime facility, not a promise that every run persists.
  Arbitrary opaque resources are not ordinary state/cache values.
- **TIME-7.** A runtime return publishes to its result. `inject out` exposes
  that same result for reads, assignment, and admitted piecewise mutation. All
  that a node writes in one evaluation is one change of the result.

  Accepted illustration, complete module:

  ```hgl
  module examples.one_change

  fn taken(step: i64) -> set<i64> {
      inject out
      when {
          if step == 1 { return {1,} }
          if step == 2 {
              out = delta<set<i64>>(added: {2, 3})
              out = delta<set<i64>>(removed: {2,})
          }
      }
  }

  test one_change {
      assert eval taken(step: [1, 2, 3]) == [{1,}, delta<set<i64>>(added: {3,}), _]
  }
  ```

  In its second cycle `taken` writes twice. The set did not hold 2 before the
  evaluation and does not hold it after, so the cycle's one delta names 3
  alone. In the third cycle nothing is written, and there is no tick.
  Conformance planned.

  Accepted illustration, complete module, writing an input whole versus
  publishing its change (TIME-7e):

  ```hgl
  module examples.whole_or_change

  struct Quote {
      bid: f64
      ask: f64
  }

  fn sampled(trigger: bool, quote: Quote) -> Quote {
      when modified(trigger) && all_valid(quote) { return quote }
  }

  fn relayed(quote: Quote) -> Quote {
      when modified(quote) { return delta_value(quote) }
  }

  test whole_or_change {
      assert eval sampled(trigger: [_, true, true],
          quote: [Quote(bid: 1.0, ask: 2.0), delta<Quote>(bid: 3.0), _]) ==
          [_, delta<Quote>(bid: 3.0, ask: 2.0), delta<Quote>(bid: 3.0, ask: 2.0)]
      assert eval relayed(quote: [delta<Quote>(bid: 1.0), delta<Quote>(ask: 3.0)]) ==
          [delta<Quote>(bid: 1.0), delta<Quote>(ask: 3.0)]
  }
  ```

  `sampled` writes `quote` whole, so both `bid` and `ask` tick on every write,
  including when `ask` is unchanged or `quote` did not tick. `relayed`
  publishes only the change `quote` received and needs no `all_valid`.
  Conformance planned.

  1. `inject out` adds no second output and is rejected for outputless
     functions.
  2. `out` is read in a `when` and in `stop`, and written only in a `when`:
     `start` neither reads nor writes it.
  3. A `return` with a value stands in neither `start` nor `stop`.
  4. A node that publishes when the graph starts schedules itself in `start`
     and writes in its first scheduled evaluation.
  5. No write means no tick; whole-output invalidation is explicit and
     distinct from silence.
  6. A `return` with no value publishes nothing (FN-7).

  TIME-7a. **One evaluation, one change.** A cycle is one change of the
  result. The writes of one evaluation accumulate into the value the result
  holds when the evaluation ends, and a read of `out` between them gives what
  the writes so far have made.

  1. The result has at most one delta in the cycle, and no delta records the
     writes one by one.
  2. The delta is given by what the result held before the evaluation and what
     it holds after it, and by one thing more for what carries a value (core's
     END-5 gives it for each type).
  3. Where the result or a part of it publishes whole, is written in the
     evaluation and ends valid, its delta is that of the last value written
     (TYPE-16), even where that value equals the one held before (TIME-1).
  4. A dictionary entry, list or tuple position, or struct field that ends
     valid is in the parent's delta as set, with its own delta, where that
     delta names a change or makes the child valid.
  5. These rules apply at each level.
  6. A key, a position or a field is in the delta as removed where it held a
     value before the evaluation and holds none after it.
  7. A set's member is in it as added where the set did not hold it before and
     holds it after, as removed where the set held it before and does not hold
     it after, and else not at all.
  8. So what was not held before, and one write adds and a later one removes,
     is not in the delta. Added again after that, it is.
  9. What one write removes and a later one sets again is no error. Where it
     is still held when the evaluation ends, a dictionary's key, a list's or a
     tuple's position and a field are in the delta as set, and a set's member
     that was held before is in it neither as added nor as removed. Removed
     once more, it is in the delta as removed.
  10. An evaluation whose writes so leave nothing to publish and change no
      validity publishes nothing, is no tick, and wakes no reader.
  11. Validity is part of what the result holds: a set that was not valid,
      given a member and then losing it, ends valid and empty, and ticks once.

  | The result | Written in one evaluation | Its delta |
  | --- | --- | --- |
  | A `dict<i64, i64?>` | 7 and then null to key 0 | `updated: {0: delta<i64?>()}` |
  | An `atomic<list<i64>?>` | A null, written last | `delta<atomic<list<i64>?>>()` (TYPE-16g) |
  | A dictionary with a key whose `Pair` has a valid `b` | `a` of that `Pair` set to 1, and its `b` lost | The key carries `delta<Pair>(a: 1, removed: {"b",})` (TYPE-16c) |
  | A dictionary of `set<i64>`, one already valid too | An empty `set<i64>` to a new key 1 | `1: delta<set<i64>>()` in `updated` |
  | The same, afterwards | The empty set to key 1 again | Nothing changes |
  | A valid empty set | 2 given, lost and given again | `added: {2,}` |
  | A set that held 2 | 2 lost, given and lost again | `removed: {2,}` |

  TIME-7b. **No write after an `invalidate`.** No write follows an
  `invalidate` in one evaluation. After `invalidate(p)`, of `out` or of a
  place in it, a write that gives a value to `p` or to a part of `p` is an
  error: it would make valid again what the evaluation has invalidated.

  1. A write to a whole that holds `p` is that error where the value written
     gives `p` one.
  2. A complete value gives a value to each part it has.
  3. A delta gives one to what it sets, and none to what it names in `removed`
     or leaves out.
  4. A delta that names no change (TYPE-16h) makes a wholly invalidated
     `list<V>`, dictionary or set valid and empty, and so gives it one.
  5. An assignment, a compound one among them, and a `return` with a value are
     writes, and so is a call that takes the place as a `var` endpoint (FN-15)
     where it gives a value; a second `invalidate` gives none.
  6. `return x`, `out = x` and `out.f = x` write the whole value of `x`
     (TIME-7e), so they are complete-value writes (condition 2).
     `return delta_value(x)` writes the delta `x` received (condition 3).
  7. For a `ref` result, `return x` and `out = x` each give `out` a
     designation, even an empty or expired one (FN-16, TIME-10). After
     `invalidate(out)` in the same evaluation either is the error, whatever
     `x` designates and whatever the endpoint designated holds.
  8. A write and then an `invalidate` is no error: the place ends not valid,
     and what was written is not published (core's END-4). That is the cycle's
     change where the place was valid before the evaluation. Where it was not,
     the place has not changed, and the two wake no reader of it; what else
     the evaluation writes is published as it is.
  9. To end with one field set and another not valid, the node sets the one
     and invalidates the other, `out.ask = 1.0` and `invalidate(out.bid)`
     (core's END-11). The cycle's delta names `ask` as set and, where `bid`
     was valid before the evaluation, `bid` as removed (TYPE-16i).

  The rows with a `Quote` are of a struct result with the fields `bid` and
  `ask`:

  | After | Is written | Is the error |
  | --- | --- | --- |
  | `invalidate(out.bid)` | `out.ask = 1.0`, `out = delta<Quote>(ask: 1.0, removed: {"bid",})` | `out.bid = 2.0`, `out = Quote(bid: 2.0, ask: 1.0)`, `out = delta<Quote>(bid: 2.0)` |
  | `invalidate(out)` of the `Quote` | `out = delta<Quote>()` | |
  | `invalidate(out)` of a `set<i64>` result | | `out = delta<set<i64>>(removed: {1,})` |

  TIME-7c. **Where that error is found.** The compiler rejects an assignment
  or a `return` (`out.write_after_invalidate`) where conditions 1 and 2 hold:

  1. It and the `invalidate` stand in one handler, and every path to it passes
     the `invalidate`.
  2. What is written shows that it gives `p` or a part of `p` a value,
     whatever the program decides as it runs. That takes conditions 3 and 4.
  3. What is written fixes that the place written and `p` meet: no index or
     key that is no constant (UNIT-13) decides it, and no index that counts
     from the end of a list that grows (EXPR-7), as `out[-1]` does after
     `invalidate(out[0])`.
  4. The value gives that value whatever it holds. Three do:

     - a complete value, to the place it is given to and to each part its type
       always has, as a `Quote` has its `bid`, and not to what a `Quote?`, a
       `list<V>` or a dictionary may leave out;
     - a delta written out, `delta<T>(...)`, where neither an entry that is no
       [constant](types-and-values.md#terms) nor an entry's value that may be
       null decides it;
     - a compound assignment, to its place and to nothing else.

     A held delta, or one that `delta_value` gives, is none of the three
     where `delta<T>` is a type of its own (TYPE-16b). Where `delta<T>` is a
     complete value of the place (TYPE-16a, TIME-7d), as for a scalar or a
     non-nullable `atomic`, `delta_value(count)` is a complete value (the
     first bullet above) and rejects statically after `invalidate(out)`.
  5. A designation always gives the whole `ref` result a value for this check,
     so only the handler and the paths to the write decide whether the
     compiler rejects it.

  Any other violation fails at the write as the program runs
  (`value.write_after_invalidate`). This includes a write after an
  `invalidate` on only some paths to it or in an earlier handler of the
  evaluation (TIME-3), a write whose overlap is known only at run time and a
  write by a call that takes the place as a `var` endpoint.

  TIME-7d. **What a `return` and an assignment take.** In a hook,
  `return value`, `out = value`, and an assignment with `=` to a temporal
  child endpoint in `out` (TIME-9, GEN-20b) — such as `out.quote = value`
  or `out["a"] = value` — take what conditions 1 to 7 below give for the
  place's temporal type T: for a plain type with children or a set, a
  complete value of T published whole or a `delta<T>` (TYPE-16) published
  as that change; so does a source's `yield` (SOURCE-1). A place inside an
  `atomic` or assigned through a program's ordinary-value `setattr_` or
  `setitem_` candidate (GEN-20e) is no child endpoint and takes an ordinary
  value of its own type alone (EXPR-3).

  1. The place expects T (EXPR-5), so a value that is a T is published whole:
     `return []` for a `list<i64>` result publishes the empty list, and
     `return null` for an `i64?` result a null, as `return delta<i64?>()`
     does.
  2. A value that is no T is taken as where a `delta<T>` is expected (EXPR-5),
     and is published as that change:
     `return delta<list<i64>>(updated: {0: 5})`, and, for a `tuple<f64, i64>`
     result, a `tuple<f64?, i64?>`, written out as `(1.0, null)` or held,
     which is that delta's `updated` (TYPE-16d).
  3. Where TYPE-16 gives `delta<T>` as T itself, as it does for a scalar,
     `delta<T>` is T and the two are one.
  4. There is no exception for an input or a child: `return x`, `out = x` and
     `out.f = x` read `x`'s value and publish it whole, for every type
     (TIME-7e). Publishing the change `x` received writes `delta_value(x)`.
  5. A place of `atomic<V>` takes a V. A place of `atomic<W?>` takes its
     delta as well (TYPE-16): `delta<atomic<W?>>()` publishes a null and
     `delta<atomic<W?>>(value: x)` the value x, as a nullable's place takes
     `delta<i64?>()` and `delta<i64?>(value: 7)`.
  6. A place of `rolling_window<V, Max, Min>` takes a V, which arrives, and
     nothing else (TYPE-11): for a nullable V, `return null` is a null that
     arrives. A window read as a value is a `list<V>` (TYPE-11g), so
     writing a window `w` to a window place rejects (`type.mismatch`)
     wherever the place's arrival type is not that `list<V>` (as for a
     place of the same window type; a `rolling_window<f64, 3>` still
     supplies a `list<f64>` arrival to a `rolling_window<list<f64>, 5>`
     place). That place, read after a write in the same evaluation, holds
     that arrival.
  7. A window place of a nullable V takes its delta as well, as the arrival
     it holds, which is how a replay publishes a recorded one. That is
     `delta<f64?>(value: 1.0)` or `delta<f64?>()` for a scalar V, and
     `delta<atomic<list<i64>?>>(value: [1, 2])` or
     `delta<atomic<list<i64>?>>()` for a composite one.
  8. A `ref` result takes no value: a `return` to it names an endpoint, which
     it designates, and `out` of it is as FN-16 gives it. For the rule against
     a write after `invalidate` (TIME-7b), the designation counts as its
     value.

  TIME-7e. **An input's name is its value; `delta_value` passes a change on.**
  In a handler, the name of a temporal input or of a child of one (`quote`,
  `rows[0]`, `quote.inner`), written directly, through a `let` that holds the
  endpoint (ERR-14), or through the binding a `for` makes for a child
  (TIME-9a, condition 3), is the value it holds wherever a value is written.

  1. **One rule for every type.** `return x`, `out = x` and `out.f = x` read
     that value whole and write it whole, for every type of `x` — scalar,
     struct, tuple, list, dictionary, set, nullable and window — with no form
     of its own for any of them. They require what a whole read requires
     (TIME-1, TIME-4, ERR-14): `all_valid` for a struct, tuple or fixed list
     (or the nullable of one), and `valid` for a scalar, set, dictionary,
     unsized list, `atomic` or window (a window read before it is `all_valid`
     failing with `value.unset_read`, TYPE-11g). An input with no whole value
     in a node — a type with a plain abstract struct in it (TIME-9a,
     condition 3) or one of which a connection holds no ordinary value
     (TYPE-12) — rejects (`type.mismatch` or `type.not_ordinary`). Of the
     others, a window reads as `list<V>` (TYPE-11g), so writing one to a
     `list<V>` or `atomic<list<V>>` place writes that list whole, and writing
     one to a window place whose arrival type is not that `list<V>` — in
     particular, to a window of the same type — rejects (`type.mismatch`,
     TIME-7d). The same holds for any other type that has a whole value and
     holds a window at any depth outside the argument of a `delta`, such as
     `dict<str, rolling_window<f64, 3>>`, `list<rolling_window<f64, 3>>` or
     `Box<rolling_window<f64, 3>>`: read whole it has a `list<V>` where the
     place has the window (TYPE-11g, TYPE-12), so writing it to a place of
     its own type rejects (`type.mismatch`); `return delta_value(x)` under
     `modified(x)` passes the change of such a type on, as its own delta is
     present even when a window inside it has no arrival (ERR-14, TYPE-16c).
     For an input whose type names a type parameter, `return a` for `a: T`,
     each instance is judged as any whole read is (GEN-7q).
  2. **What a whole write ticks.** A whole write publishes as any whole value
     written does (TIME-7a, TIME-7i): every scalar or atomic part written
     ticks, also one whose value equals the one held before, so a downstream
     `modified` fires on each whole write and more often than when only a
     delta is published. A collection written whole publishes its difference
     from what the result holds (TIME-7i): each entry or position is written
     whole to its place, anything left out is removed, and a collection left
     with nothing to publish (such as a set with the same members) does not
     tick.
  3. **After a withdrawal.** In a later evaluation after `invalidate(out)` has
     withdrawn the result, `return x` or `out = x` writes the whole value `x`
     currently holds back to `out`, restoring every part or member of `x`,
     whether or not `x` changed in that cycle. In the same evaluation after
     `invalidate(out)`, it is a complete-value write (TIME-7b, TIME-7c).
  4. **Passing a change on.** The change that `x` received in the current
     cycle is `delta_value(x)`, and `return delta_value(x)`,
     `out = delta_value(x)` or an assignment with `=` to a temporal child
     endpoint in `out`, `out.f = delta_value(x)`, publishes that change
     (TIME-7d).
     `delta_value(x)` reads no value whole and requires only the admission
     of `x`, or of the child (TIME-1, TIME-4). Where `x` has no delta in
     the cycle, `delta_value(x)` in a plain place fails with
     `value.unset_read` (ERR-14), so a pass-on stands under `modified(x)`:
     `when modified(quote) { return delta_value(quote) }`.
  5. **Windows.** A window's delta is the arrival `V`, or `delta<atomic<V>>`
     for a nullable `V` (TYPE-11b, TYPE-16a), which has no empty form for an
     exit or a sample. The plain `return delta_value(w)` of a duration window
     rejects (`payload.unguarded`, TYPE-11e), and that of a tick-count window
     fails with `value.unset_read` at a sample (TYPE-11e, ERR-14). One form
     passes on any window — tick-count or duration, sampled or not, with a
     nullable or non-nullable `V`, and in generic nodes too: reading
     `delta_value(w)` in a `result<delta<T>, error>` place and returning
     `arrival.value` where `is_ok(arrival)` holds (ERR-14).
  6. **Graphs and `ref`.** Graphs are not touched: in composition, `return x`
     passes the connection itself and reads no value (FN-3). In a node, a
     `ref` result still takes a designation (FN-16, TIME-7d), and a `ref`
     input or a child of one written to an ordinary result still rejects
     (`ref.read`, FN-16).

  Accepted illustration, complete module, restoring a withdrawn set,
  assigning a delta to a place in `out`, and passing on a duration window
  (TIME-7d, TIME-7e):

  ```hgl
  module examples.withdraw_and_window

  struct Quote {
      bid: f64
      ask: f64
  }

  struct Book {
      quote: Quote
  }

  fn gated_set(open: bool, items: set<i64>) -> set<i64> {
      inject out
      when valid(open) && valid(items) {
          if open { return items }
          invalidate(out)
      }
  }

  fn relay_field(quote: Quote) -> Book {
      inject out
      when modified(quote) { out.quote = delta_value(quote) }
  }

  fn relay_window(prices: rolling_window<f64, 3s, 1s>) -> rolling_window<f64, 3s, 1s> {
      when modified(prices) {
          let arrival: result<f64, error> = delta_value(prices)
          if is_ok(arrival) { return arrival.value }
      }
  }

  test withdraw_and_window {
      assert eval gated_set(
          open: [true, false, true],
          items: [{1, 2}, _, _],
      ) == [{1, 2}, _, {1, 2}]
      assert eval relay_field(
          quote: [delta<Quote>(bid: 1.0), delta<Quote>(ask: 3.0)],
      ) == [
          delta<Book>(quote: delta<Quote>(bid: 1.0)),
          delta<Book>(quote: delta<Quote>(ask: 3.0)),
      ]
  }
  ```

  In cycle 2 `gated_set` withdraws `out`. In cycle 3 `items` did not tick,
  and `return items` writes the whole set `{1, 2}` back. `relay_field`
  assigns `quote`'s delta directly to `out.quote` without reading `quote`
  whole. `relay_window` publishes each arrival of `prices` and stays silent
  when a value expires or `prices` is sampled. Conformance planned.

  TIME-7f. **Change-over warning.** For one release, each accepted `return`
  or assignment with `=` in a handler to `out` or a place in it whose
  expression is a bare input, a child of one, a `let` holding one, or a
  binding a `for` makes for a child, of a struct, tuple, list, dictionary,
  set or the nullable of one, where the place written has that type or the
  nullable of it, is warned of (`out.whole_input`, ERR-10), at the
  expression.

  1. The warning marks the change in meaning from passing on the input's
     delta to writing its value whole, and points to `delta_value(x)` where
     only the cycle's change is wanted.
  2. `@suppress_warning("out.whole_input")` on the function acknowledges the
     warning where a whole write is intended (ERR-10).
  3. It applies to an instance of a generic node whose input has such a type
     as well.
  4. It is not emitted for a scalar, enum, `error`, `result`, `atomic`, or
     `frame`, for a `ref` result, for a place of another type (such as
     `atomic<Quote>` or `result<Quote, error>`), for a hook's `var` or a
     call, or for a graph's `return x`.

  TIME-7g. **A delta that names no change.** `delta<set<i64>>()`,
  `delta<dict<str, i64>>()` or `delta<list<i64>>()` ticks only where it
  changes validity.

  1. For a never-published or wholly invalidated `list<V>`, dictionary or set,
     it publishes a valid empty value.
  2. On a collection already valid, writing one contributes no tick of its
     own: by itself the write marks nothing `modified` and wakes no
     subscriber. A child can still tick in that cycle, as when a value leaves
     a window (TYPE-11).
  3. A recording of the collection has a tuple for that cycle only where the
     collection has a delta in it, which may itself name no change (TST-16).
  4. A delta whose every entry is ignored, the removal of a key, a member or a
     position that is not held or of a field that is not valid (TYPE-16),
     names no change too, and ticks only where it makes the value valid:
     `delta<set<i64>>(removed: {9,})` on a valid set that does not hold 9 is
     no tick.
  5. A struct, a tuple and a `list<V, N>` are valid where a child is (TIME-9),
     and such a delta of one, `delta<Quote>()`, sets no child and removes
     none: it changes no validity, and by itself is never a tick.
  6. One of these three that has no child, `tuple<>`, a struct with no field
     or a `list<V, 0>`, is as an empty collection is: its value given whole,
     or its delta, makes it valid and ticks where it is not valid, and is no
     tick where it is. `delta<tuple<>>` is `tuple<>` (TYPE-16): `()` is the
     value and its delta alike.

  TIME-7h. **A delta that leaves no child valid.** What a delta does to a
  valid list follows from what it leaves.

  1. One that leaves the list, sized or not, with a position and with none
     that is valid invalidates it and is no tick: it satisfies no `modified`
     of it (TIME-3), so an input is still not modified without being valid
     (TIME-4).
  2. One that gives a position a value leaves the list valid, and ticks.
  3. So does one that reduces a `list<V>` that has a position to none: it
     publishes a valid empty list.
  4. One that names no change on a valid empty list leaves it as it is, and is
     no tick (TIME-7g, condition 2).
  5. A growing list whose last valid position loses its value keeps its size.
     While it still has positions, a delta that names no change leaves it
     invalid and wakes no subscriber. Writing `size_modified: 0` or publishing
     `[]` whole then truncates it and publishes a valid empty list. A
     `size_modified` alone that gives it another size, not zero, changes its
     size, leaves it invalid and is no tick.
  6. A delta that removes a valid field of a struct or a valid position of a
     tuple (TYPE-16i) and leaves a child valid ticks. One that leaves no child
     valid invalidates the struct or the tuple and is no tick, as of a list.
  7. Where an HGL adaptor assigns the value to a channel, such a loss still
     crosses it, as an arrival ([SVC-16e](services-and-adaptors.md#channels)).
     A change of size that leaves an invalid list invalid makes none. An
     arrival that the adaptor makes gives a list's size wherever it differs
     from the size that the arrivals before it leave (SVC-16e).

  | The list before | The delta | After it |
  | --- | --- | --- |
  | `[10, 20]` | `delta<list<i64>>(removed: {0, 1})` | Not valid: `valid(xs)` is false from then, and no `when modified(xs)` runs |
  | Two positions, the second alone valid | `size_modified: 1`, which drops the last valid position and leaves a position | Not valid, and no tick |
  | Two positions, neither valid | `size_modified: 1` | One position, not valid, and no tick |
  | `[10, 20]` | `delta<list<i64>>(removed: {0, 1}, size_modified: 0)` | Valid and empty, and a tick |
  | `[10]` | `size_modified: 0` | Valid and empty, and a tick |

  TIME-7i. **A collection published whole.** It is published as its change
  from what the result holds.

  Accepted illustration, complete module:

  ```hgl
  module examples.whole_again

  fn counts(n: i64) -> dict<i64, i64> {
      when { return {1: 5} }
  }

  fn groups(n: i64) -> dict<i64, set<i64>> {
      when { return {1: {,}} }
  }

  test whole_again {
      assert eval counts(n: [1, 2]) == [{1: 5}, {1: 5}]
      assert eval groups(n: [1, 2]) == [{1: {,}}, _]
  }
  ```

  Each node gives its dictionary twice. An equal `i64` is published again,
  and an equal set is no change, so `groups` does not tick again. Conformance
  planned.

  1. Each entry of a dictionary and each position of a list that it gives is
     written whole to its place, and publishes what its own type makes of
     that, at every depth. An equal scalar or atomic value is published again
     (TIME-1). A collection follows this detail in its turn, and one that is
     left with nothing to publish gives its parent no update (TIME-7a,
     condition 4).
  2. A key, a member or a position that it leaves out is removed.
  3. Where that leaves nothing to publish, the value is unchanged, and it is
     no tick: a set given the members it holds, an empty list or dictionary
     given to a valid empty one, or an equal dictionary of sets.
  4. Where a `list<V>`, a dictionary or a set is not valid, an empty one given
     whole makes it valid and ticks.

  Codes, each with its primary location:

  - `inject.out_without_result`: an `inject out` in a function that declares
    no result; the `out`.
  - `out.lifecycle`: `out` used in `start`, or written in `stop`, a write by a
    compound assignment (EXPR-18) or by a call that takes it as a `var`
    endpoint (FN-15) among them, or a `return` with a value in either; the
    use.
  - `out.write_after_invalidate`: the write.

- **TIME-8.** An injectable is a name that a body asks for with `inject`: its
  node's own result, or a facility of the run such as its clock or its log.
  The injectables are `out`, `logger`, `clock`, `scheduler`, `alarm`,
  `global_state`, `run_config`, and `buffer_pool`; `inject` names no other.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.wake_later

  fn later(price: f64) -> f64 {
      inject scheduler
      when modified(price) { schedule(scheduler, 2s) }
      when scheduled() && valid(price) { return price }
  }

  fn at_once(price: f64) -> f64 {
      inject scheduler
      when modified(price) {
          # expect-error(type, "schedule.duration_bounds")
          schedule(scheduler, 0s)
      }
      when scheduled() && valid(price) { return price }
  }
  ```

  With `price` publishing 7.0 at 1s and nothing after it, `later` publishes
  7.0 at 3s. `at_once` rejects: outside `start` a delay is more than zero
  (TIME-8d). Conformance planned.

  TIME-8a. **What `inject` binds.**

  1. `out` is the node's result (TIME-7).
  2. `inject` binds each of the others to a local of its capability's type,
     which core declares and names as the capability with a capital: `Logger`,
     `Clock`, `Scheduler`, `Alarm`, `GlobalState`, `RunConfig`, `BufferPool`.
  3. A capability's properties are read-only, `clock.evaluation_time`, and its
     operations are functions that take it first,
     `schedule(scheduler, delay)`, with no method-call aliases.
  4. A node injects `alarm` or `scheduler`, not both. What may be asked of the
     scheduler may be asked of the alarm alike, and each rule of TIME-8c and
     TIME-8d on a wake holds of both.
  5. What a program may do with a `BufferPool` beyond this rule, TIME-13 has.

  TIME-8b. **Where a capability may stand.**

  1. A capability is used within the node that injects it. The exceptions are
     `global_state`, used also in the graph that injects it, where the graph
     is built (FN-9), and in the statements an application sets its run's
     store with (UNIT-14); and `run_config`, which is an application's and an
     integration test's, and no function's (RUN-6).
  2. A capability type is written only as the type of a parameter of a
     `const fn` or of a native value function, and as a member of the set of
     types in a membership of an operator's declaration (GEN-3), which names
     the type and holds no capability:
     `operator schedule<C, W>(capability: C, at: W) requires C in {Scheduler, Alarm}`.
  3. A capability is not retained: it is not the value of a `state` or a
     `cache`, an entry of a tuple, list, set, dictionary, or struct, what a
     function returns, what a node publishes, or a capture of an anonymous
     function (FN-14).
  4. Binding one to a `let` and giving one to a parameter of its type are
     uses.
  5. A parameter written as a generic parameter or `any` takes none, and no
     generic argument is a capability type.

  TIME-8c. **The evaluation time in `start`.** In `start` the evaluation time
  is the engine time of the cycle in which the graph starts (core's
  [CAP-8](https://github.com/hhenson/hgl_core/blob/main/spec/capabilities.md#what-each-member-observes)),
  and a wake asked for there with a `duration` counts from it.

  1. The root graph starts with the run.
  2. A child graph that starts 2us into the run reads the run's start time
     plus 2us, as every graph in that cycle does, and its
     `schedule(scheduler, 1us)` in `start` is due 3us into the run.

  Core's
  [capability cases](https://github.com/hhenson/hgl_core/blob/main/tests/conformance/runtime/capability_members.hgl)
  check both times, in `a_branch_times_its_wake_from_each_start`.

  TIME-8d. **Which wakes may be asked for.**

  | Asked for with | In `start` | Elsewhere |
  | --- | --- | --- |
  | A `duration` more than zero | A wake | A wake |
  | A `duration` of zero, `0s` | A wake at the start, the node's first evaluation | Not admitted |
  | A negative `duration` | Not admitted | Not admitted |
  | A `datetime` at the evaluation time | A wake at the start, the node's first evaluation | Dropped |
  | A `datetime` before the evaluation time | Dropped | Dropped |

  1. A duration that is not admitted rejects where the compiler sees its
     value, a literal or a constant (UNIT-13), with
     `schedule.duration_bounds`. Elsewhere it fails the call as the program
     runs, with `schedule.non_positive_duration`.
  2. Where a wake is dropped there is no wake and no failure, and the run's
     log has a warning of it.
  3. A node is warned of once each time it starts, at its first dropped wake,
     and the warning names the node and the time the wake was asked for. Where
     it had more, their count is logged when the node stops.
  4. Apply these checks against evaluation time even for
     `on_wall_clock: true`, before deciding whether a wake is due (CAP-4).
  5. A wake cancelled or replaced before it is due wakes nothing (core's
     CAP-4).

  Core's capability contract has the rest of what a wake is.

  Codes, each with its primary location:

  - `inject.unknown_capability`: an `inject` that names no capability; the
    name.
  - `inject.alarm_and_scheduler`: `alarm` and `scheduler` injected in one
    node; the later name.
  - `capability.as_value`: a capability retained as condition 3 of TIME-8b
    lists, but for a capture, which is `name.captured` (FN-14); one given to a
    parameter written as a generic parameter or `any`; or a capability type
    written elsewhere than condition 2 of TIME-8b admits; the use. For a pool,
    its type `BufferPool` and `make_buffer_pool` the uses are TIME-13's
    instead.
  - `schedule.duration_bounds`: the duration.

- **TIME-9.** `endpoint<T>` is the type of the endpoint of a temporal value of
  T, for a function that takes the endpoint and not its payload (TYPE-12).
  This rule says which operations take an endpoint, when a value with parts is
  valid, and what a node may ask of its own result.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.endpoint_operations

  struct Quote {
      bid: f64
      ask: f64
  }

  fn any_part(quote: Quote) -> bool {
      when valid([]) { return valid(quote) }
  }

  fn every_part(quote: Quote) -> bool {
      when valid([]) { return all_valid(quote) }
  }

  fn of_a_value(price: f64) -> bool {
      # expect-error(phase, "endpoint.argument")
      when valid([]) { return all_valid(price) }
  }

  fn own_tick(price: f64) -> f64 {
      inject out
      when {
          out = price
          # expect-error(phase, "out.tick_read")
          if modified(out) { out = 0.0 }
      }
  }

  test endpoint_operations {
      assert eval any_part(quote: [delta<Quote>(bid: 1.0), delta<Quote>(ask: 3.0)]) ==
          [true, true]
      assert eval every_part(quote: [delta<Quote>(bid: 1.0), delta<Quote>(ask: 3.0)]) ==
          [false, true]
  }
  ```

  Once `bid` alone has published, `valid(quote)` is true and
  `all_valid(quote)` false. `of_a_value` rejects: an `f64` has no children.
  `own_tick` rejects: a node does not read its own result's tick. Conformance
  planned.

  1. Core supplies the native endpoint operations `valid`, `all_valid`,
     `modified`, `delta_value`, `removed_value`, `last_modified`,
     `invalidate`, `is_active`, `activate`, and `passivate`.
  2. `removed_value` takes a window (TYPE-11), and nothing else.
  3. `is_active(input)`, `activate(input)` and `passivate(input)` operate on
     direct temporal inputs. `is_active` is a boolean predicate in a handler
     condition. It reads the binding's current activity without setting a
     subscription or validity requirement. Core's endpoint contract says what
     each returns.
  4. `modified` and `valid` are selectors in a `when` header (TIME-3): there
     they are forms of the language, which set subscription and admission.
  5. None of `scheduled`, `modified`, and `valid` is hidden by a local, a
     parameter, or a generic parameter (UNIT-12).
  6. An ordinary parameter of a value function takes the payload in a hook. A
     temporal `fn` is not called there.
  7. A value function injects no capability and has no output or schedule of
     its own (FN-9).

  TIME-9a. **A connection given as an abstract struct.** A graph passes on
  the connection that it is given, whatever type it declares for it. A
  node has the type that it declares. So a `Round` given for a `Shape`
  stays a `Round` in a graph, and in a node it has the fields of `Shape`
  alone.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.shape_held

  abstract struct Shape { name: str }

  struct Round : Shape { radius: f64 }

  struct Square : Shape { side: f64 }

  abstract struct Mark { name: str }

  struct Dot : Mark { size: i64 }

  struct Cross : Mark { arms: i64 }

  fn by_graph(shape: Shape) -> Shape => shape

  fn by_node(shape: Shape) -> Shape {
      when modified(shape) { return delta_value(shape) }
  }

  fn complete(shape: Shape) -> bool {
      when modified(shape) { return all_valid(shape) }
  }

  fn whole(shape: Shape) -> atomic<Shape> {
      when all_valid(shape) {
          # expect-error(type, "type.mismatch")
          return shape
      }
  }

  fn count(book: dict<str, Shape>) -> i64 {
      when { return len(book) }
  }

  fn named(book: dict<str, Shape>, name: str) -> i64 {
      when {
          var found = 0
          for key, value in book {
              if value.name == name { found += 1 }
          }
          return found
      }
  }

  fn held(first: Round, second: Round) -> i64 =>
      count({"x": first, "y": second})

  fn dots(marks: set<Mark>) -> i64 {
      when {
          var found = 0
          for mark in marks {
              if mark is Dot { found += 1 }
          }
          return found
      }
  }

  const fn area(shape: Shape) -> f64 {
      if shape is Round { return 3.0 * shape.radius * shape.radius }
      return 0.0
  }

  fn radius(shape: Shape) -> f64 {
      let round: Round? = shape as Round
      if round != null { return round.radius }
      return 0.0
  }

  fn seen(round: Round) -> bool => complete(round)

  fn lifted(round: Round) -> f64 => area(by_graph(round))

  fn passed(round: Round) -> f64 => radius(by_graph(round))

  fn other(square: Square) -> f64 => radius(square)

  fn lost(round: Round) -> f64 => radius(by_node(round))

  fn alike(side: bool, first: Round, second: Round) -> f64 =>
      radius(if side { first } else { second })

  fn mixed(side: bool, round: Round, square: Square) -> f64 =>
      radius(if side { round } else { square })

  fn each(round: Round, square: Square) -> f64 {
      let shapes: list<Shape, 2> = [round, square]
      return radius(map(by_graph, shapes)[0])
  }

  fn moved(key: str, round: Round, square: Square) -> f64 {
      var book: dict<str, Shape> = {"x": round}
      book[key] = square
      return radius(book["x"])
  }

  fn moved_end(row: list<Shape>, round: Round, square: Square) -> f64 {
      var xs = row
      xs[0] = round
      xs[-1] = square
      return radius(xs[0])
  }

  fn fixed_end(row: list<Shape, 1>, square: Square) -> f64 {
      var xs = row
      xs[-1] = square
      return radius(xs[0])
  }

  test shape_held {
      let round = Round(name: "a", radius: 2.0)
      let square = Square(name: "b", side: 3.0)
      let book: dict<str, Shape> = {"x": round, "y": square}
      let marks: set<Mark> = {Dot(name: "a", size: 1), Cross(name: "b", arms: 4)}
      assert eval by_graph(shape: [round]) == [delta<Shape>(name: "a")]
      assert eval seen(
          round: [delta<Round>(radius: 2.0), delta<Round>(name: "a"), delta<Round>(radius: 5.0)]
      ) == [_, true, _]
      assert eval count(book: [book]) == [2]
      assert eval named(book: [book], name: ["b"]) == [1]
      assert eval held(
          first: [delta<Round>(radius: 2.0), delta<Round>(name: "a")],
          second: [delta<Round>(name: "b"), _]
      ) == [1, 2]
      assert eval dots(marks: [marks]) == [1]
      assert eval lifted(round: [round]) == [12.0]
      assert eval passed(round: [round, delta<Round>(radius: 5.0)]) == [2.0, 5.0]
      assert eval other(square: [square]) == [0.0]
      assert raises("struct.unknown") { eval lost(round: [round]) }
      assert eval alike(
          side: [true, false], first: [round], second: [Round(name: "b", radius: 5.0)]
      ) == [2.0, 5.0]
      assert raises("struct.unknown") {
          eval mixed(side: [true], round: [round], square: [square])
      }
      assert eval each(round: [round], square: [square]) == [2.0]
      assert raises("struct.unknown") {
          eval moved(key: ["x"], round: [round], square: [square])
      }
      assert raises("struct.unknown") {
          eval moved_end(row: [[round], [round, round]], round: [round], square: [square])
      }
      assert eval fixed_end(row: [[round]], square: [square]) == [0.0]
  }
  ```

  The trace of `by_graph` is of a `Shape`, so its `Round` publishes the
  `name` alone, and what is expected is a delta (TST-5). In `seen`,
  `radius` neither makes `shape` valid nor wakes `complete`. In `held`
  the entry `"x"` has at first a `radius` and no `name`, so in `count` it
  is not valid and its key is not counted. A set holds whole values, so in
  `dots` each member is the `Dot` or the `Cross` that it was.
  `by_node` gives a `Shape` and no more, so `lost` fails as its graph is
  built, and so does `mixed`, whose `if` chooses between two structs while
  the program runs. So does `moved`: the entry `"x"` is `square` while
  `key` is `"x"`, and `round` while it is another. `moved_end` fails too:
  `xs[0]` is `square` while `row` has one position, and `round` once it
  has two. In `fixed_end` it is always `square`, which is no `Round`.
  `each` reads the `round` that `by_graph` is given for the first
  position.

  1. **The struct of a connection** is settled where the graph is built:

     | Connection | Its struct |
     | --- | --- |
     | A graph's parameter or result, by way of a `capture` too (ERR-7), or a binding | That of the connection given |
     | An ordinary value that is wired as a connection (FN-3) | The value's own. A null has none |
     | A part of a struct, a tuple, a list or a dictionary that a graph puts together with no node (TYPE-5, EXPR-9), or writes by a member's name or at an index or a key that does not move | That of the connection given for the part |
     | What the write of a part leaves of the whole, `next` after `next.name = name` (GEN-21c) | The one that it had |
     | One selected while the program runs: by a temporal `if` or `switch`, by the index or the key of a read, where it moves, or as what core's `map` gives a child graph (CTRL-7) | The one that all it is selected from have, where they have one, and else its declared type. A missing `else` does not count, nor does an arm that is a null |
     | An entry or a position of what a write at a key or an index that moves leaves, `book["x"]` after `book[key] = shape` (GEN-21g) | As one selected from the connection given and from what the place had there, where it had one |
     | Any other: what a node gives, by a `ref` result too, a service, an `eval`'s trace, an entry of what a `map` with child graphs gives, a call of a mesh, or a call of a `dispatch`, whose result is settled by its declaration (GEN-39a, condition 4) | Its declared type |

     A key or an index *moves* where it is a connection. So does an ordinary
     index below zero of a list that grows, as in `xs[-1]`: it counts from
     the end of the list as it then is (GEN-21a, condition 4; core's IDX-7).
     After `xs[-1] = square` each position of `xs` is then `square` or what
     the place had there. An ordinary index below zero of a `list<V, N>` or
     a tuple is one position always, and does not move.

     A `map` over lists of a fixed size has no child graph. It is one call
     for each position (TIME-2), and the rows above hold of what each is
     given and gives: `map(by_graph, shapes)[0]` is `by_graph(shapes[0])`.

     A connection that is a null and no more, an ordinary `null` or a cast
     that gave one, has no struct: a test of it is false, a cast of it
     gives a null, and a lifted function is given the null.

  2. **In a graph** `x is S` and `x as S` ask that struct (EXPR-34), and a
     lifted value function takes the whole value, as `area` takes a
     `Round`. There is none to take where the struct of the connection, or
     of a child of it (TIME-9) at any depth, is an abstract one, or one
     of which a connection holds no ordinary value (TYPE-12), as a struct
     whose own declaration writes a window: the graph's building fails at
     that call (`struct.unknown`), but for the calls that condition 3
     admits, as `len(book)`. It fails so too at a test or a cast whose
     answer an abstract struct leaves open.
  3. **In a node** a tick, `valid`, `all_valid` and the delta are of the
     declared fields, and there is no value to read, since none is of an
     abstract struct alone (TYPE-3). A place that requires one (ERR-14)
     rejects (`type.mismatch`), and so does a test or a cast. A
     `Round(...)` that a node gives as a `Shape` publishes its `name`.

     A type *has a plain abstract struct in it* where it is one, `Shape`
     or `Shape?`, or where a child of it (TIME-9), at any depth, is one:
     a field, a position, an element or a dictionary's entry. A
     `dict<str, Shape>` has one, and so has a `Trade` with a field
     `what: Shape`. An `atomic`, a set, a window and a `result` have no
     children, and a dictionary's key is none. Each holds whole values,
     so there is none in `atomic<Shape>`, `set<Mark>`,
     `rolling_window<Shape, 2>`, `result<Shape, error>` or
     `dict<Mark, i64>`, and each is read as any other type is.

     Nor is there a value to read of an endpoint whose type has one, as of
     `book: dict<str, Shape>` or `trade: Trade`. A place that requires the
     whole rejects so too: `trade` given to a value function, `book` kept
     in a `state`, `book == other`. With `dict<str, atomic<Shape>>` and
     `what: atomic<Shape>` each is accepted.

     What asks for no whole value is admitted, under the guard that it
     needs of any other type:

     - A dictionary's keys and a list's size: core's `len(book)`,
       `keys(book)`, `has(book, key)` and `key in book`. They read no
       entry's value. So an entry that is valid and not all valid neither
       fails the call (TIME-1) nor holds it back (FN-11) in a graph that
       has no whole value to take (condition 2). Where there is one, as of
       a dictionary of `Round`s written out there, `len(book)` is lifted
       over it, and the call waits as FN-11 has it.
     - A `for` (CTRL-12) and a loop form (EXPR-17). What the loop binds
       for an entry, an element or a field is the child itself: in
       `for key, value in book`, `value` is `book[key]`, as after
       `let value = book[key]` (ERR-14). So `value.name` is read where it
       stands, `valid(value.name)` guards it, and `return delta_value(value)`
       publishes the entry's delta as `return delta_value(book[key])` does
       (TIME-7).
     - Of a nullable one, a `Shape?` or a `Trade?`, a field read through
       the nullable (TIME-9), and `shape == null`, in a graph too, which
       asks for the null alone.

     A key whose entry is not valid is left out, as it is from the whole
     value (TIME-1): `len` does not count it, `has` and `in` are false of
     it, and a loop has no pass for it. A list's position that has no
     value is counted, and a loop has a pass for it, as for a field that
     has none. A graph's `keys(book)` is core's node, and has every key
     that the dictionary has (core's SET-1).
  4. An `atomic<Shape>` carries its struct through graphs and nodes alike.
     A graph that has a `Round` makes it one by a node that declares the
     `Round`, `fn kept(round: Round) -> atomic<Round>`.

  Conformance planned.

  TIME-9b. **`valid` and `all_valid` of a type with children.** A *type with
  children* is one whose temporal form has children valid on their own
  (TYPE-9): a list, a tuple, a struct and a dictionary, and the nullable of
  one, `Quote?`, whose children are its V's. A set has none: it is a
  collection, as a list and a dictionary are (TIME-7, TYPE-6), and no type
  with children.

  1. `valid` of a type with children is true where any element, field or entry
     is valid: work is possible on a partly populated value. It admits no
     child's read.
  2. A published empty list or dictionary, or one that a delta naming no
     change makes valid (TIME-7), has no element and is valid. So is a
     published struct, tuple or `list<V, N>` that has no child.
  3. `all_valid` is true where every one is, by its own `valid`, one level
     deep, an optional child aside: one whose type is `T?`, or a field that
     TYPE-4 makes optional, is not asked. For a list of lists, each contained
     list is present and has a valid element or is a published empty list.
  4. `all_valid` is true of a valid one that has no child. `all_valid` of one
     that is not valid is false.
  5. `all_valid` admits the read of the whole and of every child, but for a
     child read whole as a struct, a tuple or a fixed list, or the nullable of
     one, which needs its own `all_valid` (TIME-1). So an unset `rows[0]` of a
     `list<Quote?, 2>` is not read as null under `all_valid(rows)`: its whole
     read needs `all_valid(rows[0])`.
  6. Any other optional child that is not valid and that the whole value keeps,
     a field, `order.note`, or a position the parent holds, `parts[1]` or
     `parts[i]`, is null when read as the child under `all_valid`, as it is in
     the whole value.
  7. An entry of a dictionary that is not valid is left out of the whole value
     (TIME-1), and a position past the end of an unsized list is not in it: a
     read of either is a read of a child that is not valid (ERR-14), whatever
     the child's type.
  8. A window is valid and all valid as TYPE-11 has it.

  TIME-9c. **The nullable of a type with children.** One that holds no null is
  valid and all valid as its V is, and what TIME-1, FN-11 and FN-12 say of a
  struct, a tuple, a list or a dictionary read whole or lifted, they say of
  the nullable of one: a `Quote?` whose `bid` alone is valid is valid and not
  all valid. One that holds a published null (TYPE-9) is valid and all valid,
  though no child of it is valid: read whole, it is that null.

  1. A value required of a child of it (ERR-14), `quote.ask` or `rows[i]`, is
     read through the nullable: the `Quote?` is read where a `Quote` is
     expected, and the null fails that read with `value.null` (ERR-12),
     whatever its place expects.
  2. No child is reached: the read is none of a child that is not valid
     (TIME-1) and takes none of ERR-14's forms.
  3. `all_valid(quote)` admits the read and proves no `Quote`. A test of
     `quote` against null proves one on the paths ERR-12 follows it along, and
     the read there does not fail; nor does one under `valid(quote.ask)`,
     since no child of a held null is valid.
  4. Given to `valid` or passed on as a connection, the child is an endpoint
     that is not valid, and nothing is read (TIME-1).
  5. When a parent publishes null, each previously valid child is invalidated
     (TYPE-9), which is that child's transition to invalid (TIME-3). At the
     node level, an active input bound to that child wakes a node subscribed
     to it (TIME-3, TIME-4) with no tick of the child, and `modified(child)`
     is false there (TIME-3).
  6. At the handler level, wake-up is distinct from admission and condition
     (TIME-3):

     | The handler | At that wake |
     | --- | --- |
     | Requires the child to be valid, by default validity or with `valid(child)` | It is not admitted |
     | Has `valid([])` and no `modified` selector | It is admitted to inspect the cleared endpoint: `valid(child)` is false |
     | Has `modified(child)` alone or as a top-level conjunct | That test evaluates to false, so its body does not run |

  TIME-9d. **What `all_valid` takes.** `all_valid` takes only a type with
  children or a window; another endpoint, a set's among them, is rejected
  (`endpoint.argument`).

  1. An input whose type names a type parameter is one only where its
     declaration makes it one:

     - by the declared type, `list<T, 2>`; or
     - by the `requires`: `S in struct`, `S in abstract struct`, `S == Quote`
       or `S is Shape` (GEN-3e) where the type on the right is one,
       `S has Quote` (GEN-59), or a
       membership whose every type is one.
  2. For `a: T` with nothing said of `T`, or with
     `requires T in {i64, Quote}`, `all_valid(a)` rejects where the body is
     declared, whatever a call gives (GEN-7, D1), and each instance is judged
     for the whole read that such a body cannot guard (GEN-7q).

  TIME-9e. **What an endpoint parameter is given.** A hook gives a fixed
  endpoint parameter or an entry of a native endpoint pack (FN-8) one of
  these:

  1. A temporal input of its node, a child of one (`parts[1]`, `quote.bid` or
     `parts[i]`), or `out`. TIME-14 proposes a child of `out` for a parameter
     that is not `var`, and for an entry of a pack.

  Beyond that:

  2. A parameter marked `var`, `var target: endpoint<T>`, takes `out` or a
     place in it and no input: the mark says the function writes the output
     (FN-15).
  3. An entry of the node's own temporal input pack designates that input when
     forwarded (FN-19).
  4. Binding an endpoint requires no validity guard. The native may use it
     during this synchronous call and must not retain it.
  5. A literal, an ordinary local or a computed payload given to a borrowed
     position rejects (`endpoint.argument`).
  6. A scalar given in composition to a temporal input is a connection that
     publishes once (FN-3). The hook may borrow that input with its own
     validity and tick history.

  TIME-9f. **A node's own result.** A node does not read its own result's
  tick. Whether the cycle has a delta, and what it is, is settled when the
  evaluation ends (TIME-7).

  1. So `delta_value` and `modified` reject for `out` and for a place in it
     (`out.tick_read`), in a handler's condition, in its body and in `stop`,
     and `removed_value` of a window that is `out` or a place in it rejects
     with them.
  2. A read rejected with `out.tick_read` has that code alone, whatever its
     guard or place. The admission checks (TIME-1, TIME-4, TIME-5) and the
     checks on the place of a window's `delta_value` or `removed_value`
     (TYPE-11) apply only to reads the endpoint otherwise permits.
  3. `out` of a `ref` result is no exception for `modified`. `delta_value` of
     it or of a place in it, and `removed_value` of a window that is a child
     of it, reject as FN-16 has them (`ref.read`): a reference has no delta in
     any evaluation.
  4. `last_modified(out)` is not moved by the writes of the evaluation that
     reads it.
  5. `out`, a part of it, `valid(out)` and `all_valid(out)` read what the
     writes so far have made.

  TIME-9g. **`scheduled()`** is the handler selector for a wake by the node's
  scheduler or alarm.

  1. In a node that injects `scheduler` it is the scheduler's
     `is_scheduled_now` (core's capability contract): a wake asked of the
     scheduler is due in this evaluation, whether or not a temporal input has
     ticked. It stays true for the rest of the evaluation after `un_schedule`
     or `reset` in it.
  2. In a node that injects `alarm` it holds where the node is evaluated and
     no temporal input has woken it, by a tick or by an active input's
     transition to invalid (TIME-3, TIME-11).
  3. A node that injects neither rejects it (`inject.no_scheduler`), and so do
     `start` and `stop` (`scheduled.lifecycle`).

  Codes, each with its primary location:

  - `endpoint.argument`: a fixed endpoint parameter or a borrowed pack entry
    given what is no temporal input of its function, no child of one, and
    neither `out` nor a place in it (FN-15), or `all_valid` given neither a
    type with children, or the nullable of one, nor a window; the argument.
  - `inject.no_scheduler`: the selector.
  - `scheduled.lifecycle`: the selector.
  - `out.tick_read`: the argument. Of a `ref` result it is the code of
    `modified` alone: `delta_value` of its `out` or of a place in it, and
    `removed_value` of a window that is a child of it, are `ref.read` (FN-16).

- **TIME-10.** A reference is a temporal value whose payload is a designation:
  the endpoint it points at. A node that returns one picks which endpoint its
  readers follow. What the endpoint of a `ref` parameter publishes does not
  wake the node.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.references

  fn pick(flag: bool, ref low: f64, ref high: f64) -> ref f64 {
      when modified(flag) {
          if flag { return high }
          return low
      }
  }

  fn follow(value: f64) -> f64 {
      when { return value }
  }

  fn picked(flag: bool, bid: f64, ask: f64) -> f64 =>
      follow(pick(flag, bid, ask))

  test references {
      assert eval picked(
          flag: [false, _, true, _],
          bid: [1.0, 2.0, _, 9.0],
          ask: [5.0, _, _, 6.0]
      ) == [1.0, 2.0, 5.0, 6.0]
      assert eval picked(
          flag: [true, true, false, _],
          bid: [1.0, _, _, 4.0],
          ask: [2.0, _, _, _]
      ) == [2.0, _, 1.0, 4.0]
  }
  ```

  `picked` gives `pick` the connections `bid` and `ask`, of `f64`, which its
  `ref` parameters designate (FN-16), and `follow` is an ordinary reader of the
  result. The first trace:

  | Cycle | `pick` designates | `follow` reads |
  | --- | --- | --- |
  | 1 | `bid` | 1.0 |
  | 2 | `bid`, and is not evaluated | The 2.0 that `bid` publishes |
  | 3 | `ask` | The 5.0 that `ask` holds, though `ask` is silent |
  | 4 | `ask`, and is not evaluated | The 6.0 that `ask` publishes. The 9.0 of `bid` no longer reaches it |

  In the second trace, the return of cycle 2 gives the result the designation
  it holds, and `follow` observes nothing. Where `low` holds no reference as
  `flag` publishes false, `pick` still runs and returns it, and `follow` is not
  valid until `pick` returns a parameter that holds one (FN-16).

  Deliberate rejections: `pick(flag, "a", ask)`, a `str` where an `f64` is
  taken (`type.mismatch`); and `return low + 1.0` in `pick`, a read of a `ref`
  parameter's value (`ref.read`, FN-16). Conformance planned.

  1. The rules of a temporal value hold of a `ref` parameter and of a `ref`
     result (FN-16) as of any other, and what this rule and FN-16 say
     otherwise is all that is their own.
  2. Two conversions are a reference's own. A connection given to a `ref`
     parameter becomes the designation of that connection's endpoint. A `ref`
     result given to an ordinary reader binds the reader to the endpoint
     designated, which it then observes in place of the reference.
  3. A `ref` result given alone to a `ref` parameter gives its current
     designation, which a node that returns the parameter samples (FN-16).
  4. The endpoint of a list, a tuple, a struct or a dictionary that a graph
     builds from connections with no node (EXPR-9, EXPR-8, TYPE-5) is that
     whole: a reference to it keeps the whole, and its readers follow each
     part. Where a part is a `ref` result, readers of that part follow the
     endpoint the result currently designates, and follow the new one when
     that changes.
  5. The *empty designation* is a reference that designates nothing
     (TIME-10e).
  6. The language fixes what the use of a reference produces, the ticks that
     reach a reader and what wakes a node, and not how a reference is carried
     between them.

  TIME-10a. **An ordinary reader.** A reader of a `ref` result is an ordinary
  input given that result, one that is no `ref` parameter. It observes the
  endpoint designated as if wired to it: it is valid where that endpoint is,
  and ticks where that endpoint publishes.

  1. Where the result comes to designate another endpoint, the reader observes
     that one from that cycle. It ticks there with the value that endpoint
     holds, whether or not the endpoint publishes in that cycle, and with the
     delta that CTRL-13 gives a sample: the one from what the reader held
     before the cycle to what it holds now, with what it lost as removed.
  2. Where the endpoint holds none, the reader is not valid, and is silent,
     until the endpoint publishes, as the endpoint itself is not valid until
     then.
  3. A publication of the endpoint left behind no longer reaches it.
  4. Where the result is given the empty designation (FN-16), an ordinary
     reader is not valid and gets no tick until the result is given a live
     designation.
  5. Where the result is given the live designation it holds, that gives the
     reader no tick: it goes on observing the endpoint, a publication of it in
     that cycle included.

  TIME-10b. **A child that a key or an index selects.** An ordinary reader
  observes a child selected by core's temporal candidate as it observes a
  designated endpoint (GEN-21a).

  1. For structural dictionaries and growing lists this holds whether the key
     or index is constant or is itself a connection. For fixed lists it holds
     when the index is a connection.
  2. An invalid key or index, a missing key or an index outside a growing list
     gives the empty designation.
  3. A selection has its first designation in the cycle in which its own graph
     starts, whether or not the key, the index or the collection has
     published. That is the child selected in that cycle, with no empty
     designation before it, or the empty designation where none is selected.
  4. Once the designation is empty, a publication of the key, the index or the
     collection that still selects no child leaves it as it is, and is quiet.
  5. Neither condition 3 nor condition 4 holds of an index that is a
     connection and is outside a `list<V, N>`: it fails the read in each such
     cycle, the one in which the graph starts included (GEN-21b).
  6. A selection's designation can change when the key or index changes or
     becomes valid, when a dictionary entry appears or reappears, or when a
     growing list brings an index into bounds or shifts it to another
     position, as with `xs[-1]` when `xs` grows.
  7. Setting or clearing the value of an in-bounds list position does not by
     itself change the designation (TIME-1).

  TIME-10c. **The first tick from an endpoint.** When a selection or a `ref`
  result first designates an endpoint or changes to it from another endpoint
  or the empty designation, the reader ticks with its held state if the
  endpoint is valid, with that same delta (TIME-10a, condition 1).

  1. The reader samples every valid window at any depth in that state, whether
     it observes the endpoint itself or projects a child (TYPE-11, FN-16).
  2. While the reader follows the same endpoint, an ordinary arrival that
     makes a window valid keeps its delta. The window may be the endpoint
     itself or a child at any depth.

  TIME-10d. **A `ref` parameter in its node.** There a `ref` parameter is
  passive to what it designates: a publication of that endpoint does not wake
  the node and satisfies no test of the parameter.

  1. The endpoint operations given the parameter (FN-16) observe the
     reference, not the endpoint: `valid` of a `ref` parameter is whether a
     reference is present, whatever the endpoint it designates holds, and
     nothing of that endpoint is seen through it.
  2. One that holds no reference does not hold back the default admission
     (TIME-3): a handler that writes no validity selector is admitted by the
     validity of the node's other inputs, and a `return` of the parameter
     there gives the result the empty designation (FN-16).

  TIME-10e. **The empty designation, and no reference.**

  | The result | `valid` of a `ref` parameter given it |
  | --- | --- |
  | Is given the empty designation: it is valid as a reference | True |
  | Was never written, or was left invalid by `invalidate(out)` (core's END-11): it holds no reference | False |

  TIME-10f. **A change of the designation, and expiry.** An *active `ref`
  follower* is a node whose `ref` parameter is active, as `when modified(low)`
  makes it (TIME-3).

  1. The first publication of a designation wakes an active `ref` follower
     once, as does a change to another designation, and a repeat of the live
     designation already held is quiet.
  2. A handler of such a follower that returns the parameter has its readers
     follow each change of what the parameter designates (FN-16).
  3. Saved routes do not extend an expired child lifetime.
  4. Expiry of a designated endpoint is not a write and gives an active `ref`
     follower no wake by itself.
  5. After the designated endpoint expires, the first write of the result,
     whether of the empty designation or of the expired designation, is a
     change from what was published. It wakes an active `ref` follower once
     and satisfies `modified` on that parameter, while an ordinary reader is
     not valid and gets no tick.
  6. Later writes of the same are repeats, giving neither an active `ref`
     follower a wake nor an ordinary reader a tick.
  7. Structural child membership, child validity, and child publications are
     separate observations supplied by core.

Accepted illustration, complete module:

```hgl
module examples.handlers

fn manual_forward(value: i64) -> i64 {
    inject out
    when valid([]) {
        if valid(value) { return value }
        invalidate(out)
    }
}

fn guarded_forward(value: i64) -> i64 {
    inject out
    when modified(value) { return value }
    when valid([]) { invalidate(out) }
}

fn last_seen(value: i64) -> i64 {
    state last: i64 = 0
    when { return value }
    stop {
        if valid(value) { last = value }
    }
}
```

Both forwarders publish each value and clear their output when the active
input becomes invalid. In `manual_forward`, `when valid([])` admits both
wakes and the body checks validity. In `guarded_forward`, a publication
satisfies `modified(value)` and the first handler returns. On invalidation,
that guard is false and the second handler clears the output.
Deliberate rejections: replacing `if valid(value) { return value }` in
`manual_forward` with `return value + 1`, an unguarded payload read under
manual admission (`payload.unguarded`);
`valid(value + 1)`, which names no input (`endpoint.argument`); a `let`
beside the `when` (`node.statement`); and a `start` that reads or writes
`out` (`out.lifecycle`). In `last_seen` the `stop` reads `value` under its
guard (TIME-5); `stop { last = value }` is an unguarded read
(`payload.unguarded`), and `start { last = value }` reads an input where
none has a value (`input.lifecycle`).
Conformance planned.

Accepted illustration, complete module, the validity of types with children (TIME-9):

```hgl
module examples.collection_validity

struct Quote {
    bid: f64
    ask: f64
}

fn spread(quote: Quote) -> f64 {
    when all_valid(quote) { return quote.ask - quote.bid }
}

fn has_quote(quote: Quote) -> bool {
    when valid([]) { return valid(quote) }
}

fn ask_or_zero(quote: Quote) -> f64 {
    when {
        if valid(quote.ask) { return quote.ask }
        return 0.0
    }
}

struct Order {
    price: f64
    note: str?
}

const fn label(order: Order) -> str {
    let note = order.note
    if note == null { return "plain" }
    return note
}

fn labelled(order: Order) -> str {
    when all_valid(order) { return label(order) }
}

fn noted(order: Order) -> bool {
    when all_valid(order) { return valid(order.note) }
}
```

Once the bid alone has published, `valid(quote)` is true and
`all_valid(quote)` false: `has_quote` publishes true, `ask_or_zero`
publishes 0.0, and `spread` stays silent. When the ask publishes, `spread`
runs and `ask_or_zero` publishes the ask. Deliberate rejections:
`all_valid` given an `f64` input (`endpoint.argument`); and
`when { return quote.ask - quote.bid }`, or `ask_or_zero` without its
`if`, where the default admission, `valid(quote)`, admits no field
(`payload.unguarded`).

Once `price` alone has published, `all_valid(order)` is true, since `note`
is optional: `labelled` reads the order whole, with `note` null, and
publishes `"plain"`, and `noted` publishes false. Under the same header,
`return order.note` in a function of a `str?` result reads the child
alone, and publishes null there too. A published null `note`
leaves the whole value as it was, and `noted` publishes true: `valid` of
the child tells the null from none. A dictionary or an unsized list would
need only `valid` to be read whole: a `dict<str, i64>` whose entry for
`"a"` holds 1 and whose entry for `"b"` is not valid reads whole as
`{"a": 1}`. Deliberate rejections: `labelled` with
`when { return label(order) }`, a function of an `atomic<Quote>` result
with `when { return quote }`, and a function of a `Quote` result with
`when { return quote }`: whole reads that the default admission, `valid`
alone, does not admit (`payload.unguarded`, TIME-7). A function of a
`Quote` result with `when modified(quote) { return delta_value(quote) }`
is accepted: it publishes `quote`'s delta and reads nothing whole
(TIME-7). Once the bid alone has published it publishes that bid, as
`delta<Quote>(bid: 1.0)` for a bid of 1.0, and its result is valid and
not all valid, as `quote` is. Conformance planned.

Accepted illustration, bounded fragment, the nullable of a type with
children (TYPE-9, TIME-9):

```hgl
struct Quote {
    bid: f64
    ask: f64
}

const fn ask_or(quote: Quote?) -> f64 {
    if quote == null { return -1.0 }
    return quote.ask
}

fn asked(quote: Quote?) -> f64 => ask_or(quote)

fn bid_seen(quote: Quote?) -> bool {
    when modified(quote) { return valid(quote.bid) }
}

fn whole(quote: Quote?) -> bool {
    when modified(quote) { return all_valid(quote) }
}

fn ask_read(quote: Quote?) -> f64 {
    when all_valid(quote) { return quote.ask }
}

fn ask_tested(quote: Quote?) -> f64 {
    when all_valid(quote) {
        if quote == null { return -1.0 }
        return quote.ask
    }
}

fn bid_cleared(bid: f64) -> bool {
    when valid([]) { return valid(bid) }
}

fn bid_held(bid: f64) -> f64 {
    when { return bid }
}

fn watch_bid(quote: Quote?) -> bool => bid_cleared(quote.bid)

fn read_bid(quote: Quote?) -> f64 => bid_held(quote.bid)
```

Each is given
`quote: [delta<Quote>(bid: 1.0), delta<Quote>(ask: 3.0), null, delta<Quote>(ask: 4.0), delta<Quote>(bid: 2.0)]`.

| Cycle | `quote` holds | `bid_seen` | `whole` | `asked` | `watch_bid` | `read_bid` |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `bid` alone | true | false | `_` | true | 1.0 |
| 2 | `bid` and `ask` | true | true | 3.0 | `_` | `_` |
| 3 | A null | false | true | -1.0 | false | `_` |
| 4 | `ask` alone | false | false | `_` | `_` | `_` |
| 5 | `bid` and `ask` | true | true | 4.0 | true | 2.0 |

In the first cycle the `Quote?` is valid and not all valid, so `ask_or`
is not invoked (FN-11). The null of the third is a whole value, and
`ask_or` is given it. It leaves neither child valid, so the `ask` of the
fourth cycle stands alone, and the `bid` of the first is not read
again.

The header of `ask_read` and of `ask_tested`, `all_valid(quote)`, is
true in the second, third and fifth cycles. `ask_read` publishes 3.0 and
then, in the third cycle, reads `ask` through the null: its node fails
with `value.null`, as `ask_or` without its test would, and not with
`value.unset_read`. A `let ask: f64? = quote.ask` there fails the same
way: null is no form of this read. `ask_tested` publishes
`[_, 3.0, -1.0, _, 4.0]`, as `asked` does: after its test `quote` is a
`Quote`. `bid_seen` gives `quote.bid` to `valid`, which reads nothing,
and publishes false in the third cycle. In that same cycle the null
invalidates `quote.bid` (TYPE-9): `bid_cleared`, whose active input
`bid` is bound to `quote.bid`, wakes on the transition to invalid with no
tick of `quote.bid` and `modified(bid)` false (TIME-3), is admitted by
`valid([])`, and publishes false; `bid_held`, whose handler requires
`bid` to be valid by default admission, wakes and is not admitted, so
`read_bid` stays silent. Conformance planned.

Accepted illustration and deliberate rejection, complete module, an optional
child that is a struct, read whole (TIME-1, TIME-9):

```hgl
module examples.nullable_rows

struct Quote {
    bid: f64
    ask: f64
}

fn cleared(rows: list<Quote?, 2>) -> bool {
    when all_valid(rows[0]) {
        var held: Quote? = rows[0]
        return held == null
    }
}

fn unset(rows: list<Quote?, 2>) -> bool {
    when all_valid(rows) {
        # expect-error(phase, "payload.unguarded")
        var held: Quote? = rows[0]
        return held == null
    }
}
```

`cleared` publishes true while `rows[0]` holds a published null, false while
both its fields have a value, and nothing while its `bid` alone is valid.
`all_valid(rows)` does not ask `rows[0]`, an optional child, and does not
admit its whole read. With a `const i: i64` parameter and `rows[i]` in place
of `rows[0]`, `unset` is accepted, and fails when it runs while that child is
not all valid (`value.unset_read`). Conformance planned.

Accepted illustration, complete module, a node that publishes when the graph
starts (TIME-7):

```hgl
module examples.first_tick

fn counted(value: i64) -> i64 {
    state seen: i64 = 0
    inject scheduler
    start { schedule(scheduler, 0s) }
    when scheduled() && valid([]) { return seen }
    when modified() {
        seen += 1
        return seen
    }
}
```

`start` schedules the node and writes nothing: a zero duration in `start`
asks for a wake at the start (TIME-8). The first evaluation is the scheduled
one, which publishes 0: the graph is connected by then, and the publication
is a tick like any other. `valid([])` admits that handler before `value` has
published; it reads no input, so it needs no guard. Deliberate rejection:
`schedule(scheduler, 0s)` in a `when`, where a delay is more than zero
(TIME-8, `schedule.duration_bounds`). Conformance planned.

Accepted illustration, complete module, a delta that names no change
(TIME-7):

```hgl
module examples.empty_deltas

fn publish_members(step: i64) -> set<i64> {
    inject out
    when {
        if step == 0 { return delta<set<i64>>() }
        if step == 1 { return {,} }
        if step == 2 { return delta<set<i64>>(added: {1,}) }
        invalidate(out)
    }
}

fn woken(members: set<i64>) -> bool {
    when valid([]) { return valid(members) }
}

fn watched(step: i64) -> bool => woken(publish_members(step))
```

`woken` publishes `valid(members)` at each wake. With `step` publishing 0,
0, 1, 2, 0, 3, 0 over seven cycles:

| Cycle | `step` | Written to the set | The set after it | Tick | `watched` |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | `delta<set<i64>>()`, where it is not valid | Valid and empty | Yes: it is made valid | true |
| 2 | 0 | `delta<set<i64>>()`, where it is valid | Empty | No: nothing changes | `_` |
| 3 | 1 | `{,}`, a whole value, where it is valid and empty | Empty | No: nothing changes | `_` |
| 4 | 2 | `delta<set<i64>>(added: {1,})` | `{1,}` | Yes | true |
| 5 | 0 | `delta<set<i64>>()`, where it is valid | `{1,}` | No | `_` |
| 6 | 3 | An invalidation, which wakes `woken` (TIME-3) | Not valid | No | false |
| 7 | 0 | `delta<set<i64>>()`, where it is not valid | Valid and empty | Yes | true |

So `eval watched(step: [0, 0, 1, 2, 0, 3, 0])` is
`[true, _, _, true, _, false, true]`. A `list<i64>` written
`delta<list<i64>>()`, and a `dict<str, i64>` written
`delta<dict<str, i64>>()`, tick alike after whole invalidation. A list
published as `[10, 20]` and then given `removed: {0, 1}` still has two
positions. A subsequent empty delta is silent. Publishing `[]` then drops
both positions and wakes a subscriber with a valid empty list.
The `Quote` above written
`delta<Quote>()` sets no field: one that is not valid stays so, and
nothing ticks. Conformance planned.

Accepted illustration and deliberate rejections, complete module, several
writes in one evaluation and a write after an `invalidate` (TIME-7):

```hgl
module examples.write_after_invalidate

fn cleared(step: i64) -> i64 {
    inject out
    when {
        invalidate(out)
        # expect-error(phase, "out.write_after_invalidate")
        out = step
    }
}

fn cleared_ref(step: i64, ref low: i64) -> ref i64 {
    inject out
    when modified(step) {
        invalidate(out)
        # expect-error(phase, "out.write_after_invalidate")
        return low
    }
}

fn gated(step: i64, clear: bool) -> i64 {
    inject out
    when {
        if clear { invalidate(out) }
        out = step
    }
}

fn replaced(step: i64) -> dict<str, i64> {
    inject out
    when {
        if step == 1 { return {"a": 9, "b": 9} }
        return {"a": 1}
    }
}

fn churned(step: i64) -> set<i64> {
    inject out
    when {
        if step == 1 { return {1,} }
        out = delta<set<i64>>(added: {2, 3})
        out = delta<set<i64>>(removed: {1, 2})
    }
}

fn regained(step: i64) -> set<i64> {
    inject out
    when {
        if step == 1 { return {,} }
        out = delta<set<i64>>(added: {2,})
        out = delta<set<i64>>(removed: {2,})
        out = delta<set<i64>>(added: {2,})
    }
}

test write_after_invalidate {
    assert eval gated(step: [1, 2], clear: [false, false]) == [1, 2]
    assert raises("value.write_after_invalidate") {
        let got = eval gated(step: [1], clear: [true])
    }
    assert eval replaced(step: [1, 2]) == [{"a": 9, "b": 9}, delta<dict<str, i64>>(updated: {"a": 1}, removed: {"b",})]
    assert eval churned(step: [1, 2, 3]) == [{1,}, delta<set<i64>>(added: {3,}, removed: {1,}), _]
    assert eval regained(step: [1, 2]) == [{,}, delta<set<i64>>(added: {2,})]
}
```

`cleared` rejects: every path to its write passes the `invalidate`.
`cleared_ref` rejects for the same reason. Even where `low` holds no
reference, the `return` writes the empty designation (TIME-10).
`gated` is accepted, and its write fails in a cycle in which `clear` is
true. `replaced` is what a node writes in place of an invalidation and a
write: the new value whole, which is published as its change from what
the result holds. `churned` writes twice in a cycle:

| Cycle | The set before | The two writes | The set after | The cycle's delta |
| --- | --- | --- | --- | --- |
| 2 | `{1,}` | 2 and 3 added; 1 and 2 removed | `{3,}` | 3 added and 1 removed. Nothing of 2 |
| 3 | `{3,}` | 2 added, 3 held; 2 removed, 1 not held | `{3,}` | None: no tick |

`regained` writes three times in cycle 2: the empty set is given 2,
loses it and is given it again. The set did not hold 2 before and holds
it after, so the cycle's delta adds 2.

Conformance planned.

Accepted illustration and deliberate rejections, complete module, a
node's reads of its own result (TIME-9):

```hgl
module examples.own_tick

fn book(step: i64) -> dict<i64, i64> {
    inject out
    when {
        out = delta<dict<i64, i64>>(updated: {8: step})
        # expect-error(phase, "out.tick_read")
        if modified(out) { out = delta<dict<i64, i64>>(removed: {8,}) }
    }
}

fn changed(step: i64) -> dict<i64, i64> {
    inject out
    when {
        out = delta<dict<i64, i64>>(updated: {8: step})
        # expect-error(phase, "out.tick_read")
        return delta_value(out)
    }
}

struct Quote {
    bid: i64
    prices: rolling_window<i64, 2>
}

fn reads(quote: Quote, ref low: Quote) -> Quote {
    inject out
    start {
        # expect-error(phase, "input.lifecycle")
        let from_input: i64 = removed_value(low.prices)
        # expect-error(phase, "out.lifecycle")
        let from_output: i64 = removed_value(out.prices)
    }
    when {
        # expect-error(phase, "out.tick_read")
        let d: result<i64, error> = delta_value(out.prices)
        # expect-error(phase, "ref.read")
        let old: i64 = removed_value(low.prices)
        # expect-error(phase, "payload.unguarded")
        let incoming: result<i64, error> = delta_value(quote.prices)
        # expect-error(phase, "payload.unguarded")
        let price: i64 = quote.bid
    }
}

fn raised(step: i64) -> i64 {
    inject out
    when {
        out = step
        if valid(out) { out = out + 1 }
    }
}

fn stamp(step: i64) -> bool {
    inject out
    when {
        let before = last_modified(out)
        out = true
        return last_modified(out) == before
    }
}

test own_tick {
    assert eval raised(step: [1, 2]) == [2, 3]
    assert eval stamp(step: [1, 2]) == [true, true]
}
```

`book` and `changed` read the tick of their own result between two
writes, and reject. In `reads`, the two reads in `start` reject with
their lifecycle codes alone (TIME-5, TIME-7). In the handler,
no guard can admit `delta_value(out.prices)`
(TIME-9), and no `result` place can admit `removed_value(low.prices)`
(FN-16). Only the reads of `quote.prices` and `quote.bid` reject for lack
of a guard (TIME-1).

`raised` reads `out` after its write, when it holds `step`, and the cycle
publishes `step + 1` once. In `stamp` the write does not move
`last_modified(out)`, so the two reads are equal in each cycle.
Conformance planned.

Accepted illustration (TIME-8), bounded node in a real-time run with
one input tick and time for another cycle. The run logs the dropped wake
and `again` stays silent. Conformance planned.

```hgl
fn again(x: i64) -> bool {
    inject scheduler, clock
    when scheduled() { return true }
    when modified(x) {
        schedule(scheduler, clock.evaluation_time, on_wall_clock: true)
    }
}
```

Accepted illustration, complete module, a wake that lands with an input's
tick (TIME-9):

```hgl
module examples.sampled

fn sampled(price: f64, const every: duration = 1s) -> f64 {
    state last: f64 = 0.0
    inject scheduler
    start { schedule(scheduler, every) }
    when modified(price) && valid(price) {
        last = price
    }
    when scheduled() {
        schedule(scheduler, every)
        return last
    }
}
```

`price` publishes 10.0 at 0.4s and 11.0 at 1s, where the first wake is due.

| Evaluation | `last` | `scheduled()` | Published |
| --- | --- | --- | --- |
| 0.4s | 10.0 | False | Nothing |
| 1s | 11.0 | True: the wake is due, and `price` has ticked too | 11.0, and the next wake is asked for |
| 2s | 11.0 | True | 11.0, and the next wake is asked for |

The wake at 2s does not run the first handler, which `price` wakes. Had
`price` published nothing by 1s, the wake there would still run the second
handler, whose header is `scheduled()` alone and requires no input to be
valid, and publish 0.0.

With `inject alarm` in place of `inject scheduler`, `scheduled()` is false
at 1s, where `price`, which wakes the node, has ticked: nothing is
published, and no further wake is asked for. Deliberate rejections:
`when scheduled()` in a node that injects
neither (`inject.no_scheduler`), and `scheduled()` in `start` or `stop`
(`scheduled.lifecycle`). Conformance planned.

Accepted illustration, complete module, the selectors of a `when` header
(TIME-3):

```hgl
module examples.selectors

fn default_sum(a: f64, b: f64) -> f64 {
    when { return a + b }
}

fn explicit_sum(a: f64, b: f64) -> f64 {
    when modified(a, b) && valid(a, b) { return a + b }
}

fn on_a(a: f64, b: f64) -> f64 {
    when modified(a) { return a + b }
}

fn while_a_valid(a: f64, b: f64) -> f64 {
    when valid(a) { return a }
}

fn first_given(args: ...f64) -> f64 {
    when valid(args[0]) { return args[0] }
}

fn latest_a(a: f64, b: f64) -> f64 {
    when modified(a) && valid([]) { return a }
}

fn sum_or_zero(a: f64, b: f64) -> f64 {
    when valid([]) {
        if valid(a) && valid(b) { return a + b }
        return 0.0
    }
}

fn running_sum(a: f64, b: f64) -> f64 {
    inject out
    when !valid(out) { return a + b }
    when valid(out) { return out + a + b }
}

fn sampled(a: f64, const every: duration = 1s) -> f64 {
    inject scheduler
    start { schedule(scheduler, every) }
    when modified([]) && valid([]) {
        schedule(scheduler, every)
        if valid(a) { return a }
    }
}

fn later(a: f64, const after: duration = 1s) -> f64 {
    inject scheduler
    when modified(a) { schedule(scheduler, after) }
    when modified([]) { return a }
}

@suppress_warning("node.no_activation")
fn dormant(a: f64) {
    when modified([]) { }
}
```

With `a` publishing 1.0, nothing, 3.0 and `b` publishing nothing, 10.0, 20.0
over three cycles, each input keeping its value while it is silent:

| Function | Header | Publishes | Why |
| --- | --- | --- | --- |
| `default_sum`, `explicit_sum` | None; `modified(a, b) && valid(a, b)` | Nothing, 11.0, 23.0 | Both inputs are valid from the second cycle, and at least one publishes in each cycle |
| `on_a` | `modified(a)` | Nothing, nothing, 23.0 | `b` cannot wake it; validity is the default, both inputs |
| `while_a_valid` | `valid(a)` | 1.0, 1.0, 3.0 | Subscription is the default, so `b` wakes it while `a` holds 1.0 |
| `first_given`, of `a` and `b` | `valid(args[0])` | 1.0, 1.0, 3.0 | An entry of the pack is an input, so the header requires `a` alone, as `while_a_valid`'s does |
| `latest_a` | `modified(a) && valid([])` | 1.0, nothing, 3.0 | `b` cannot wake it and nothing is required valid; `modified(a)` guards the read of `a` (TIME-4) |
| `sum_or_zero` | `valid([])` | 0.0, 11.0, 23.0 | Nothing is required of the inputs, and the body guards each read |
| `running_sum` | `!valid(out)`; `valid(out)` | Nothing, 11.0, 34.0 | Neither header names an input, so validity is the default, both inputs; `valid(out)` is a condition, and chooses the handler |

`sampled` subscribes to no input: `a` is passive for it. Its scheduler,
which `start` sets going, is all that wakes it, and every wake asks for the
next: it requires no input to be valid, so a wake before `a` has published
still does. Once a second it publishes the value `a` holds, whether or not
`a` has ticked, and nothing while `a` is invalid. In its body `modified([])`
is a bool, and true at every wake, one where `a` has ticked included: its
header selects it. In the body of a handler whose header is `scheduled()`,
it is false at a wake where `a` has ticked. With `inject alarm` in
place of `inject scheduler`, `sampled` publishes the same: `a` is passive,
so a wake that lands with its tick is the alarm's, and runs the handler,
which asks for the next (TIME-11). With `activate(a)` in that body as
well, `a` is active from the first wake on: a tick of `a` wakes the node,
that evaluation is `a`'s and runs no handler, and where the tick lands
with the wake no further wake is asked for (TIME-11). `later` has no
`start`: it asks for
its wake in the handler `a` wakes, so its `modified([])` handler is not
dormant, and nothing is warned of. A second after each tick of `a` it
publishes the value `a` then holds, where `a` is still valid. With
`scheduled()` in place of `modified(a)` it is warned of: that handler
runs only at a wake already asked for, and nothing asks for the first.
With `modified(a) && false` there it is not warned of, though that body
never runs and the handler is dormant: the header's selectors alone are
read.
`dormant`
takes its input and does nothing with it: no input wakes it and it has no
scheduler, so its handler is dormant. It is a sink all the same and keeps
the node that gives `a` in the graph, as core's `null_sink` does (FN-3). That
is what it is for, and it acknowledges the warning. Without the annotation
it is warned of (`node.no_activation`) and still accepted, as `sampled`
would be with no `start`: its one use of the scheduler is then in the handler
the wake would run. Deliberate
rejections: in `while_a_valid`, `return a + b`, a read of `b` that neither
the header requires nor a guard proves (`payload.unguarded`); in
`first_given`, `return args[1]`, a read of the entry the header does not
name (`payload.unguarded`); in
`latest_a`, `modified(a, b)` in place of `modified(a)`, which holds where
either has published and guards neither (`payload.unguarded`); in
`running_sum`, `when valid(out) && valid([])` over the same body, where
nothing is required of the inputs and no guard proves `a` or `b`
(`payload.unguarded`); and
`modified([a, b])` and `valid([a, b])`, where the inputs are named as
arguments. Conformance planned.

Accepted illustration and deliberate rejections, complete module, a guard
where paths meet and a guard by a name that holds the endpoint (TIME-4):

```hgl
module examples.guard_paths

fn priced(quote: f64, retail: bool) -> f64 {
    when valid(retail) {
        if retail {
            if !valid(quote) { return 0.0 }
        } else {
            if !valid(quote) { return -1.0 }
        }
        return quote
    }
}

fn second(parts: list<f64, 2>, strict: bool) -> f64 {
    when valid(strict) {
        if strict {
            if !all_valid(parts) { return 0.0 }
        } else {
            if !valid(parts[1]) { return -1.0 }
        }
        return parts[1]
    }
}

fn held(parts: list<f64, 2>) -> f64 {
    when {
        let entry = parts[1]
        if valid(parts[1]) { return entry }
        let first = parts[0]
        if valid(first) { return parts[0] }
        return 0.0
    }
}

fn one_path(quote: f64, retail: bool) -> f64 {
    when valid(retail) {
        if retail {
            if !valid(quote) { return 0.0 }
        }
        # expect-error(phase, "payload.unguarded")
        return quote
    }
}

fn other_child(parts: list<f64, 2>, strict: bool) -> f64 {
    when valid(strict) {
        if strict {
            if !valid(parts[0]) { return 0.0 }
        } else {
            if !valid(parts[1]) { return -1.0 }
        }
        # expect-error(phase, "payload.unguarded")
        return parts[1]
    }
}

fn in_a_loop(quote: f64, tries: list<i64>) -> f64 {
    when valid(tries) {
        for attempt in tries {
            if !valid(quote) { return 0.0 }
        }
        # expect-error(phase, "payload.unguarded")
        return quote
    }
}

test guards_where_paths_meet {
    assert eval priced(quote: [_, _, 5.0], retail: [true, false, _]) == [0.0, -1.0, 5.0]
    assert eval second(parts: [delta<list<f64, 2>>(updated: {0: 1.0}), delta<list<f64, 2>>(updated: {1: 2.0})], strict: [true, _]) == [0.0, 2.0]
    assert eval second(parts: [delta<list<f64, 2>>(updated: {0: 1.0}), delta<list<f64, 2>>(updated: {1: 2.0})], strict: [false, _]) == [-1.0, 2.0]
    assert eval held(parts: [delta<list<f64, 2>>(updated: {0: 1.0}), delta<list<f64, 2>>(updated: {1: 2.0})]) == [1.0, 2.0]
}
```

In `priced` each branch returns where `quote` is not valid, so both paths
to `return quote` have passed a guard that held, and the read is guarded:
no `valid(quote)` stands over it. In `second` the two paths guard the one
read by different tests, `all_valid(parts)` and `valid(parts[1])`. In
`held`, `entry` and `first` hold their endpoints and read nothing (ERR-14):
the guard by the path guards the read by the name, and the guard by the
name the read by the path. `one_path` rejects: where `retail` is false
nothing was tested. `other_child` rejects: one path proves `parts[0]`
alone. `in_a_loop` rejects: `tries` may be empty, and the body then proves
nothing. Conformance planned.

Accepted illustration, complete module, a saved reference to a built list
and one to a `ref` result (TIME-10, FN-16):

```hgl
module examples.saved_whole

fn quote(go: bool, ref a: i64, ref b: i64) -> ref i64 {
    when modified(go) {
        if go { return b }
        return a
    }
}

fn hold<T>(take: bool, ref whole: T) -> ref T {
    when modified(take) { return whole }
}

fn one(take: bool, go: bool, a: i64, b: i64) -> i64 =>
    hold(take, quote(go, a, b))

fn row(take: bool, go: bool, a: i64, b: i64, o: i64) -> list<i64, 2> {
    let q: list<i64, 2> = [quote(go, a, b), o]
    return hold(take, q)
}
```

| Cycle | `go` | `take` | `a` | `b` | `o` | `one` | `row` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | false | | 7 | 11 | 5 | nothing | nothing |
| 2 | | true | | | | 7 | position 0: 7, position 1: 5 |
| 3 | true | | | | | nothing | position 0: 11 |
| 4 | | | 8 | | | 8 | nothing |
| 5 | | | | 12 | | nothing | position 0: 12 |

`hold` runs in cycle 2 alone. In `one` it samples what `quote` then
designates, `a`, and stays there when `quote` moves to `b`. In `row` it
designates the list `q`, whose position 0 is the result of `quote` and
follows it to `b`. The same holds of a tuple `(quote(go, a, b), o)`, of
a struct with such a field and of a dictionary
`{"q": quote(go, a, b), "o": o}`. Conformance planned.

Accepted illustration, complete module, an active `ref` follower after
expiry (TIME-10, FN-16):

```hgl
module examples.expired_ref

fn hold(poke: i64, ref value: f64) -> ref f64 {
    when modified(poke) { return value }
}

fn seen(ref value: f64) -> bool {
    when modified(value) { return true }
}

fn watched(d: dict<str, f64>, key: str, poke: i64) -> bool =>
    seen(hold(poke, d[key]))
```

With `d` starting with `"a": 1.0`, `key` holding `"a"`, and `"a"`
removed from `d` in cycle 2 while `poke` ticks 1, nothing, 2, 3 over
four cycles:

| Cycle | `d` | `key` | `poke` | `hold` | `watched` |
| --- | --- | --- | --- | --- | --- |
| 1 | `"a"`: 1.0 | `"a"` | 1 | returns the child at `"a"` | true |
| 2 | remove `"a"` | | | not evaluated | nothing |
| 3 | | | 2 | returns `value`, now empty | true |
| 4 | | | 3 | returns `value`, still empty | nothing |

Cycle 1 publishes the designation of `d["a"]`, waking `seen` once. Cycle
2 removes the key without writing `hold`, so `seen` is not woken. By
cycle 3 the saved designation has expired, and `hold` writes the empty
designation for the first time after expiry, waking `seen` once.
In `seen`, `valid(value)` is true in that cycle. In cycle 4, writing
the empty designation again is a repeat and leaves
`watched` silent. An ordinary `f64` reader of `hold` instead of `seen`
would not be valid and would get no tick in cycles 3 and 4. Conformance
planned.

Accepted illustration, complete module, a selection that starts empty
(TIME-10), with `modified` and `valid` as [TIME-9](#rules) declares them:

```hgl
module examples.empty_selection

fn told(ref price: f64) -> bool {
    when modified(price) { return valid(price) }
}

fn read(price: f64) -> f64 {
    when { return price }
}

fn followed(book: dict<str, f64>, key: str) -> bool => told(book[key])

fn priced(book: dict<str, f64>, key: str) -> f64 => read(book[key])
```

With `book` publishing `"a"`: 7.0 at 1us and `key` publishing `"a"` at
2us, both silent at the start:

| Time | `book` | `key` | `book[key]` designates | `followed` | `priced` |
| --- | --- | --- | --- | --- | --- |
| Start | | | nothing, the empty designation | true | nothing |
| 1us | `"a"`: 7.0 | | nothing, unchanged | nothing | nothing |
| 2us | | `"a"` | the child at `"a"` | true | 7.0 |

The empty designation is a reference, so `valid(price)` in `told` is true
at the start, while `price` in `read` is not valid until 2us. With both
inputs publishing these values at the start, `followed` gives true and
`priced` 7.0 there, once each. Conformance planned.

## Alarm and global state

- **TIME-11.** `alarm` is a scheduler that tracks nothing: a node asks it
  for a wake, and that wake is neither queried, moved, nor cancelled. It
  keeps the earliest wake asked for and is best effort. Any node injects
  it, with temporal inputs or with none, in place of `scheduler`. An alarm
  keeps no record of a wake, so its wake is told from the inputs that wake
  the node (TIME-9): an evaluation that one of them has woken, by a tick
  or by an active input's transition to invalid (TIME-3), runs the
  handlers that wake runs, and one that none of them has woken is the
  alarm's, and runs the handlers a wake does (TIME-3). A passive input,
  one that no handler of the node subscribes to or that the node has
  passivated (TIME-3, TIME-9), and that the node has not activated since,
  wakes nothing, and its tick is not counted: a wake
  that lands with it alone is the alarm's, and an evaluation an active
  input's invalidation wakes is that input's, a passive input ticking
  then or not. An input the node has activated is active until the node
  passivates it, whatever its handlers subscribe to: its tick wakes the
  node, and that evaluation is the input's, the alarm due or not. A wake
  that lands
  with an input's wake of the node is not
  told from it. In a node with no temporal
  input every handler subscribes to none, so a `when` with no selector
  handles the wake as `when scheduled()` does. The
  [generator form](control-flow-and-sources.md) owns its own wake
  mechanism.
- **TIME-12.** `global_state` is a run-wide typed store with const string
  keys. A value that one part of a program puts under a key is read by that
  key in another, with no connection between the two.

  Accepted illustration, complete module:

  ```hgl
  module examples.run_store

  fn keep(limit: i64) {
      inject global_state
      when modified(limit) { put(global_state, "limits.size", limit) }
  }

  fn allowed(size: i64) -> bool {
      inject global_state
      when modified(size) {
          let limit: i64? = get<i64>(global_state, "limits.size")
          if limit == null { return false }
          return size <= limit
      }
  }
  ```

  `allowed` reads the limit at a tick of `size`. A `put` by `keep` does not
  wake it: the store adds no dependency. Until something is put under
  `"limits.size"`, `get` gives the null that its place asks for. Conformance
  planned.

  1. Before the graph is built it holds what the run's application put there
     (UNIT-14), and nothing else.
  2. A graph that injects it puts values there as it is built (FN-9), before
     any node of that graph starts.
  3. Nothing outside the program puts a value in it.
  4. All uses of a key bind the same exact ordinary type: a use of another
     type rejects where the two uses are in one program, and fails as it runs
     where they are not, each with `store.key_type`. TIME-18 proposes an
     exception to the first half: one program whose text does not fix both
     keys is accepted, and fails as it runs where the two keys are equal.
  5. Binding alone does not initialize a value.
  6. `get` of an absent entry can fail and says so: it takes its form from its
     place (ERR-15), and its failure has the code a dictionary's has,
     `value.missing_key` (ERR-6).
  7. A write preserves the type.
  8. Writable borrows are hook-scoped; retained results own independent
     values.

  TIME-12a. **Who sees a `put`.** Storage access adds no activation dependency
  or temporal endpoint type, and so no rank (TIME-2).

  1. A `put` is seen by what is evaluated after it.
  2. What a node sees of a `put` by a node of its own rank in the same cycle
     is undefined. A program that shares a key between two such nodes takes
     that order on itself.
  3. A `put` in a child graph is seen by the nodes outside it as one by its
     host is (TIME-2). Core's CAP-6 says what the members of one `map` see of
     each other's.

  TIME-12b. **The run's own key.** The key `"run.output"` is the run's own,
  where it keeps its output: a program that names it rejects
  (`store.reserved_key`). TIME-15 proposes in which phase.

  Codes, each with its primary location:

  - `store.reserved_key`: the key.
  - `store.key_type`: the later use. Where the program's text does not fix
    both keys, TIME-18 proposes the use whose key is fixed later.

- **TIME-13.** `buffer_pool` is the run's own buffer pool, which blocks of
  `bytes` (TYPE-24) take their memory from. Core's capability contract says
  which blocks do. It is a capability (TIME-8) of core's type `BufferPool`.
  A program may also make pools of its own, and TIME-8 holds for them but
  for conditions 1 to 3.

  1. Core's `make_buffer_pool` makes a pool, a new one at each call,
     whatever it is given. It is the one function that gives a
     `BufferPool`.
  2. `BufferPool` may be the type of a constant (UNIT-13) and of an
     adaptor's option (SVC-10), and `BufferPool?` that of an option. What
     such a constant is given, or such an option by its default or in a
     `bind`, an application's or a test's, is a call of
     `make_buffer_pool`, the name of a constant that is a pool, or, for an
     option of the type `BufferPool?`, `null`. The call stands nowhere
     else.
  3. A pool belongs to one run, as every capability does (RUN-4). A
     constant that is a pool is one pool in each run, and every read of
     its name there is that pool. One that is given the name of another
     is the same pool as the other. So two adaptors that are given one
     name share its pool. An application has one run, and a test may have
     several. A `bind` of a test holds for each of them (SVC-11). An
     option given `FEEDS` is then, in each run, that run's `FEEDS`, and a
     call of `make_buffer_pool`, in the `bind` or in a default that it
     leaves, makes a new pool for each run.
  4. A node uses such a constant in its hooks, as it uses an injected
     `buffer_pool`: it reads a property, `FEEDS.used_bytes`, binds the pool
     to a `let`, or gives it to a parameter of its type. Nothing else does.
     So no constant's expression, no body of a graph or of an adaptor, no
     source (SOURCE-1), and no statement of an application or a test reads
     a property of a pool or gives a pool to a function that would. A value
     function, an anonymous one too, uses only a pool that it is given, and
     none by a constant's name.
  5. A pool decides which memory is kept. Of a program's values, only its
     properties and `is_contiguous` (TYPE-24) can depend on it. They tell
     of the host, as `clock.now` does, and can differ between two runs of
     one input. Core's capability contract gives the properties.

  Any other use of a pool, of the type `BufferPool` or of
  `make_buffer_pool` rejects. Its code is `capability.as_value`, but for
  an injected pool in an anonymous function (`name.captured`, FN-14) and
  a property assigned (`binding.immutable`, TIME-8).

  Accepted illustration, a module and an application:

  ```hgl
  module examples.pools

  export feed pieces() -> bytes
  channel wire() -> bytes

  export adaptor reader serves pieces { pieces = wire() }
  export native adaptor link{host: str, pool: BufferPool? = null} serves wire

  export const FEEDS: BufferPool =
      make_buffer_pool{buffer_size: 65_536, high_water_mark: 67_108_864}()

  const fn above(pool: BufferPool, limit: i64) -> bool =>
      pool.used_bytes > limit

  /** Whether much of either pool is in use, asked at each piece. */
  fn busy(piece: bytes) -> bool {
      inject buffer_pool
      when {
          return above(FEEDS, 60_000_000) || above(buffer_pool, 4_000_000)
      }
  }

  export fn watch() {
      debug_print("a {}", busy(pieces{path: "a"}()))
      debug_print("b {}", busy(pieces{path: "b"}()))
  }
  ```

  ```hgl
  application examples.pools.live

  use examples.pools::{FEEDS, link, reader, watch}

  bind reader at "a"
  bind reader at "b"
  bind link{host: "a.example", pool: FEEDS} at "a"
  bind link{host: "b.example", pool: FEEDS} at "b"

  run watch()
  ```

  Both links take their memory from the one pool `FEEDS`, which
  [`examples.pools`](#alarm-and-global-state) declares. With `pool` left out,
  each takes it from the run's own. Two more are accepted, as bounded
  fragments. `const OTHER: BufferPool = FEEDS` in that module is the pool
  `FEEDS` under a second name. In an integration test,
  `bind link{host: "a.example", pool: FEEDS} at "a"` gives `link` a pool,
  and where the test has two `run`s, each has its own `FEEDS`. Deliberate
  source rejections, bounded fragments of the same module
  (`capability.as_value`):
  `const USED: i64 = FEEDS.used_bytes`;
  `const fn used() -> i64 => FEEDS.used_bytes`;
  `let n = pool.used_bytes` in the body of an
  `adaptor direct{pool: BufferPool} serves pieces`;
  `let pool = make_buffer_pool()` in
  a hook; `state kept: BufferPool = FEEDS`;
  `fn sized(const pool: BufferPool) -> i64`, a parameter of a node; and
  in the `when` of `busy`, `let same = FEEDS == FEEDS`, a pool given to a
  generic parameter. Conformance planned.
- **TIME-14.** Proposed: a hook may also give a child of `out`, `out.bid`,
  where it may give `out` to be read and not written (TIME-9e, condition 1):
  to a fixed endpoint parameter that is not `var`, or as an entry of a native
  endpoint pack. So `valid(out.bid)` guards a write of that place (EXPR-18).
  A `var` endpoint takes such a place already (TIME-9e, condition 2).
- **TIME-15.** Proposed: a use of the run's own key (TIME-12b) rejects in
  source (`store.reserved_key`) where the program's text fixes the key, and
  fails with that code as the program runs where it does not. A key is fixed
  when the last of what it reads is fixed, and it fails there and nowhere
  else.

  1. *Fixed by the text.* The key is a constant expression (FN-1), and so is
     the argument of each `const` parameter or generic value parameter it
     reads, back through the calls that reach it, but as conditions 2, 3
     and 5 have it.
  2. *Decided by the run's provider.* The text does not fix a value that is
     computed from a `zoned_datetime` whose offset the run's time-zone
     provider finds: one written without an offset (LEX-12), or one that a
     computation makes, as by adding a duration, `0s` among them (LEX-30).
     The written offset of a literal, which the provider only checks, leaves
     the value fixed by the text. Such a value is fixed where it is
     evaluated, and that says what fails. A value function counts as where
     its call stands, and a constant as where it is read.
     - In a statement of an application before its run (UNIT-14), that
       statement.
     - In composition, or as an argument of the entry (condition 3), the
       building of the graph. So it is where the value is given to a `const`
       parameter and only a hook uses the key: the graph is not built, and
       whether the hook would run makes no difference.
     - In a hook, the call that uses the key, as it is evaluated. A hook that
       does not run fails nothing.
  3. *An argument of an application's entry.* The check in source is of the
     argument as the application writes it, or of the default it leaves, and
     conditions 1 and 2 say whether the text fixes that one. Where the
     run's provider decides it, source rejects nothing. What starts the
     application may also replace the argument (RUN-2), and the text fixes
     no replacement, a literal among them. The run evaluates the argument
     that it has, written, default or replacement, before it builds the
     graph (RUN-4). A key that reads one which the text does not fix, and
     nothing that is fixed later, is fixed as the graph is built: building
     the graph fails, also where only a hook uses the key and never runs.
  4. *Any other computation.* Where one gives the key, or an argument on
     that path, the key is fixed only as the graph is built, and building
     the graph fails; but a `put` among an application's statements fails as
     it is evaluated, before the graph is built.
  5. *A function that calls itself*, directly or through other functions,
     where the key can differ between the calls on the way round. This goes
     before conditions 3 and 4, also where the first call is given an
     argument of the entry. Each call's key is fixed and the run decides how many calls there are,
     whatever the first call is given. Neither the text nor the building of
     the graph fixes which key is used, and the call that uses it fails as
     it is evaluated. The key differs where it is computed from a `const`
     parameter, `key + ".output"`, a constant expression FN-1 admits. It
     differs where it is another `const` parameter, as two exchanged on the
     way round are. And it differs where a call on the way round gives it
     anew, by a literal or by leaving it to a default. A key handed round
     unchanged is as fixed as in a function that does not call itself.

  Proposed illustration, a module and an application, a key that the run's
  provider decides. Conformance planned:

  ```hgl
  module examples.key_of_a_zone

  const SUMMER: bool =
      @2026-09-03T09:30[Europe/London] == @2026-09-03T09:30+01:00[Europe/London]

  export const KEY: str = if SUMMER { "run.output" } else { "other" }

  fn kept(x: i64) -> i64 {
      inject global_state
      when {
          put(global_state, KEY, 1)
          return x
      }
  }
  ```

  ```hgl
  application examples.key_of_a_zone.live

  use examples.key_of_a_zone::{KEY}

  fn started() -> i64 => 1

  inject global_state
  put(global_state, KEY, 1)

  run started()
  ```

  Both are accepted. [`examples.key_of_a_zone`](#alarm-and-global-state)
  declares the `KEY` of the application. Where the provider gives London
  `+01:00` on that day, the two times are equal. The application's `put` then
  fails as it is evaluated (`store.reserved_key`), before its graph is built,
  and nothing runs. The `put` of `kept` is another case: in a test of the
  module, `eval kept(x: [1])` fails with that code in the `when`, at the
  first tick of `x`.

  Of condition 2 too, a bounded fragment of that module:

  ```hgl
  const NEXT: zoned_datetime = @2026-03-28T12:00+00:00[Europe/London] + 1d
  const NEXT_KEY: str = if NEXT.hour == 13 { "run.output" } else { "other" }

  fn kept_next(x: i64) -> i64 {
      inject global_state
      when {
          put(global_state, NEXT_KEY, 1)
          return x
      }
  }
  ```

  It is accepted, though the literal writes its offset: `NEXT` is the instant
  `@2026-03-29T12:00Z`, and its offset is the provider's to find (LEX-30).
  Where that is `+01:00` the hour is 13, and in a test of the module
  `eval kept_next(x: [1])` fails with `store.reserved_key` in the `when`, at
  the first tick of `x`. Where it is `+00:00` the hour is 12, the key is
  `"other"`, and the `put` is done. Without the `+ 1d` the text fixes the
  hour, 12, and with it the key, `"other"`.

  Proposed illustration of condition 3, an application. Conformance planned:

  ```hgl
  application examples.saved.live

  fn save(const key: str) {
      inject global_state
      put(global_state, key, 1)
  }

  run save("other")
  ```

  It is accepted. Started with `"run.output"` in place of `"other"`, it fails
  as its graph is built (`store.reserved_key`). With
  `run save("run.output")` it rejects in source, whatever it would be started
  with. With the `KEY` of [`examples.key_of_a_zone`](#alarm-and-global-state)
  imported and declared as the default, `const key: str = KEY`, and
  `run save()`, it is accepted, and building its graph fails where the
  provider makes `KEY` `"run.output"`.

  Proposed illustration of conditions 2 and 3, an application, a key that
  only a hook uses. Conformance planned:

  ```hgl
  application examples.saved_later.live

  use examples.key_of_a_zone::{KEY}

  fn save_later(const key: str = KEY) {
      inject alarm, global_state
      start { schedule(alarm, 1h) }
      when scheduled() { put(global_state, key, 1) }
  }

  run save_later()
  ```

  It is accepted. [`examples.key_of_a_zone`](#alarm-and-global-state) declares
  `KEY`. Where the provider makes it `"run.output"`, building the graph fails,
  also in a run that would end before the hour is over. With
  `put(global_state, KEY, 1)` in the `when`, the hook evaluates `KEY`: the
  graph is built, the `put` fails at the wake, and a run that ends before it
  does not fail. So it is with a key that reads both, as
  `put(global_state, if KEY == "other" { "other" } else { key }, 1)` there:
  `KEY` is fixed last, in the hook.
- **TIME-16.** Proposed: a cache's initializer that reads a temporal input
  (TIME-5, TIME-6) has the code `cache.input_read`, in the category `phase`.
  Its primary location is the read.
- **TIME-17.** Proposed: a `scheduled()` in a value function, a graph or a
  test, which has no schedule of its own, or in an anonymous function,
  whatever function encloses it (FN-9, FN-14, TIME-9), has the code
  `scheduled.outside_node`, in the category `phase`. Its primary location is
  the selector.
- **TIME-18.** Proposed: two uses of one key of the store with two types
  (TIME-12, condition 4), both in one program, reject in source
  (`store.key_type`) where the program's text fixes both keys, as TIME-15
  says of the run's own key. Where it does not fix both, the program is
  accepted, and only a run in which the two keys are equal fails, with that
  code.

  1. The use whose key is fixed later fails, where TIME-15 has a use of the
     run's own key fail: a statement of an application as it is evaluated, the
     building of the graph, or a call as it is evaluated. It fails whether or
     not the other use has been evaluated.
  2. Of two keys fixed as the graph is built, building the graph fails. Of
     two fixed only where a call evaluates them, the call evaluated later
     fails.

  Proposed illustration, an application. Conformance planned:

  ```hgl
  application examples.key_types.live

  const MOVED: zoned_datetime = @2026-03-29T01:30[Europe/London]
  const KEY: str = if MOVED.hour == 2 { "a" } else { "b" }

  fn started() -> i64 => 1

  inject global_state
  put(global_state, "a", 1)
  put(global_state, KEY, "one")

  run started()
  ```

  It is accepted. Where the provider's clocks go forward in that hour, `KEY`
  is `"a"`, and the second `put` fails as it is evaluated
  (`store.key_type`), before the graph is built. Where they do not, `KEY` is
  `"b"`, and the application runs. With `"a"` written in place of `KEY` it
  rejects in source, at the second `put`.

Accepted illustration, complete module:

```hgl
module examples.capabilities

const fn stamped(clock: Clock, value: f64) -> tuple<datetime, f64> =>
    (clock.evaluation_time, value)

fn stamp(value: f64) -> tuple<datetime, f64> {
    inject clock
    when { return stamped(clock, value) }
}

fn poll(const every: duration = 1s) -> i64 {
    inject alarm, global_state
    start {
        put(global_state, "count", 0)
        schedule(alarm, every)
    }
    when scheduled() {
        schedule(alarm, every)
        let count = get<i64>(global_state, "count") + 1
        put(global_state, "count", count)
        return count
    }
}
```

`stamp` gives its clock to `stamped`, whose parameter is of the clock's type;
`stamped` reads one of its properties. `poll` has no temporal input: its
alarm wakes it. Its `start` puts the count in the global state, which holds
nothing until a program puts it there, and each wake asks for the next, adds
one to the count held there, and publishes it. Deliberate rejections:
`put(global_state, "run.output", 0)`, a key that is the run's own;
`state kept: Clock`, and `let pair = (clock, value)`, a capability
retained; `stamped(logger, value)`,
a `Logger` where a `Clock` is taken; `boxed(clock)`, with
`const fn boxed<T>(value: T) -> list<T>`, a capability given to a generic
parameter; `inject alarm, scheduler` in one node; and
`clock.evaluation_time = value`, a property assigned. Conformance planned.

Accepted illustration, complete module, a `put` and a `get` of one key in
two nodes (TIME-2):

```hgl
module examples.store_order

fn change(value: i64) -> i64 {
    inject global_state
    when {
        put(global_state, "seen", value)
        return 0
    }
}

fn observe(value: i64) -> i64 {
    inject global_state
    when {
        if has(global_state, "seen") { return get<i64>(global_state, "seen") }
        return 0
    }
}

fn ranked(value: i64) -> i64 => observe(change(value))

fn level(value: i64) -> i64 {
    let changed = change(value)
    let observed = observe(value)
    return changed + observed
}
```

In `ranked`, `observe` takes what `change` publishes: it depends on
`change`, is of the next rank, and is evaluated after it. It sees the `put`,
and `eval ranked(value: [7])` is `[7]`. In `level` each takes `value` and
neither takes the other's output: they are of one rank, their order is
undefined, and `eval level(value: [7])` is `[7]` where `change` is evaluated
first and `[0]` where `observe` is. A program that needs one of the two
gives `observe` a dependency on `change`, as `ranked` does. Conformance
planned for `ranked`; `level` has no one observation to test.

Accepted illustration, complete module, a branch that runs at the rank of
its host (TIME-2, TIME-12):

```hgl
module examples.child_order

fn pass(x: i64) -> i64 { when { return x } }

fn check(x: i64) -> i64 {
    inject global_state
    when {
        put(global_state, "checked", x)
        return x
    }
}

fn settle(x: i64) -> i64 {
    inject global_state
    when {
        if has(global_state, "checked") { return get<i64>(global_state, "checked") }
        return 0
    }
}

fn trade(x: i64) -> i64 => settle(pass(pass(x)))

fn in_place(x: i64) -> i64 => 10 * check(pass(x)) + trade(x)

fn in_branch(open: bool, x: i64) -> i64 {
    let last = if open { trade(x) } else { 0 }
    return 10 * check(pass(x)) + last
}

fn after_check(open: bool, x: i64) -> i64 {
    let checked = check(pass(x))
    let last = if open { trade(checked) } else { 0 }
    return 10 * checked + last
}

test a_branch_runs_at_the_rank_of_its_host {
    assert eval in_place([7, 8]) == [77, 88]
    assert eval in_branch(open: [true, _], x: [7, 8]) == [70, 87]
    assert eval after_check(open: [true, _], x: [7, 8]) == [77, 88]
}
```

`pass` is of rank 1 and `check` of rank 2. The tens digit is the price that
`check` stores, and the units digit the one that `settle` reads:

| Graph | `settle` runs | It reads |
| --- | --- | --- |
| `in_place` | At rank 3, after `check` | The price of this cycle |
| `in_branch` | In the host of the `if`, of rank 1, before `check` | The price of the cycle before, or none |
| `after_check` | In a host that takes `checked`, so after `check` | The price of this cycle |

A program that needs the check first gives its result to the branch, as
`after_check` does. With `let late = pass(pass(pass(x)))` before the `if`
of `in_branch`, and `late` in place of its 0, the trace is `[77, 88]` too:
the host takes `late`, of rank 3, though the branch that reads it is not
selected. With the three calls written in that branch the trace stays
`[70, 87]`: their nodes are the child graph's, which takes `x` alone.
Conformance planned.

Accepted illustration, complete module, a graph that sets the store for what
it wraps (FN-9):

```hgl
module examples.seeded

fn counted(const every: duration = 1s) -> i64 {
    inject global_state
    cache count: i64 = 0
    while count < get<i64>(global_state, "limit") {
        count += 1
        yield every: count
    }
}

fn seeded(const limit: i64) -> i64 {
    inject global_state
    put(global_state, "limit", limit)
    return counted()
}

test the_store_is_set_where_the_graph_is_built {
    assert eval seeded(limit: 2) == [1s: 1, 2s: 2]
    assert eval seeded(limit: 3) == [1s: 1, 2s: 2, 3s: 3]
}
```

`seeded` is a graph: `inject global_state` alone makes no node of it (FN-2).
Its `put` is evaluated once, where the graph is built, so `counted` reads its
limit in its first evaluation. Each eval is a run of its own with a store of
its own (RUN-4): the second reads 3, and nothing of the first. Deliberate
rejections: `inject clock` in `seeded`, which makes it a node whose body
then holds what a node's does not (`node.statement`); and
`put(global_state, "limit", value)` with `value` a temporal input, a
connection given where the graph is built (`connection.as_constant`).
Conformance planned.

## Core boundary

Core defines clock/scheduler interfaces, graph lifecycle, publication/delta
operations, storage, references, and child lifetime. This chapter fixes their
source interpretation and capability phases without prescribing a layout.
