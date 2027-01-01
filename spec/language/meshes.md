# Meshes

Status: MESH-1 to MESH-10 are agreed, and so is GEN-40, which says how a mesh
chooses an implementation for a key.

## Terms

Each term means what the rule named beside it defines. An entry is a
short reading of that rule and adds none.

| Term | Reading | Rule |
| --- | --- | --- |
| Mesh | A declared computation by key, whose implementations may ask for other keys, of it and of other meshes, in the same cycle | MESH-1 |
| Implementation | Of a mesh: its default block, or a candidate of it, an `impl fn` that names it | GEN-40 |
| Instance | A mesh with its generic arguments, its options and its path | MESH-2, MESH-9 |
| Member | The one graph that gives an instance's result for one key | MESH-2 |
| Ask | A call of a mesh. It asks for the member of the key that its argument holds | MESH-3 |
| In line | Of an ask: it stands in a member, and is answered in the same cycle | MESH-3 |
| From outside | Of an ask: it stands anywhere else, and is a request, as that of a client of a `subscribe` | MESH-3 |
| Held | Of a member: an ask from outside holds its key, or an ask in line of a member that is held itself | MESH-4 |
| On a circle | Of a member: what it reads in a cycle leads back to it | MESH-6 |
| Joined | Of two meshes: one asks the other in line, or both are joined to a third | MESH-8 |

## Grammar

```ebnf
mesh_decl = [ "export" ], "mesh", callable_name, [ generic_parameters ],
            [ configuration_parameters ],
            "(", IDENTIFIER, ":", key_argument, ")", "->", type,
            [ requires_clause ], [ function_body ] ;
```

`callable_name` is in [units and names](units-and-names.md),
`generic_parameters` and `requires_clause` in
[generics](generics-and-operators.md), `configuration_parameters` and
`function_body` in [functions](functions-and-phases.md), `key_argument` in
[services and adaptors](services-and-adaptors.md), and `type` in
[types and values](types-and-values.md).

## Rules

- **MESH-1.** A mesh is a computation by key that one subscribes to:
  `mesh price(id: str) -> result<f64, error> { ... }`. Clients of one key
  share its result, as those of a `subscribe` do. What a `subscribe` cannot
  do is the other half: an implementation of `price` may ask for other
  prices, and has them in the same cycle.

  1. The body, where one is written, is the default block. An `impl fn` that
     names the mesh is a candidate of it. GEN-40 says which of them a key
     takes. The key is held to what SVC-42 asks of that of a `subscribe`
     (its conditions 1, 2, 4 and 5): one atomic argument with no `?`, of a
     value type that a set is written with, each instantiation tested, and
     the same codes. So for a struct `Pair` of two `i64` an `atomic<Pair>` is
     a key, and `Pair`, `i64?` and `f64` reject.
  2. The result type is a `result<T, error>`, with the standard `error`,
     since the data can close a circle of members (MESH-6). Any other rejects
     at that type (`mesh.result`), also where no implementation asks for
     another member.
  3. A module or a named test (TST-1) declares a mesh. It is private unless
     it is exported (UNIT-3), its name is bound as a function's is, and no
     other declaration takes that name (UNIT-5).
  4. A call of a mesh is an [ask](#terms). It is written where a call of a
     temporal function is, in composition, with its argument checked as a
     call's is (EXPR-2). In value code and in a hook it rejects
     (`call.role`).
  5. A mesh is given where a function is taken, as a service is (SVC-3a):
     by its name, `map(price, ids)` for an `ids` of `list<str>`, or with its
     options in braces, `map(price{path: "b"}, ids)`. `price` fits
     `fn(str) -> result<f64, error>`. The template has the type without the
     key's parts (TYPE-25, condition 7). Each call that the taking function
     makes is an ask.
  6. A mesh is no interface: no adaptor serves it and no `bind` names it. A
     test binds stubs to the services that its implementations call
     (SVC-11, SVC-28).
- **MESH-2.** A member is the one graph that gives an instance's result for
  one key. All who ask for that key share it.

  1. The [instance](#terms) and the key tell two members apart, and nothing
     else does: not who asks, nor where. An entry's graph, a `map` in it, a
     bound adaptor and another member share one member of `"a"`. Two keys are
     equal where a set holds them as one (TYPE-1, TYPE-25). What makes two
     results differ belongs in the key.
  2. A member runs the implementation that its key takes (GEN-40). Its
     parameter is a connection that publishes the key once, in the cycle in
     which the member starts. Where two values of one key ask, it is the one
     that asked first (TYPE-25, condition 4).
  3. It is a [child graph](temporal-model.md) (TIME-2) with state of its
     own, and starts as a branch does (CTRL-2). It gets other data by its
     key, from the services that it calls: it is their client from its start
     to its stop (SVC-9, item 4). What all members share, a rate that ticks,
     comes from a `feed`.
  4. Wiring evaluates each implementation that an instance can choose once,
     before the run, as it does a function given to core's `map` (FN-3). A
     member is made from that.
  5. A run has members of its own, and so has each `eval`. Nothing reads
     which members there are, since that hangs on what everybody asks. Who
     needs a collection makes it from the keys that it wants (MESH-3).
- **MESH-3.** An ask that stands in a member is [in line](#terms), whichever
  mesh it names, the member's own or another. Every other ask comes
  [from outside](#terms).

  1. An ask stands in a member where wiring lays it out as a part of an
     implementation: in its body, in a branch, a loop, a `capture` or the
     function of a `map` there, and in a graph that is called from there, at
     any depth. So a graph that a member calls asks in line, and the same
     graph called by an entry asks from outside.
  2. *In line* the result is that of the same cycle. A member that is absent
     is made and started in it.
  3. *From outside* an ask is a request. Its key reaches the mesh through a
     [feedback](services-and-adaptors.md#terms), in the cycle after the one
     in which it is sent, as SVC-23, condition 3, has it for a `subscribe`.
     That the asker lets go of the key, by another key, by an argument that
     loses its value or by its stop, reaches the mesh so too.
  4. In both the result is that of the member whose key the argument holds,
     and follows it as a client's follows its stream (SVC-37). From outside a
     member that lives is read at once, whoever asked for it. Where there is
     none, the result is not valid until the member is made and has a value.
     A member can live and have no value.
  5. An ask holds its key whether or not its result is read. So a call
     written as a statement keeps members alive that nobody reads yet.

  Accepted observations, for askers from outside. Each row is a case of its
  own, and each member has its value in the cycle in which it starts:

  | In T | The asker reads in T | In T+1 |
  | --- | --- | --- |
  | One asks for a key without a member | No value | The member starts, and the asker has its value |
  | One asks for a key whose member lives, for another asker or for a member | The value, in one tick | Nothing starts for it, and there is no second tick |
  | Two exchange their keys | Each the other's value | Nothing starts or stops |
  | The last member that asks for a key lets go of it, and one outside asks for it | No value: the request is still on its way, and the member stops (MESH-4) | A new member starts, with fresh state |
  | The last asker outside lets go of a key | That of its new key, or none | The member stops, if no other member asks for it |

  So a sum over a collection can miss a new price for one cycle: the entry
  is there, and has no value yet (core's MAP-10). Who must not show such a
  sum compares the number of entries that have a value with the number
  wanted. Conformance planned.
- **MESH-4.** A member lives while it is [held](#terms).

  1. It is held by each ask from outside whose key has reached the mesh, and
     by each ask in line of a member that is held itself. So members that
     hold only one another are not held.
  2. A member that nobody holds any more stops in that cycle, as a branch
     that is left does (CTRL-2), and lets go of what it asked for. Who is
     held by that alone stops in the same cycle.
  3. One that is let go of and asked for again in one cycle has not gone. It
     keeps its state, and does not tick for that. An ask from outside counts
     from the cycle in which it reaches the mesh.
  4. A key that comes back in a later cycle has a new member, with fresh
     state.
  5. Whether a member that stops had been evaluated in that cycle is not
     said. If it was, what it did stands: a failure, a `put`, a printed
     line. No program may rely on either.
- **MESH-5.** Each node of a member is evaluated at most once in a cycle
  (TIME-2), however many read the member and by however many ways.

  1. A member that reads another in line has the result that the other has
     at the end of that cycle. A reader never sees one value of this cycle
     and one of the last mixed. On a circle MESH-6 says what is read.
  2. That holds also where an ask comes to name another member in that
     cycle, one that is new among them. What a member reads can so change
     from cycle to cycle, and two members may exchange which of them reads
     the other.
  3. So on no circle a member has the value that a function which calls
     itself would give, from the inputs of the cycle and from the state of
     each member before that cycle.
  4. Between members of which neither reads the other, itself or through
     others, no order is promised, as between those of a `map` (core's
     MAP-12). What they do beside their results has none either.
  5. Who asks a mesh from outside is evaluated after all members of that mesh
     and of those joined to it (MESH-8, condition 2).

  Accepted observation: `d` asks for `b` and `c`, both ask for `a`, and each
  of the three gives the sum of what it reads and of a number of its own.
  Where only `d` is asked for, all four start in one cycle. When `a` ticks
  later, each of the four is evaluated once and ticks once in that cycle, and
  `d` has the new `a` by both ways. Conformance planned.
- **MESH-6.** A circle of members is an error as a value: each member on it
  gives an `err`, all others go on, and it mends when the data does.

  1. A member is on a circle in a cycle in which its reads lead back to it,
     directly or through other members, of its own mesh or of others. Its
     reads are the asks in line that it holds at the end of that cycle, and
     those that condition 6 adds. A branch that is not selected has none. So
     two members that exchange which of them reads the other are on no circle.
  2. A member that only reads one on a circle is not on it. It gets the
     `err` as any other value, and may make something else of it.
  3. While a member is on a circle, its result is an `err`, whose code is
     `mesh.circle` (MESH-10), in place of what its graph gives. It is the
     result of a temporal `if` whose condition is that the member is on a
     circle (CTRL-13): the `err` ticks in the cycle in which the member
     comes on one, and not again while it stays on one. In the cycle in which
     it is on none any more its result is what its graph gives, sampled where
     that holds a value, and not valid where it holds none.
  4. The graph of a member on a circle goes on all the same, so its state
     misses no tick. What it reads of a member that is on the same circle is
     that member's `err`, and it sees this one like any other value: the `err`
     ticks as condition 3 says, and a reader that takes the plain value
     raises it (ERR-5).
  5. Members on a circle live as long as another ask holds one of them. Where
     the last one lets go in the very cycle that closes the circle, they stop
     (MESH-4), and nobody reads the `err`.
  6. A `capture` in a member can break a circle in the very cycle that closes
     it: its part reads the `err`, raises it and fails, and the part's asks go
     (MESH-7, condition 2). An ask that went so counts in that cycle all the
     same, if the part had read it. So do the reads of a member that stops
     for want of that ask (MESH-4). So each member on the circle gives the
     `err` in that cycle. The run then makes a cycle one smallest step later,
     as for a feedback (TIME-2). A member that is on no circle in it has what
     its graph gives, by condition 3. Where no rule says which came first in
     the part, the read or another failure (ERR-17, condition 2), it is not
     said whether the ask counts.

  Expected observation, with `price` of [`examples.meshes`](#rules). `"a"` is
  based on `"b"`, and `"b"` and `"c"` on `"a"`. One outside asks for `"b"`,
  and one for `"c"`. `"a"` and `"b"` give the `err`, and so does `"c"`, which
  is on no circle: `sum_of` reads the `err` of `"a"` (ERR-5). When `"a"`
  comes to be based on nothing, all three have their prices in that cycle, in
  one tick each. With no ask for `"b"` from outside, `"b"` stops in that
  cycle: `"a"` alone had asked for it. Conformance planned.

  Expected observation of condition 6, bounded fragment, with the two services
  of [`examples.meshes`](#rules). A member of `steady` goes on with the last
  good price of its base:

  ```hgl
  fn needed(price: result<f64, error>) -> f64 {
      when { return price }
  }

  fn good_base(id: str) -> f64 => needed(steady(id))

  mesh steady(id: str) -> result<f64, error> {
      let own = own_of(id)
      let base = base_of(id)
      if base == "" { return ok(own) }
      let kept = capture(good_base, base)
      return ok(own + kept.value)
  }
  ```

  `"b"` is based on `"a"` and is asked for from outside. Its own price is
  10.0, that of `"a"` is 1.0, and it gives 11.0. Then `"a"` comes to be based
  on `"b"`. In that cycle each reads the other, both captured parts fail, and
  both members give the `err`. `"a"` stops, since only the part of `"b"` had
  asked for it. One smallest step later `"b"` ticks with 11.0 again, from the
  1.0 that `kept.value` still holds (ERR-8, condition 5). It asks for `"a"`
  again when `base_of("b")` ticks (ERR-8, condition 3), and not because
  `base_of("a")` has changed. Conformance planned.
- **MESH-7.** A mesh has no rule of its own for a failure, as a `map` has
  none.

  1. An error that a member returns is its result, an `err`, and an ordinary
     tick (ERR-5).
  2. A failure in a member ends the run, or the part that a `capture` in that
     member holds (ERR-7, ERR-8). The asks of that part let go with it. For
     the cycle in which one of them had closed a circle, see MESH-6, condition
     6.
  3. A `capture` around an ask holds the asker alone, whether the ask is in
     line or from outside: the member is no part of what it holds, as an
     adaptor is none of a client's.
- **MESH-8.** Meshes that are joined have one host in the run's graph
  (TIME-2), with all their instances.

  1. Two meshes are joined where an implementation of one asks the other in
     line, and where both are joined to a third. The implementations are all
     that wiring lays out (MESH-2).
  2. The host has its place as any host has (TIME-2, items 3 and 4). It
     depends on what one of these implementations reads of a service, and
     what reads that which one of them sends or publishes depends on the
     host. So does each ask from outside of one of these meshes. What comes
     through a feedback is no dependency, so a key that is asked for from
     outside is none.
  3. For [admission](services-and-adaptors.md#terms) an instance of a service
     that one of these implementations calls is called, and must be bound
     (SVC-11, item 7).
  4. Joined meshes count together as one adaptor that calls what all their
     implementations call (SVC-39, item 4), and an ask from outside counts as
     a call of a `subscribe` that it serves. So an adaptor that serves what
     one of them calls, and asks one of them, itself or through further
     adaptors, fails admission. Between two meshes that are not joined an
     adaptor may stand. An ask in line is no such call.

  Deliberate rejection at admission, bounded fragment, with the module
  [`examples.meshes`](#rules), an adaptor bound for `base_of` that asks no
  mesh, and a node `fn owned(price: result<f64, error>) -> dict<str, f64>`:
  the adaptor bound for `own_of` assigns `own_of = owned(price("a"))`. `price`
  calls `own_of`, and the adaptor that serves it asks `price`. With a mesh in
  place of `own_of` each asks the other in line, and nothing rejects.
  Conformance planned.
- **MESH-9.** A mesh has members apart for each instance, as an
  interface has a stream apart for each of its own (SVC-3).

  1. A mesh takes the option `path` as an interface does, `price{path: "b"}("a")`,
     and one that declares an option of that name rejects. No `bind` names
     a path of a mesh, so nothing reports a path that is mistyped.
  2. Its other options are configuration parameters. Each is fixed when the
     graph is built, as an adaptor's is (SVC-10, item 1). Two instances are
     one where their generic arguments and paths are the same and the values
     of their options are identical (FN-3), after defaults (UNIT-8).
  3. An ask in line of its own mesh that writes no `path` is for the path of
     the member that it stands in, as SVC-12 has it for a channel, also where
     the mesh is given there as a function (MESH-1, condition 5). Any other
     ask without one, one of another mesh among them, is for the instance at
     no path. An option that is left out has its default in each ask, so an
     implementation gives its own on by name: `price{rate: rate}(base)`.
  4. An ask in line of another instance is in line too.
  5. Where the implementations ask for ever new values of an option,
     `price{depth: depth + 1}(id)` in `price`, itself or by way of a graph or
     of another mesh, wiring fails at the ask that passes the
     implementation's bound (`graph.instance_limit`, GEN-40). An ordinary
     `if` can end them (CTRL-1). Generic arguments that change without end,
     `quote<N + 1>(id)` in `quote`, reject where the program is compiled
     (`generic.instance_limit`, GEN-13d).

  Expected observation, for two meshes without options, `price` and `curve`,
  each with a key of `str`, and an implementation of each that asks for both.
  Conformance planned:

  | An ask | In a member of `price` at `"b"` | In a member of `curve` at no path | From outside |
  | --- | --- | --- | --- |
  | `price("x")`, or `price` given to a `map` that calls it with `"x"` | `price` at `"b"` | `price` at no path | `price` at no path |
  | `price{path: "b"}("x")` | `price` at `"b"` | `price` at `"b"` | `price` at `"b"` |
  | `curve("x")` | `curve` at no path | `curve` at no path | `curve` at no path |
  | `curve{path: "b"}("x")` | `curve` at `"b"` | `curve` at `"b"` | `curve` at `"b"` |

  Asks to which the table gives one instance read one member, that of `"x"`,
  wherever they stand. So a `price` at `"b"` and one at no path share the
  curves.
- **MESH-10.** The codes of this chapter.

  | Code | Kind | Where |
  | --- | --- | --- |
  | `mesh.result` | type | MESH-1, condition 2; the result type |
  | `mesh.circle` | Execution code | MESH-6, condition 3. The `error` has no context, and its message names the member's own mesh and no key, so it is the same in every cycle |
  | `mesh.no_ask` | Warning | The function that a run statement takes calls a mesh that no mesh asks in line, and none of whose implementations asks one; the name of that function. A `dispatch` (GEN-39) or a `subscribe` does the same. It is advice and refuses no program, since a module that is added may hold an implementation that asks |

Accepted illustration, complete module, the prices of things that are
based on one another:

```hgl
module examples.meshes

export subscribe base_of(id: str) -> str
export subscribe own_of(id: str) -> f64

const fn sum_of(own: f64, base: result<f64, error>) -> result<f64, error> => ok(own + base)

const fn times(price: result<f64, error>, amount: f64) -> result<f64, error> => ok(price * amount)

export mesh price(id: str) -> result<f64, error> {
    let own = own_of(id)
    let base = base_of(id)
    return if base == "" { ok(own) } else { sum_of(own, price(base)) }
}

fn price_of(id: str) -> result<f64, error> => price(id)

fn book(amounts: dict<str, f64>) -> dict<str, result<f64, error>> =>
    map(fn(key: str, amount: f64) => times(price(key), amount), amounts)

const fn text(price: result<f64, error>) -> str {
    if is_err(price) { return price.error.code }
    return convert<str>(price.value)
}

fn shown(id: str) -> str => text(price(id))

fn bases() -> dict<str, str> {
    yield 0s: {"a": "", "b": "a", "c": "a"}
    yield 2us: {"a": "b", "b": "a", "c": "a"}
    yield 2us: {"a": "", "b": "a", "c": "a"}
}

test shared {
    adaptor fixed serves base_of, own_of {
        base_of = {"a": "", "b": "a", "c": "a"}
        own_of = {"a": 1.0, "b": 10.0, "c": 100.0}
    }
    bind fixed
    assert eval price_of(id: ["b"]) == [_, ok(11.0)]
    assert eval book(amounts: [{"b": 1.0, "c": 2.0}]) == [_, {"b": ok(11.0), "c": ok(202.0)}]
}

test a_circle_mends {
    adaptor moving serves base_of, own_of {
        base_of = bases()
        own_of = {"a": 1.0, "b": 10.0, "c": 100.0}
    }
    bind moving
    assert eval shown(id: ["c"]) == [_, "101.0", "mesh.circle", _, "101.0"]
}
```

`price` asks for its base in line. `price_of` asks from outside, so its key
reaches the mesh one cycle later, and `"b"` and `"a"` then start in one
cycle. In `book` the function of the `map` asks from outside too. `"a"` is
one member for `"b"` and `"c"`, and no entry of the book. In
`a_circle_mends` `"c"` is on no circle: it shows the `err` that it read. The
times in that test rest on a relative `yield`, which SOURCE-2 proposes.
Conformance planned.
