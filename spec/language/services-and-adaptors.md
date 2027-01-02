# Services and adaptors

Status: SVC-1 to SVC-25, SVC-27 to SVC-44 and SVC-47 to SVC-55 are
agreed. No rule has the ID SVC-26, SVC-45 or SVC-46.
The [design note](../../explanations/services-and-adaptors.md) gives the
reasons.

## Terms

Each term means what the rule named beside it defines. An entry is a
short reading of that rule and adds none.

| Term | Reading | Rule |
| --- | --- | --- |
| Interface | A declared name with a signature and no body, of one of five kinds: a `feed`, a `subscribe`, a `request`, a `publish` or a `channel` | SVC-2 |
| Service | An interface that clients call: a `feed`, a `subscribe`, a `request` or a `publish` | SVC-2 |
| Client | A call of a service | SVC-3 |
| A `publish`'s dictionary | What the adaptor that serves a `publish` reads: each client's stream under its `requestor_id`, as the member that has the parameter's name | SVC-52 |
| Adaptor | A declared implementation of interfaces: an HGL graph, or, for a channel, target code | SVC-10, SVC-30 |
| Path | A compile-time `str` that names one instance of an interface | SVC-3 |
| Instance | An interface, with its generic arguments, at one path, or at none: its default instance | SVC-3 |
| Bound | Of an instance: an adaptor that a `bind` names serves it | SVC-11 |
| Arrival | What enters a run through a channel: a delta of its result type, which for a scalar, and for an `atomic<V>` whose V is not nullable, is the value. One may stand for several that a native adaptor offered (SVC-16f) | SVC-16, SVC-19 |
| Pending | Of an arrival: held, on a native adaptor's queue or by the run, and not yet delivered | SVC-16, SVC-20 |
| Answered | Of a request: it has its one response, its adaptor's or its time-out's | SVC-7 |
| Atomic | Of an argument: of a type whose connection has no children, `atomic<V>` or a type that is its own `atomic`, so that it is never a part of a value | SVC-42, TYPE-9 |
| Value type | Of an atomic argument's type: V for `atomic<V>`, and otherwise the type itself. Of the key `atomic<V> with key {...}`, `V with key {...}` | SVC-42 |
| Key | Of a request: the tuple of its client's `requestor_id` and its own `request_id` | SVC-9 |
| Delivered | Of a response: the result of its call ticks with it | SVC-8 |
| Feedback | An edge whose value is delivered in the cycle after the one it is published in | TIME-2 |
| Depends | Of an output an adaptor assigns, on an input it reads: a path of connections in the adaptor's graph leads from the input to the output through no channel call, but for one in a child graph | SVC-23 |
| Admission | The checks made before a run's graph starts | RUN-2 |

## Grammar

```ebnf
interface_decl = [ "export" ], ( feed_decl | subscribe_decl | request_decl
                               | publish_decl | channel_decl ) ;
feed_decl = "feed", callable_name, [ generic_parameters ],
            "(", ")", "->", type, [ requires_clause ] ;
subscribe_decl = "subscribe", callable_name, [ generic_parameters ],
                 "(", IDENTIFIER, ":", key_argument, ")", "->", type,
                 [ requires_clause ] ;
key_argument = type, [ key_parts ]
             | "atomic", "<", key_holder, [ "?" ], ">", [ "?" ], [ key_parts ] ;
request_decl = "request", callable_name, [ generic_parameters ],
               configuration_parameters,
               "(", IDENTIFIER, ":", type, ")", "->", type,
               [ requires_clause ] ;
publish_decl = "publish", callable_name, [ generic_parameters ],
               "(", IDENTIFIER, ":", type, ")", [ requires_clause ] ;
channel_decl = "channel", callable_name, [ generic_parameters ],
               "(", [ IDENTIFIER, ":", type ], ")", [ "->", type ],
               [ requires_clause ] ;
adaptor_decl = [ "export" ], "adaptor", callable_name,
               [ generic_parameters ], [ configuration_parameters ],
               serves_clause, [ requires_clause ], block ;
native_adaptor_decl = [ "export" ], "native", "adaptor", callable_name,
                      [ generic_parameters ], [ configuration_parameters ],
                      serves_clause, [ requires_clause ]
                    | "native", "adaptor", callable_name,
                      [ generic_parameters ], [ configuration_parameters ],
                      serves_clause, [ requires_clause ],
                      native_contract_body ;
serves_clause = "serves", served, { ",", served } ;
served = ( IDENTIFIER | qualified_name ), [ generic_arguments ] ;
bind_statement = "bind", [ operator_configuration ], bind_target,
                 [ "at", const_expression ] ;
bind_target = ( IDENTIFIER | qualified_name ), [ generic_arguments ],
              [ operator_configuration ] ;
interface_reference = ( IDENTIFIER | qualified_name ), [ generic_arguments ],
                      operator_configuration ;
output_assignment = ( IDENTIFIER | qualified_name ), "=", expression ;
status_assignment = ( IDENTIFIER | qualified_name ), ".", member_name,
                    "=", expression ;
```

`callable_name`, `qualified_name` and `member_name` are in
[units and names](units-and-names.md), `configuration_parameters` in
[functions](functions-and-phases.md), `generic_parameters`,
`generic_arguments` and `requires_clause` in
[generics](generics-and-operators.md),
`operator_configuration` and `const_expression` in
[expressions](expressions-and-bindings.md), `block` in
[control flow](control-flow-and-sources.md), and `native_contract_body` in
[native boundaries](native-boundaries.md). A call of an interface, a
receiving form (SVC-16) and a member read through an interface's name
are written with the productions of expressions. An `output_assignment`
is a statement of an adaptor's body whose name resolves to an interface
the adaptor serves (SVC-10, UNIT-10): `ticks = x` is then one, and no
`assignment` (EXPR-3). A statement of the form of a
`status_assignment` is one where its name resolves to an interface,
and SVC-49 says which are accepted: the `status` of a channel that
the adaptor serves. The
first braces of a `bind_statement` are the options of `bind` itself
(SVC-20), and those after the name the adaptor's (SVC-11).

## Model

| Construct | Role | Callers |
| --- | --- | --- |
| `feed` | No input, one shared output | Any number |
| `subscribe` | A stream for each key; equal keys share one | Any number |
| `request` | One request, one correlated response | Any number |
| `publish` | One input from each client, no output | Any number |
| `channel` | The link to the outside: at most one input and one output | At most one, an adaptor |
| `adaptor ... serves ...` | An HGL graph that implements interfaces | |
| `native adaptor ... serves ...` | Target code that implements a `channel` | |
| `bind ... [at "path"]` | Chooses an implementation; in applications and tests only | |

Accepted illustration, a fragment of a module `examples.market`, with
the bodies of its graphs and of its entry `strategy` left out. A `Msg`
is all that one cycle sends, or that one arrival brings: it holds
orders or replies, each with its request's [key](#terms), the keys of
`quotes` that joined and that left, and the ticks and prices that
came. The channel's
result is an `atomic<Msg>`: each arrival is a delta of an
`atomic<Msg>`, which is the message (TYPE-16), so the list that
`burst` gives is of the messages that arrived (SVC-16).
`outbound` makes one `Msg` in a cycle, of every request that joined
`place.requests` in it, with its key, and of the changes of the keys in
use. `quotes_of` reads both of its arguments: it gives an entry for each
key in use, from the messages that quote it. `acks_of` reads the
messages alone: it gives each reply's outcome under the key the reply
carries. So the link carries each order's key out and back, and
nothing else matches a reply with its request (SVC-9).

```hgl
export feed ticks() -> Tick
export subscribe quotes(symbol: str) -> f64
export request place{timeout: duration = 5s}(order: atomic<Order>) -> response<atomic<Order>, Ack>

channel fix_channel(send: Msg) -> atomic<Msg>

struct Tick {
    symbol: str
    price: f64
}

struct Order {
    symbol: str
    quantity: i64
    price: f64
}

struct Ack {
    accepted: bool
}

struct Sent {
    key: tuple<requestor_id, request_id>
    order: Order
}

struct Reply {
    key: tuple<requestor_id, request_id>
    ack: Ack
}

struct Msg {
    orders: list<Sent>
    replies: list<Reply>
    joined: set<str>
    left: set<str>
    ticks: list<Tick>
    prices: dict<str, f64>
}

fn outbound(requests: dict<tuple<requestor_id, request_id>, atomic<Order>>, keys: set<str>) -> Msg { /* body left out */ }
fn ticks_of(msgs: atomic<list<Msg>>) -> Tick { /* body left out */ }
fn quotes_of(msgs: atomic<list<Msg>>, keys: set<str>) -> dict<str, f64> { /* body left out */ }
fn acks_of(msgs: atomic<list<Msg>>) -> dict<tuple<requestor_id, request_id>, result<Ack, error>> { /* body left out */ }

export adaptor fix serves ticks, quotes, place {
    let msgs = burst(fix_channel(outbound(place.requests, quotes.keys)))
    ticks = ticks_of(msgs)
    quotes = quotes_of(msgs, quotes.keys)
    place = acks_of(msgs)
}

export native adaptor fix_socket{host: str, port: i64} serves fix_channel

export fn strategy() -> i64 { /* an entry that calls the services; body left out */ }
```

Accepted illustration, an application over [`examples.market`](#model),
which binds the adaptor and its channel twice, once at the default
instance and once at a path:

```hgl
application examples.market.live

use examples.market as market

bind market::fix
bind{max_pending: 10_000} market::fix_socket{host: "fix.example", port: 9876}
bind market::fix at "venue.b"
bind market::fix_socket{host: "fix-b.example", port: 9876} at "venue.b"

run market::strategy()
```

Accepted illustration, bounded fragment replacing the default socket
binding in [`examples.market.live`](#model). After injection the option
reads the supplied configuration (UNIT-14, RUN-6, SVC-11, item 4).
The host is `"a"` if the start is omitted and `"b"` if supplied.
Conformance planned.

```hgl
inject run_config
bind market::fix_socket{host: if run_config.start == null { "a" } else { "b" }, port: 9876}
```

Accepted illustration, a fragment of a graph of [`examples.market`](#model),
which declares `ticks`, `quotes` and `place`, with `order` a connection
of `atomic<Order>`. A client calls a service as it calls a function:

```hgl
let last = ticks()
let px = quotes("ABC")
let ack = place(order)
let ack_fast = place{timeout: 1s}(order)
let px_b = quotes{path: "venue.b"}("ABC")
```

`ack` is a connection of `response<atomic<Order>, Ack>` under the
declared time-out of five seconds, and `ack_fast` under one second. They
are two clients: every tick of `order` is a request of each (SVC-6),
with a key of its own (SVC-9), and `fix` sends both in that cycle's one
`Msg`.
`px_b` reads
the instance of `quotes` at `"venue.b"`, which the second `fix` serves
through the channel bound at that path (SVC-12). Conformance planned.

## Interfaces

- **SVC-1.** An adaptor implements interfaces, and nothing else is an
  adaptor. What brings an outside event into a run, or takes what is
  sent on a channel out of it, is an adaptor that serves that channel
  (SVC-13). What shares one stream or one call among many graphs is an
  adaptor that serves a service. An adaptor serves one interface or
  more. What a node or a value function writes itself, core's `write`
  among it, is no channel traffic and needs no adaptor.
- **SVC-2.** The word that begins an [interface](#terms)'s declaration
  names its kind: `feed`, `subscribe`, `request`, `publish` or
  `channel`. The declaration is a name with a signature, and has no
  body.

  1. A `feed` has no parameter and a result type (SVC-4).
  2. A `subscribe` has one parameter, its key, and a result type
     (SVC-5). SVC-42 gives the types the key may be.
  3. A `request` has one parameter, the request, the result type
     `response<Req, Resp>` with Req its parameter's type, and the one
     configuration parameter `timeout` (SVC-6, SVC-7). A result of
     another type, or with another Req, rejects. SVC-42 gives the
     types Req may be.
  4. A `channel` has at most one parameter and at most one result type
     (SVC-14), and no configuration parameter (SVC-15). SVC-41 gives
     the types of both.
  5. A `feed`, a `subscribe` and a `publish` declare no configuration
     parameter, and a
     `request` no other than `timeout`, which has a default (SVC-7). The
     parameter in parentheses is a plain one: it has no `const`, `var`
     or `ref` mark and no default, and is no pack and takes no function.
     Each of these rejects where it is declared.
  6. An interface is declared where a function is, in a module or an
     application, and is private unless exported, as a function is
     (UNIT-3). Its name is a declaration's (UNIT-5, UNIT-12). A `channel`
     takes `export` as the others do.
  7. `feed`, `subscribe`, `request`, `publish`, `channel` and `adaptor`
     are each a keyword only where a declaration begins: where a
     top-level item of a file begins, after `export` there too, and a
     name follows the word. `adaptor` alone is one after `native` as
     well, and where a
     declaration of a test begins, after `export` there too (TST-1,
     LEX-10): `export adaptor stub serves wire { ... }` in a test is an
     adaptor's declaration, and rejects as an exported declaration of a
     test does (`test.export`).
     `serves`,
     `bind` and `at` are keywords only in their places in an adaptor's
     declaration and in a `bind`. Everywhere else each is an ordinary
     name: `fn feed() -> i64` declares a function, and a statement
     `feed(1)` calls one.
  8. A `publish` has one parameter and no result type (SVC-50,
     SVC-51). SVC-54 gives the types the parameter may be.
- **SVC-3.** An interface's identity is nominal, `(module, name)`, as an
  operator's is (GEN-4). A [path](#terms) tells one bound
  [instance](#terms) of it from another.

  1. A call of an interface takes the option `path` in its configuration
     (EXPR-10): `quotes{path: "venue.b"}("ABC")`. No declaration writes
     `path`: every interface has it, and an interface that declares a
     configuration parameter of that name rejects.
  2. A `path` is a `str` and a compile-time constant (GEN-8, UNIT-13), a
     literal or a constant, in a call's `{path: ...}` and after a
     `bind`'s `at` alike (SVC-11). A value known only when the graph is
     built, a `const` parameter among them, rejects.
  3. A call that writes no `path` names the interface's default instance,
     but for a channel called by an adaptor bound at a path (SVC-12).
  4. So every instance a program calls is known when its run is admitted
     (SVC-11).
  5. A call of a [service](#terms) is written where a call of a temporal
     function is, in composition, with its argument checked as a call's
     is (EXPR-2). In value code and in a hook it rejects (`call.role`).

  SVC-3a. **A service as a function.** A service is to its callers what
  any function is, as an operator is: it fits a function type (FN-17) and
  is given where a function is taken.

  1. A service fits the template of its parameter and its result type
     (FN-17b): `quotes` fits `fn(str) -> f64` and
     `fn(symbol: str) -> f64`, `ticks` fits `fn() -> Tick`, and `place`
     fits `fn(atomic<Order>) -> response<atomic<Order>, Ack>`. A
     `publish` fits one that writes no result (SVC-51, item 5).
  2. It is given by its name, `map(quotes, symbols)` for a `symbols` of
     `list<str>`, and is composed once for each call the taking function
     makes: each is a client. Core's `map` takes the function first, and
     keeps a parameter named `key` for a child's own key (core's MAP-1,
     MAP-9): the parameter of `quotes` has another name, so each child
     gives it its member of `symbols`.
  3. Its options are fixed where it is given, in braces after the name,
     `map(quotes{path: "venue.b"}, symbols)`: an `interface_reference`,
     which is written only as such an argument. Given by its name alone
     it has its default instance, and a `request` its declared time-out.
  4. Given where `const fn(...)` is expected it rejects (`type.mismatch`,
     FN-17a).
  5. A channel is given to no parameter: it is only called, in an
     adaptor's body (SVC-13).

  SVC-3b. **Generic interfaces.** An interface may declare generic
  parameters (GEN-1), and an adaptor serves it generically or for given
  generic arguments.

  1. A call resolves the interface's generic arguments as any call does
     (GEN-2, GEN-8): `latest<f64>("a")`, and with its options
     `latest<f64>{path: "b"}("a")` (GEN-14).
  2. The generic arguments are part of an [instance](#terms), types and
     values alike: with
     `subscribe recent<T, const n: i64>(symbol: str) -> list<T, n>`,
     `recent<f64, 5>` and `recent<f64, 10>` are two instances at one
     path.
  3. An adaptor that declares generic parameters serves an interface
     with them, `adaptor store<T> serves latest<T>`. An adaptor also
     serves one instantiation, `adaptor counts serves latest<i64>`.
     SVC-35 says which of its parameters each served interface names.
  4. `bind store` binds the generic implementation: every instantiation
     of each interface it serves. `bind store<f64>` binds one.
  5. Where the generic implementation is bound, each use instantiates
     it for its generic arguments. Clients with the same generic
     arguments at one path share one graph of it.
  6. A binding for given generic arguments, `bind store<f64>` or
     `bind counts`, specialises: it serves the instances with those
     arguments, and a generic binding of the same path serves the rest.
     Two bindings for the same generic arguments, or two generic ones,
     are two adaptors serving one instance (SVC-11).
  7. A generic interface and a generic adaptor follow a function's
     rules for a generic signature. Their generic parameters are
     declared, defaulted and resolved as a function's are (GEN-1,
     GEN-2, GEN-8, GEN-13), and each may write a `requires` (GEN-3): an
     interface after its result type, or after its parentheses where it
     has none, and an adaptor after its `serves`. A call, a `serves` or
     a `bind` whose generic arguments do not meet an interface's
     `requires` rejects as a call of such a function does. A `serves`
     that gives the adaptor's own generic parameters is judged where
     the adaptor is declared, as a call in a generic function's body
     is (GEN-7c): the adaptor's `requires` states enough to make the
     interface's known to hold, what that asks of an operator aside, and
     where it does not the adaptor rejects (`requires.unmet`). SVC-35
     says which generic parameters of an interface a `serves` writes,
     which interfaces an adaptor
     that declares generic parameters serves, and that such an adaptor
     declares no type pack.
  8. A `bind` that writes generic arguments applies the adaptor to
     them, as a call that writes them applies a function. It rejects
     where it is written, as that call does, where the arguments do not
     meet the adaptor's own `requires` (`requires.unmet`, GEN-3), where
     what the `requires` of an interface it serves asks of an operator
     does not hold of them (`requires.unmet`, GEN-7r), where a place the
     adaptor's parameter stands in does not admit one (GEN-1a), and
     where the instance of its body rejects (GEN-7). That is so whether
     or not anything calls an instance it binds: the binding is built
     and started all the same (SVC-11). SVC-35 says what a generic
     binding does with such arguments.

  Accepted illustration, bounded fragments, with bodies left out. A
  module declares:

  ```hgl
  export subscribe latest<T>(key: str) -> T
  export adaptor store<T> serves latest<T> { /* a graph for any T */ }
  export adaptor counts serves latest<i64> { /* a graph for i64 alone */ }
  ```

  Under `bind store` and `bind counts`, `latest<i64>("a")` is served by
  `counts` and `latest<f64>("a")` by `store` instantiated for `f64`.
  Under `bind store<f64>` alone, `latest<str>("a")` is called and not
  bound, and admission fails (SVC-11).

  Deliberate rejection, bounded fragment: the module also declares
  `export adaptor sums<T> serves latest<T> requires T in {i64, f64}`.
  `bind sums<str>` rejects where it is written (`requires.unmet`), in a
  program that never calls `latest<str>` too. Conformance planned.
- **SVC-4.** A `feed` has no input and one output, which every client
  reads. `ticks()` is the same connection in every graph that calls one
  instance: what the adaptor assigns (SVC-9), valid and ticking alike for
  all. A client that is built while the run is under way reads what the
  feed then holds, as any input bound to a valid endpoint does (CTRL-2).
- **SVC-5.** A `subscribe` gives a stream for each key, and clients of
  one instance with equal keys share it.

  1. The key is a temporal input, as a parameter of a temporal function
     is, and one [atomic](#terms) argument (SVC-42): no tick of it is a
     part of a key. A client joins the key its argument holds. When the
     argument comes to hold another key, the client leaves that key and
     joins the new one (SVC-9).
  2. Two keys are equal where a set holds them as one member (TYPE-1,
     TYPE-25). So a client whose argument changes outside the parts of its
     key stays where it is, and its result does not tick for that.
  3. A client's result is the stream of its key: the entry for that key
     of the dictionary the adaptor assigns (SVC-9), and not valid while
     the dictionary has none.
  4. The adaptor reads the keys as one set (SVC-9), so the key's
     [value type](#terms) is one that a set is written with. SVC-42
     gives the types a key may be, and how each other one rejects.
  5. A `subscribe` is also the form for a stream made for one user: the
     key is that user's request value.
  6. How a client's result follows its key, and whether a client ticks
     where it joins one, are another rule's (SVC-37).
- **SVC-6.** A `request` is a request and its reply. Its argument is one
  [atomic](#terms) argument (SVC-42), so each tick of it gives a whole
  value. Each tick is one request, that value, and has exactly one
  response (SVC-7), or none where its client is removed first (SVC-9) or
  the run ends first (RUN-4). A tick of a value equal to an earlier one
  is another request, with a [key](#terms) and a response of its own,
  whether or not the earlier one is still outstanding (SVC-9). No
  marker type names a request: the parameter's type is the request's
  own (SVC-42).

  Expected observation, in [`examples.services.desk`](#timing), with
  `doubled` bound to an adaptor that answers each request three cycles
  after it reads it: a client's argument publishes 4, and 4 again in
  the next cycle. They are two requests with two keys, both outstanding
  for a time, and the client is delivered two responses, the second a
  cycle after the first. Conformance planned.
- **SVC-7.** A call of a `request` gives a connection of
  `response<Req, Resp>`, which holds the request that was sent and its
  outcome.

  1. `response<Req, Resp>` is core's type, which declares its two
     members (CSVC-7). Its `.request` is the Req sent, and its
     `.outcome` a `result<Resp, error>`, read or given as a connection
     as any such result is (ERR-3, ERR-5, ERR-15). The error type is
     the built-in `error`: the
     response has no error type parameter.
  2. A time-out, a rejection by the adaptor, and a failed channel that
     the adaptor reports (SVC-17) are each an `Err`.
  3. Client code holds no correlation id: the response carries its
     request.
  4. A `request` declares the configuration parameter `timeout`, a
     `duration` with a default,
     `request place{timeout: duration = 5s}(order: atomic<Order>) -> ...`. A
     call may give another, `place{timeout: 1s}(order)` (FN-18). The
     value is fixed when the graph is built, as a `const` parameter's is
     (FN-1), with the mark written or not: it is never a connection,
     which FN-18 makes of an unmarked configuration parameter of a
     temporal function, and a connection given to it rejects. A
     `request` that declares no `timeout`, one of another type, or one
     with no default rejects. A `timeout` of zero or less rejects: a
     declared default where it is declared, and a call's where the call
     is checked, or, where only the building of the graph gives its
     value, it fails the graph's construction (RUN-4).
  5. The run alone enforces the time-out. It [answers](#terms) a
     request at most once, with a reply it takes from the adaptor
     (SVC-9) or with the `Err` of a time-out (core's CSVC-7).
     A cancelled request has no answer.
  6. The call receives exactly one response per request unless
     the client is removed (SVC-9) or the run ends (RUN-4, core's
     CRUN-2) before delivery (SVC-8). In either case the run drops
     any response still awaiting delivery.
  7. Core's
     [services contract](https://github.com/hhenson/hgl_core/blob/main/spec/services.md#time-outs-and-responses)
     gives the order for an outstanding request in one cycle (CSVC-26).
     Cancellation takes precedence over a reply, and a reply over a
     time-out. Core also gives the cycle a time-out is due in (CSVC-25)
     and its error code (CSVC-16). A request is answered in the cycle
     the run takes its response, even if the response is
     [delivered](#terms) later (CSVC-35).
- **SVC-8.** Each response belongs to its request, and a call is
  delivered at most one response in a cycle: the others wait. A response
  that the adaptor publishes, whose call has none waiting, is delivered
  in the cycle SVC-22 and SVC-24 give. One answered while its call still
  has another to deliver, from that cycle or from an earlier one,
  however the adaptor published them, one by one or together, is
  delivered in a later cycle, which core schedules (CSVC-7). No adaptor
  publishes the response of a time-out, so SVC-22 and SVC-24 give it no
  cycle. Core gives the cycle that delivers one, and the cycle of
  each response that waits (CSVC-27). The order in which the responses
  that wait are delivered is not guaranteed: the run makes a light best
  effort at the order their requests were sent, and a program relies on
  none (CSVC-17). A call takes one request at a time, and no option
  gives its responses as a list: `burst` and `conflate` apply to a
  channel call alone (SVC-16). The adaptor still reads its outstanding
  requests together (SVC-9).
- **SVC-35.** An adaptor that declares generic parameters serves an
  interface with exactly those parameters, each written alone and once. So
  the generic arguments of any call that the interface admits give the
  whole instantiation that serves it.

  Accepted illustration, complete module:

  ```hgl
  module examples.services.generic_echo

  subscribe echoed<T>(key: T) -> T requires T in {i64, str}

  const fn same<T>(keys: set<T>) -> dict<T, T> requires T in {i64, str} {
      var entries: dict<T, T> = {:}
      for key in keys { entries[key] = key }
      return entries
  }

  adaptor echo<T> serves echoed<T> requires T in {i64, str} {
      echoed = same(echoed.keys)
  }

  fn number(key: i64) -> i64 => echoed(key)

  fn text(key: str) -> str => echoed(key)

  test generic_echo {
      bind echo
      assert eval number(key: [3]) == [_, 3]
      assert eval text(key: ["a"]) == [_, "a"]
  }
  ```

  The one `bind echo` serves the call with an `i64` and the call with a
  `str`. SVC-35d lists forms that reject.

  Of an adaptor that declares generic parameters, for each interface it
  serves:

  - It writes every parameter once, each alone as one argument, in any
    order, and no other argument.
  - Every generic parameter of the interface has its argument so written,
    and none is left to a default (GEN-8d): the adaptor's parameters and the
    interface's pair off, one for one.
  - Each is of the kind of the interface's parameter it is written for, a
    type or a value (GEN-13a), and a value parameter has that parameter's
    type, its `?` included (GEN-13b).
  - So no two instantiations of one adaptor serve one instance (SVC-3b).

  Of an adaptor with no generic parameter: it writes every generic argument
  of a served interface, each as a type or a constant expression (GEN-8),
  and none is left to a default there either.

  Any other `serves` rejects where the adaptor is declared.

  SVC-35a. **The type of a value parameter.** The adaptor's value parameter
  has the type that the interface's has, or none where the interface leaves
  it to the call.

  For `feed span<N>() -> rolling_window<f64, N>`, `span<5>()` and
  `span<5s>()` are both calls, and `adaptor windows<N> serves span<N>`
  serves both.

  1. The type of an interface's value parameter is the one it writes,
     `const n: i64`, or, where it writes none, the one its places give it:
     the size of a list is an `i64` (TYPE-10).
     - The adaptor's parameter has that type, whether it writes it or writes
       none.
     - A parameter of the adaptor written with neither `const` nor a type
       takes its kind from the parameter it is written for, as an argument of
       a generic type does (GEN-13a), and its type with it.
  2. Where the interface leaves the type of a value parameter to each call's
     argument, with a `requires` on `type(N)` or with none (GEN-13b), the
     adaptor's parameter is written with no type, `<N>` and never
     `<const N: i64>`.
     - It is written for no parameter of another served interface that gives
       it a type (item 1).
     - It has in each instantiation the type of that call's argument. One
       that had a type would serve only the calls whose argument has that
       type.
     - The size of a `rolling_window` is so left where the parameter is the
       size of no list: it is a tick count, an `i64`, or a `duration`, as
       each call's argument is (TYPE-11).

  SVC-35b. **What no parameter of an adaptor is written for.** Only an adaptor
  with no generic parameter serves an interface that declares a type pack, or
  a parameter whose kind its signature does not determine.

  For `feed packed<...Ts>() -> tuple<...Ts>`,
  `adaptor both serves packed<i64, str>` is accepted, and
  `adaptor wide<...Ts> serves packed<...Ts>` rejects.

  3. A type pack is neither a type nor a value (GEN-13), and a parameter
     whose kind the interface's signature does not determine is a type or a
     value as each call supplies it (GEN-13a, item 4, GEN-14b). No parameter
     of an adaptor is written for either.
     - So an adaptor that declares generic parameters serves no interface
       that declares one of the two, and declares no type pack of its own.
     - An adaptor with no generic parameter serves an instantiation of such
       an interface, its arguments written as a call writes them (GEN-8).

  SVC-35c. **Arguments that the adaptor does not admit.** An instance that
  a generic binding cannot be instantiated for is still that binding's.

  Deliberate rejection, bounded fragment: for `feed first<T>() -> T`,
  `feed sums<T>() -> T requires add_(T, T) -> T` and
  `adaptor both<T> serves first<T>, sums<T>`, a run under `bind both` that
  calls `first<bool>()` alone fails admission: a `bool` has no `+`, which
  `sums` asks for.

  4. A generic argument may be one that the binding does not admit. What
     does not admit it is one of these:
     - a place the adaptor's own parameter stands in (GEN-1a);
     - its `requires` (GEN-3, SVC-3b);
     - what the `requires` of an interface it serves asks of an operator
       (GEN-7r);
     - its body (GEN-7).
  5. Such an argument leaves the instance that binding's, and it passes to
     no other adaptor: a run that calls the instance under the generic
     binding fails admission, where the adaptor bound to each instance
     called is checked (RUN-2, SVC-11).
  6. A `bind` that writes such arguments itself rejects where it is written,
     called or not (SVC-3b).

  SVC-35d. **Forms that reject, and forms that are accepted.** Each `serves`
  here is judged by SVC-35, SVC-35a and SVC-35b.

  Deliberate rejections, bounded fragments, for
  `feed first<T>() -> T`, `feed second<U>() -> U`,
  `subscribe latest<T>(key: str) -> T`,
  `subscribe table<K, V>(key: K) -> V`, each of whose instantiations
  has a K that SVC-42 admits,
  `feed fixed<const n: i64>() -> list<i64, n>`,
  `feed item<const n: i64?>() -> i64`,
  `subscribe lately<T, const n: i64 = 5>(key: str) -> list<T, n>`,
  `feed sized<N>() -> list<i64, N>`,
  `feed tagged<N>() -> i64 requires type(N) in {i64, str}`,
  `feed span<N>() -> rolling_window<f64, N>`,
  `feed packed<...Ts>() -> tuple<...Ts>` and `feed free<X>() -> i64`:

  | Declared | Rejects because |
  | --- | --- |
  | `adaptor pair<T, U> serves first<T>, second<U>` | Each leaves a parameter out: under `bind pair` a call `first<i64>()` gives no U |
  | `adaptor list_store<T> serves latest<list<T>>` | An argument is built from a parameter: beside `adaptor store<T> serves latest<T>`, both would serve `latest<list<i64>>` |
  | `adaptor str_keys<V> serves table<str, V>` | An argument stands beside a parameter: it serves some instantiations of `table` and not every one (SVC-3b) |
  | `adaptor zero<const n: i64> serves fixed<n * 0>` | An argument is built from a parameter: `fixed<0>()` gives no `n` |
  | `adaptor twin<T> serves table<T, T>` | A parameter is written twice |
  | `adaptor numbers<const n: i64> serves item<n>` | A value parameter has a narrower type than the interface's `i64?`: under `bind numbers` the call `item<null>()` would have no instantiation |
  | `adaptor half<T> serves lately<T>` | A parameter of the interface is left to its default: of the instantiations for `f64` it would serve `lately<f64, 5>` alone, and beside `adaptor whole<T, const n: i64> serves lately<T, n>` both would serve that one |
  | `adaptor ints<const N: i64> serves tagged<N>` | The interface leaves the type of `N` to the call: under `bind ints` the call `tagged<"a">()` would have no instantiation |
  | `adaptor texts<const N: str> serves sized<N>` | The size of a list is an `i64` |
  | `adaptor counts<const N: i64> serves span<N>` | The size of a window is a tick count or a duration as the call writes it: under `bind counts` the call `span<5s>()` would have no instantiation |
  | `adaptor mix<N> serves sized<N>, tagged<N>` | `sized` gives `N` the type `i64`, and `tagged` leaves its type to the call: `tagged<"a">()` would have no instantiation |
  | `adaptor wide<...Ts> serves packed<...Ts>` | A type pack: no parameter of an adaptor is written for one |
  | `adaptor every<X> serves free<X>` | The signature of `free` gives `X` no kind |

  `adaptor store<K, V> serves table<K, V>`,
  `adaptor swapped<V, K> serves table<K, V>`,
  `adaptor optional<const n: i64?> serves item<n>`,
  `adaptor whole<T, const n: i64> serves lately<T, n>`,
  `adaptor five serves lately<f64, 5>`,
  `adaptor lists<N> serves sized<N>`,
  `adaptor counted<const N: i64> serves sized<N>`,
  `adaptor tags<N> serves tagged<N> requires type(N) in {i64, str}`,
  `adaptor windows<N> serves span<N>`,
  `adaptor both serves packed<i64, str>` and
  `adaptor one serves free<i64>` are each accepted.
  Conformance planned.
- **SVC-36.** What is sent crosses whole. A `request`'s argument and a
  `subscribe`'s key are [atomic](#terms) (SVC-42): each tick of one
  gives a whole value, and none is a part of a request or of a key.
  Everything else that is sent goes by a channel: a tick of a channel
  call's argument that leaves the connection no whole value to read
  (TIME-1) sends nothing, and is no failure. The next tick that leaves
  a whole value is sent (core's CSVC-20). That is so whatever serves
  the channel: a native adaptor's entry for what is sent takes a value
  of the parameter's type (core's CSVC-9), and an HGL adaptor reads the
  same. This rule is of what a call sends, and of nothing that comes
  back. An arrival is a delta of the result type, and need leave no whole
  value to read: a tick of what an HGL adaptor assigns makes an arrival
  whatever it leaves unset (SVC-16, item 7). What a native adaptor
  offers is a delta too (SVC-16, item 8), and need leave no whole value
  either: an offer that is accepted makes an arrival of its own or joins a
  pending one (SVC-16f). What a client gives a `publish` is not sent in this
  rule's sense: its adaptor receives the client's stream itself (SVC-50).

  Accepted illustration, bounded fragment: with a struct `Pair` that
  has two fields, `a` and `b`, each an `i64`, and
  `channel pairs(send: Pair)`, the argument of the adaptor's call
  `pairs(pair)` publishes
  `delta<Pair>(a: 1)` in one cycle and `delta<Pair>(b: 2)` in the next.
  The first cycle sends nothing. The second sends one value,
  `Pair(a: 1, b: 2)`. Conformance planned.
- **SVC-37.** A client's result follows its key as a read of the
  assigned dictionary under a key that is a connection does (TIME-10).

  1. A key is atomic (SVC-42), so a client's argument is valid, with a
     whole key, or is not valid. A client whose argument is not valid
     holds no key (core's CSVC-29): it is then counted in no entry of
     `keys` (SVC-9), and its result is not valid.
  2. It leaves its key in the cycle its argument
     stops being valid, as in the cycle the argument comes to hold
     another key (SVC-5), and joins the key the argument holds in the
     first cycle it is valid again.
  3. When the selection first designates an endpoint or changes to
     one (TIME-10), the client samples that endpoint if it is valid
     in that cycle. This includes a missing key appearing with a
     valid entry. The sample gives one tick, even without a
     publication. For ordinary data the delta gives what the stream
     holds, and names as removed what the client held under another key
     and holds no more (CTRL-13). A window at any depth in the sample has no
     delta, even on its first arrival (TYPE-11).
     A key can be present with an invalid endpoint. The client
     already follows that endpoint. While the selection stays the
     same, the client receives each tick in the cycle it occurs.
     An ordinary arrival that makes a window valid keeps its delta.

  Accepted illustration, in [`examples.services.desk`](#timing), with
  `fn both(a: i64, b: i64) -> i64 => scaled(a) + scaled(b)` added:
  `eval both(a: [3], b: [_, _, 3])` is `[_, _, 60]`. The second client
  joins the key 3 in the third cycle, where `desk` publishes nothing:
  it ticks with the 30 that the stream holds. `scaled.keys` is `{3}`
  from the second cycle on: until the third the second client's
  argument is not valid, and it holds no key (core's CSVC-29).

  Accepted illustration, bounded to two clients of one `subscribe`
  key. Its stream is a `rolling_window<i64, 3>` holding 1, 2 and 3.
  Let 4 arrive as the second client joins. Both clients tick and read
  `[2, 3, 4]`. The first has delta 4 and the second has no delta.
  Both have delta 5 if 5 arrives in the next cycle. Conformance planned.

  Accepted observations (EXPR-9, TIME-10). A client holds key 1
  from 0us. Its result is a `rolling_window<i64, 3>`. In both
  cases 4 and 5 arrive at 1us and 2us. Conformance planned.

  - The adaptor assigns `{1: w, 2: other}`, where `w` and `other`
    are connections of `rolling_window<i64, 3>`. At 0us `other`
    is valid and `w` has never published. Both keys are present.
    The client already follows `w` and gets deltas 4 and 5.
  - The assigned dictionary lacks key 1 at 0us. The entry first
    appears with 4 at 1us. The client samples the window then,
    ticking with no window delta. It gets delta 5 at 2us.
- **SVC-42.** The parameter of a `request` and the key of a `subscribe` are
  each one [atomic](#terms) argument with no `?`: neither is ever a part of
  a value, and neither is null.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.services.atomic_arguments

  struct Pair {
      a: i64
      b: i64
  }

  subscribe held(key: atomic<Pair>) -> i64
  subscribe first(key: atomic<Pair> with key {.a}) -> i64
  subscribe at_desk(key: atomic<tuple<str, Pair with key {.a}>>) -> i64
  request summed{timeout: duration = 1s}(pair: atomic<Pair>) -> response<atomic<Pair>, i64>
  request quote{timeout: duration = 1s}(price: f64) -> response<f64, i64>

  # expect-error(type, "key.unstable")
  subscribe priced(key: f64) -> f64
  ```

  An `f64` is a request, and no key. So is an `atomic<Order>` whose `Order`
  has an `f64` field.

  The items are numbered through the sub-rules.

  1. The parameter's type is `atomic<V>`, or a type S that is its own atomic,
     `atomic<S>` being S (TYPE-9): `str`, `i64`, an enum.
     - A connection of it has no children, so it is valid, with a whole value,
       or is not valid, and each tick of it gives a whole value.
     - Its [value type](#terms) is V, or that S.

  SVC-42a. **The type of a key.** A key's value type is one that a set is
  written with, as an adaptor reads the keys of a `subscribe` as a set of it
  (SVC-9).

  For the declarations of [`examples.services.atomic_arguments`](#interfaces):

  | The `subscribe` | Its adaptor reads | And assigns |
  | --- | --- | --- |
  | `held` | `held.keys`, a `set<Pair>` | |
  | `first` | `first.keys`, a `set<Pair with key {.a}>` | A `dict<Pair with key {.a}, i64>` |
  | `at_desk` | `at_desk.keys`, a `set<tuple<str, Pair with key {.a}>>` | |

  Expected observation, with two clients of `first`: the one gives
  `Pair(a: 1, b: 2)`, and the other `Pair(a: 1, b: 3)` a cycle later. They
  share a stream, and `first.keys` has the `Pair(a: 1, b: 2)` alone, also
  when the first client has gone and the second has not.

  2. It is an ordinary value type (TYPE-12), with no `?` (TYPE-14), that
     holds no `f64` at any depth (TYPE-1).
     - Of an abstract struct in it that is written without its key's parts,
       the value that a client gives is asked this: a client that gives a
       struct with an `f64` fails, or rejects where its argument has that
       struct's type (TYPE-1).
     - A key may be written with its parts, `atomic<Pair> with key {.a}`: its
       value type is then `Pair with key {.a}`, and no other field of the
       `Pair` is asked this (TYPE-25).
     - In a tuple, or another type that TYPE-25's condition 9 names, the parts
       stand inside the `atomic`, `atomic<tuple<str, Pair with key {.a}>>`.
     - The parts say which clients share a stream.
     - What a client gives, and the template that the service fits (SVC-3a),
       have the type without the key's parts (TYPE-25, condition 7),
       `atomic<Pair>` or `atomic<tuple<str, Pair>>`.

  SVC-42b. **The type of a request, and what rejects.** A request may hold an
  `f64`, as it is part of no key.

  Deliberate rejections, bounded fragments, for the `Pair` of
  [`examples.services.atomic_arguments`](#interfaces):

  | Declared | Rejects because |
  | --- | --- |
  | `subscribe split(key: Pair) -> i64` | A composite type with no `atomic` |
  | `request parts{timeout: duration = 1s}(pair: Pair) -> response<Pair, i64>` | The same |
  | `request maybe{timeout: duration = 1s}(value: i64?) -> response<i64?, i64>` | A `T?` |
  | `request ask{timeout: duration = 1s}(w: rolling_window<f64, 5>) -> response<rolling_window<f64, 5>, i64>` | A type that is not atomic |

  3. A request's value type is any ordinary value type (TYPE-12) that is no
     `T?`, an `f64` and a type that holds one among them. A request is the
     value of its entry of `requests` and part of no key (SVC-9), so its type
     need not be one that a key is written with.
  4. A `subscribe` or a `request` that declares another type rejects where it
     is declared.
     - An ill-formed key type rejects with its own code before key
       eligibility is tested: `delta.unsupported_shape` for `delta<signal>`
       (TYPE-16a; `subscribe pulse(key: delta<signal>) -> i64`),
       `signal.position` for any other `signal`, with `?` or without
       (TYPE-12; `subscribe ticks(key: signal?) -> i64`),
       `endpoint.position` for an `endpoint` type (TYPE-12), and
       `type.not_ordinary` for a non-ordinary type under `?` (TYPE-14).
       Otherwise, a well-formed key whose value type no set is written with
       has the code a `set` of that type has: `key.unstable` for an `f64`,
       `nullable.key` for a `?`, and `type.not_ordinary` for a
       `rolling_window` or an `atomic` in it.
     - For a key and for a request alike, a type that is not atomic rejects, a
       composite type written with no `atomic` among them, `Pair` for a struct
       `Pair`, and so does a `?` on an `atomic`, `atomic<Pair>?`.
     - A request whose value type is a `T?`, `i64?` or `atomic<Pair?>`,
       rejects.

  SVC-42c. **A type written with a generic parameter.** It is judged with the
  generic arguments in place.

  For a key written `T`, a call that binds T to `f64` rejects. A key written
  `atomic<tuple<T, f64>>` rejects where it is declared.

  5. Where the type is written with a generic parameter of the declaration,
     alone or at any depth, as `atomic<tuple<T, i64>>` is, this rule asks the
     same of the type with the generic arguments in place, as each place a
     type parameter stands in asks of what is bound to it (GEN-1a).
     - Each instantiation is tested, wherever a call, a `serves` or a `bind`
       gives its arguments: one that makes it a type that this rule does not
       admit rejects, as `T` bound to `f64` does for a key of that type, and
       as `K` bound to a struct `Pair` does for a key written `K`.
     - A type that this rule does not admit whatever the arguments rejects
       where it is declared.
  6. This rule is for the parameter alone. The Resp of a `request` is held in
     a `result<Resp, error>`, and the result types of a `feed` and of a
     `subscribe` are not narrowed here.

  Conformance planned.
- **SVC-50.** A `publish` is a service that takes one ticking input and
  has no output: a client gives it a stream and reads nothing back.

  1. It has no key. What is published under keys is published as a
     dictionary.
  2. The run gives each client of a `publish` a `requestor_id`, as it
     gives each client of a `request` one (SVC-9).
  3. An adaptor serves a `publish`, as it serves any service (SVC-1).
     It receives the stream of each client, with that client's
     `requestor_id`, as an input of its graph, and its body connects
     the streams as it chooses: to a node, to a channel call, or to
     anything else that composition writes. It assigns nothing for a
     `publish`.
  4. How the streams of different clients are combined is the
     adaptor's graph's alone. The language gives no merge of them and
     no order among them.
  5. Nothing stands between a client and the adaptor. The language and
     core hold no queue of what is published, no bound on it and no
     option for one: nothing is dropped or merged for want of room,
     and nothing waits for it. Each tick of a client's stream is the
     adaptor's to read in one cycle, and SVC-53 says which. A
     feedback is no queue, and the end of a run is as for any
     fed-back value: what a feedback has not delivered when the run
     ends is not delivered, and no cycle runs for it (core's
     CSVC-43). Where the adaptor's body sends what it
     reads on a channel, that sending has the channel's rules (SVC-18,
     SVC-25), and whatever buffering the link needs is its
     implementation's.
  6. A `publish` has no reply. A client that wants a stream back calls
     a `feed` or a `subscribe` beside it, which the same adaptor may
     serve (SVC-10).
- **SVC-51.** `publish name(parameter: T)` declares a
  `publish`: the word, a name, generic parameters where it has them
  (SVC-3b), one parameter in parentheses, and no result type, the
  grammar's `publish_decl`.

  1. `publish` is a keyword where `feed` is one, and an ordinary name
     everywhere else (SVC-2, item 7, LEX-10).
  2. A `publish` declares no result type and no configuration
     parameter, and its parameter is a plain one, as SVC-2, item 5,
     has it. Each other form rejects where it is declared.
  3. The types that T may be are SVC-54's.
  4. A client calls a `publish` as it calls a function that declares
     no result (FN-7): the call is a statement of composition,
     `audit(event)`, or `audit{path: "b"}(event)` for the instance at a
     path (SVC-3). `path` is its only option. Its argument is a
     temporal input, checked as a call's is (EXPR-2). A call written
     where a value is needed rejects, as that of any function with no
     result does.
  5. A `publish` fits a function type that writes no result (FN-17c),
     `fn(Event)` for `publish audit(event: Event)`, and is given by its
     name as any service is (SVC-3a).

  Accepted illustration, bounded fragment:

  ```hgl
  struct Event {
      who: str
      what: str
  }

  export publish audit(event: Event)
  export publish marks(by_symbol: dict<str, f64>)
  ```

  The clients of `marks` publish under keys (SVC-50). In a graph of
  that module, with `event` a connection of `Event`, `audit(event)` is
  a client.
  Deliberate rejections, in that module:
  `publish audit(event: Event) -> i64`, a result
  type; `publish audit{level: i64 = 1}(event: Event)`, a configuration
  parameter; `publish audit()`, no parameter; and
  `let sent = audit(event)` in a graph, a call where a value is
  needed. Conformance planned.
- **SVC-54.** The parameter of a `publish` is a temporal input of any
  type that is written with no `signal` at any depth, the argument of
  a `delta` aside (TYPE-12), and it has no `?`.

  1. An adaptor reads what is published as the entries of a
     dictionary (SVC-52), and a `signal` is the value of no entry and
     has no delta (TYPE-12, TYPE-16).
  2. It has no `?`: a client always gives a stream.
  3. It is not narrowed to an atomic type, as a request's is
     (SVC-42), nor to a type that a channel carries (SVC-41). A
     struct, a dictionary or a list is published as it ticks, a tick
     of one field among them (SVC-52). A `rolling_window` is
     published, alone or at any depth: SVC-52, item 5, says how an
     entry that is one ticks, and SVC-53, item 7, how one crosses a
     feedback.
  4. A `publish` that declares another type rejects where it is
     declared. Where the type is written with a generic parameter of
     the `publish`, alone or at any depth, each instantiation is
     tested, wherever a call, a `serves` or a `bind` gives its
     arguments, as SVC-41 tests a channel's (GEN-1a).

  Accepted illustration, bounded fragments, for the struct `Event`
  that the illustration of [SVC-51](#interfaces) declares:
  `publish audit(event: Event)`,
  `publish marks(by_symbol: dict<str, f64>)`,
  `publish filed(event: atomic<Event>)`, an atomic type,
  `publish recent(prices: rolling_window<f64, 5>)`, a window, and
  `publish held(by_symbol: dict<str, rolling_window<f64, 5>>)`, a
  window at depth.
  Deliberate rejections, for that `Event`: `publish beats(beat: signal)`;
  `publish audit(event: Event?)`, a `?`; and, for
  `publish sent<T>(value: T)`, the instantiation `sent<signal>`,
  where `sent<i64>` and `sent<rolling_window<f64, 5>>` are accepted.
  Conformance planned.

## Adaptors

- **SVC-9.** An adaptor sees the clients of each service it serves together,
  through that service's name, and what is sent on a channel it serves.

  | Kind | Reads | Assigns |
  | --- | --- | --- |
  | `feed ticks() -> T` | Nothing | A connection of T |
  | `subscribe quotes(symbol: K) -> V` | `quotes.keys`, a set of K's [value type](#terms): the keys in use | A dictionary from that type to V: the stream of each key |
  | `request place(order: Req) -> response<Req, Resp>` | `place.requests`, a dictionary of requests under their [keys](#terms) (item 2) | A dictionary of outcomes under the same keys (item 3) |
  | `publish audit(event: T)` | `audit.event`, a dictionary from `requestor_id` to T: the stream of each client under its `requestor_id`. The member has the parameter's name (SVC-52) | Nothing |
  | `channel wire(send: S) -> R`, served in HGL (SVC-28) | What is sent on it, a connection of S | A connection of R: each tick is one arrival (SVC-25), and so is its becoming not valid where it held a part (SVC-16e), but where no call names the instance (item 7) |

  In [`examples.services.desk`](#timing), `desk` reads `scaled.keys`, every
  key that a client of `scaled` holds, and assigns one dictionary with a
  stream for each. It reads `doubled.requests`, and assigns an outcome for
  each request under that request's key.

  The items are numbered through the sub-rules.

  SVC-9a. **The keys of a `subscribe`.** `keys` is a set: two clients of one
  key are one member.

  The two clients of `first` in [SVC-42a](#interfaces) give two values of one
  key, and `first.keys` has the earlier alone.

  1. A key is in `keys` while one client or more holds it.
     - A key that the dictionary has and `keys` has not reaches no client.
     - Of a key with parts, `keys` has the value of the client that joined it
       first, for as long as the key is in it, that client gone or not
       (TYPE-25, condition 4).
     - Where two join it first in one cycle, it is the value of one of them,
       and which is not said.

  SVC-9b. **Requests and replies.** A reply answers the outstanding request
  whose key it is assigned under. With no such request it is dropped.

  In [`examples.market`](#model) the key goes out with each order and comes
  back with its reply.

  2. A request is outstanding from when it is sent until it is
     [answered](#terms) (SVC-7) or cancelled (item 4).
     - Core gives the cycles in which its entry joins and leaves `requests`
       (CSVC-6, CSVC-15, CSVC-25, CSVC-36).
     - The entry alone does not say whether the request is outstanding.
     - The cycle it is answered in, by a reply or by its time-out, need not be
       the one its response is [delivered](#terms) in (SVC-7, item 7, SVC-8).
  3. When an entry ticks in what the adaptor assigns, the run takes the
     reply for the outstanding request with that key (core's CSVC-26).
     - If there is no such request, the run drops the reply without failure.
     - A reply after a time-out or a cancellation cannot answer a later
       request, even one from the same client with the same value. Core gives
       no request key twice (CSVC-14).
     - The run matches by key alone. The adaptor's graph matches an outside
       reply to its key.

  SVC-9c. **A client that comes and goes.** A client in a child is a client
  while the child is built.

  Expected observation (SVC-7, SVC-9 items 2 to 4). A child of a `map`
  sends a request through a [feedback](#terms). The adaptor reads
  the request and keeps its key. The entry leaves `requests` at the
  start of the cycle in which the time-out is due (CSVC-25). In that
  cycle the adaptor replies under that key and the child is removed
  at a later rank. The request is cancelled. The run takes no reply
  and gives no time-out error. Had the child stayed, the run would
  have taken the reply. Conformance planned.

  4. A client in a child that a temporal `if`, a `switch`, a `map` or a mesh
     builds (CTRL-2, CTRL-7, MESH-2) joins when the child is built and leaves
     when it is removed.
     - Its key leaves `keys` unless another client still holds it.
     - Removal cancels all the client's outstanding requests for the whole
       cycle, even one whose time-out is due in that cycle (core's CSVC-26,
       CSVC-36). No response reaches the removed child.
     - A `feed` has nothing to join or leave.

  SVC-9d. **A request's key.** It is a tuple that the run makes, of who asks
  and of which request it is.

  `map` over `requests` gives an adaptor each request, as `desk` of
  [`examples.services.desk`](#timing) reads them, and what it answers may
  hold the request.

  5. `requestor_id` and `request_id` are core's opaque types: a value of
     either is compared and held in a key, and a program neither constructs
     one nor does arithmetic on it.
     - The run gives each client of a `request`, and each client of a
       `publish` (SVC-50), a `requestor_id`, and each request a `request_id`,
       and a request's key is the tuple of the two.
     - The request is the value of its entry and part of no key, so its type
       is any that SVC-42 admits.
     - Core gives the types of `requests` and of the dictionary assigned for
       a `request`, `dict<tuple<requestor_id, request_id>, Req>` and
       `dict<tuple<requestor_id, request_id>, result<Resp, error>>` (CSVC-6).

  SVC-9e. **A served channel, and a `publish`.** A call's value is given
  to the adaptor whole, where it has a whole value and leaves something to
  publish. Each tick of what the adaptor assigns comes back as an arrival,
  where a call names the instance, and so do the parts it loses in becoming
  not valid, which is no tick (SVC-16e).

  In [`examples.services.wire`](#simulation-and-tests), `echo` reads the 7
  that `listener` sends as `wire.send`, and assigns it back as an arrival.

  6. An adaptor that serves a channel reads nothing where the channel has no
     parameter, and assigns nothing where it has no result type (SVC-14).
     SVC-32 gives the member it reads through. It may assign a status all the
     same (SVC-49).
  7. A call sends a value whole (SVC-36, core's CSVC-20): a tick of a channel
     call's argument that leaves it no whole value to read (TIME-1) sends
     nothing (SVC-25).
     - A value sent is published to what an HGL adaptor reads as a `return`
       of it is (TIME-7), and one which leaves nothing to publish, an empty
       list sent after an empty list, is given to nothing that serves the
       channel, native or HGL (core's CSVC-33).
     - No such test is made of what the adaptor assigns: each tick of it is an
       arrival, that tick's delta, whatever it leaves unset (SVC-16, item 7),
       but for a list's `size_modified`, which SVC-16e gives.
     - What it assigns can become not valid, which is no tick (TIME-7). The
       parts it held are then an arrival too, as removed (SVC-16e).
     - The table has one exception. A tick or such a loss is no arrival where
       no call names the instance that the adaptor serves (SVC-13, item 4):
       nothing would take it, and core has the instance hold none (CSVC-39).
     - A call in a child that is not selected still names its instance, whose
       arrivals are still held meanwhile (SVC-40, item 4, core's CSVC-19).
  8. A `publish` has no output, and its adaptor assigns nothing for it
     (SVC-50). SVC-55 says when a client has an entry of what the adaptor
     reads.
- **SVC-10.** An adaptor is a declared unit,
  `adaptor name{options} serves a, b, c { ... }`, whose body is one graph
  that serves every interface it names: one implementation may serve
  several.

  1. Its options are configuration parameters (FN-18). Each is fixed
     when the graph is built, as a `const` parameter is (FN-1), with the
     mark written or not, and is never a connection. Its type is an
     ordinary value type, `BufferPool` or `BufferPool?` (TIME-13). It is
     read in the body by its name, which binds there as a function's parameter
     binds in its body (UNIT-10, UNIT-12), and is given only where the
     adaptor is bound (SVC-11).
  2. Its body is composition, as a graph's is (FN-2, FN-9): a node-only
     construct rejects there (`node.in_composition`), and so does a
     `return`.
  3. In the body the name of a served service gives its read-only
     members, each a connection: `keys` for a `subscribe`, `requests`
     for a `request` (SVC-9), and for a `publish` the member that has
     the name of its parameter (SVC-52). The name of a channel the body
     calls gives
     `status` (SVC-17). Any other member rejects, but for those that
     SVC-32 and SVC-33 give, and so does a member read through the
     name of an interface the adaptor neither serves nor calls. The
     `status` of a channel that the adaptor serves is assigned, and is
     not read (SVC-49). Such a
     read binds no candidate of `getattr_` (GEN-19c).
  4. `name = expression` assigns the output of the served interface
     `name`, a connection of the type SVC-9 gives it. The name is
     written as `serves` writes it, with no generic arguments: alone, or
     qualified for an interface the module reads through an alias,
     `market::ticks = ...` (UNIT-2).
  5. That statement is an `output_assignment`, and no assignment of
     EXPR-3: the name is no binding and no place. It is the left side
     of nothing else and takes no index, member or compound operator
     there, but for the `status` of a channel that the adaptor serves
     (SVC-49), and is read only through its members (item 3).
     This item and item 3 are for a name that resolves to the interface
     (UNIT-10). No binding of the adaptor hides a name that `serves`
     writes alone (SVC-43). One that is written only qualified is left
     to a binding: where an adaptor serves `market::ticks` and declares
     a local `ticks`, `ticks = 2` is EXPR-3's assignment to that local
     and `ticks.keys` reads it, and `market::ticks = x` assigns the
     output.
  6. Each served interface's output is assigned exactly once, a served
     channel's with no result type aside (SVC-9), and a `publish`,
     which has no output (SVC-50). One never assigned, or
     assigned twice, rejects. SVC-38 says where the assignment
     stands.
  7. `serves` names interfaces the adaptor's module declares or imports.
     A name that is no interface, and an interface named twice, reject.
  8. An adaptor is no function. It is not called and is given to no
     parameter: only a `bind` names it. Its name is a declaration's
     (UNIT-5, UNIT-12), private unless exported (UNIT-3).
- **SVC-11.** A `bind` chooses the adaptor that serves an instance. It
  is the only way to choose one, and stands only in an application and
  in a test.

  1. `bind adaptor{options}` binds the default instance of every
     interface the adaptor serves, and `bind adaptor{options} at "path"`
     their instances at that path (SVC-3).
  2. In an application a `bind` stands among the statements between its
     declarations and its run statement (UNIT-14). In a test it stands
     after the test's declarations and before its other statements
     (TST-3), and binds for the runs of that test only, each of its
     evals and runs alike.
  3. Nowhere else admits a `bind`. One written among a module's
     top-level items is read as a `bind` (LEX-10), and rejects
     (`application.statement`). In a function's body, a test's helper's
     included, `bind` is an ordinary name, and the words of a `bind`
     written there are no statement (`syntax.expected_token`).
  4. An adaptor's options are given only in a `bind`, in braces after
     its name, as a call gives a function's configuration (EXPR-10,
     FN-18): one that names no option rejects (`argument.unknown`), and
     an option with no default left out rejects (`argument.missing`).
     Each value is value code, evaluated once before the run's graph is
     built, and read as a constant's is, with access to an earlier
     `run_config` in an application (UNIT-14). A test binds before
     any such injection (TST-3). A pool
     that one gives is each run's own (TIME-13, condition 3).
  5. A call gives only the interface's own options, `path` and a
     `request`'s `timeout`, and never an adaptor's.
  6. What starts an application replaces an argument of its entry
     (RUN-2), and no option of a `bind`.
  7. [Admission](#terms) fails where an instance that is called is not
     bound. An instance is called where a call that names it stands in
     what wiring lays out for the run's entry, each branch of a temporal
     `if`, each case of a temporal `switch`, each candidate, or the block, that
     a call of a `dispatch` can choose (GEN-39c) and each function given to an
     operator that makes children among it, selected or not (FN-3), or in
     what wiring lays out for a bound adaptor (SVC-13, SVC-40).
     For a mesh that is called, its
     implementations are laid out too (MESH-8, condition 3).
  8. Admission fails where two bound adaptors serve one instance: one
     interface with the same generic arguments (SVC-3b) at one path.
  9. The adaptor is named as any declaration of another module is, by
     an import or an alias (UNIT-2), or is the application's or the
     test's module's own, or one the test itself declares (TST-1). The
     name is looked up once the statement is read (UNIT-10): one that
     nothing binds rejects (`name.unknown`), and one that is no
     adaptor, an interface's among them, rejects.
  10. A bound adaptor is built and started with the run, whether or not
      anything calls an interface it serves. A generic binding has an
      instantiation for each set of generic arguments in use, and for no
      other (SVC-3b). A binding that writes its generic arguments has
      the one instantiation they give, in use or not: it is checked
      where the `bind` is written (SVC-3b).

  Deliberate rejections, in the application of [`examples.market`](#model),
  `examples.market.live`: with
  `bind market::fix at "venue.b"` left out, `quotes{path: "venue.b"}`
  is called and not bound (admission); a second `bind market::fix`
  serves `ticks` twice at the default instance (admission);
  `bind market::fix_socket{port: 9876}` leaves `host` out
  (`argument.missing`); `bind market::fix{host: "h"}` names no option of
  `fix` (`argument.unknown`); a `bind` after the run statement, and one
  in the module (`application.statement`); `bind market::quotes`, which
  names an interface and no adaptor; and `quotes{host: "h"}("ABC")`
  in a graph, an adaptor's option at a point of use
  (`argument.unknown`). Conformance planned.
- **SVC-12.** An adaptor bound at a path calls its channel at that path.
  A channel call in its body that writes no `path` names the channel's
  instance at the path the adaptor is bound at, the default instance
  where it is bound at none, and one that writes a `path` names that
  instance. In [`examples.market`](#model), `fix` at `"venue.b"` sends
  and receives
  through the `fix_socket` bound at `"venue.b"`.
- **SVC-38.** The assignment of an output (SVC-10) is a statement of
  the adaptor's body itself, and stands in no block inside it: one in a
  branch of an `if`, in a case of a `switch` or in the body of a loop
  rejects.
- **SVC-43.** In an adaptor nothing hides the name of an
  interface it serves or of a channel its body calls, nor an import
  alias that one of them is written through (UNIT-2). No generic
  parameter or option of the adaptor, and no binding of its body, takes
  a name that `serves` writes alone or that the body calls a channel by
  alone, or an alias that qualifies a name in `serves` or in a channel
  call of the body: the `market` of `serves market::ticks` and of
  `market::wire(7)`. One that does rejects where it is
  declared, where UNIT-12 would let it hide the declaration or the
  alias. So in the body such a name is always the interface's (SVC-10),
  and such an alias always the import's.

  1. The bindings of the body are its own, those of every block inside
     it, and those of every anonymous function written in it: that
     function's parameters and the bindings of its block alike (FN-14,
     UNIT-12). No such function assigns an output or calls a channel
     (SVC-38, SVC-13), and its bindings are held to this rule all the
     same.
  2. A name that is written only qualified, the `ticks` of
     `serves market::ticks` and the `wire` of `market::wire(7)`, is not
     written alone, and is left to a binding. The alias before it is
     not.

  Deliberate rejections, bounded fragments, in
  an adaptor that serves `ticks` and `quotes` and calls `wire`:
  `adaptor a{ticks: i64 = 1} serves ticks`, an option; `var ticks = 1`
  and `let quotes = other` in the body, locals;
  `for wire in items { ... }` there, an iteration binding; and
  `map(fn(ticks) => ticks + 1, items)` there, a parameter of an
  anonymous function, as a `let quotes = 1` in the block of one is. In
  a file with `use examples.market as market`, for a channel `wire`
  that `examples.market` exports:
  `adaptor fix{market: str = "ny"} serves market::ticks`, an option that
  takes the alias; `let market = 1` in the body of an adaptor that
  serves `market::ticks`; and the same local in the body of one that
  calls `market::wire(7)`. In the last two adaptors `let ticks = 1`
  and `let wire = 1`, each in its own, are accepted. Conformance
  planned.
- **SVC-52.** An adaptor that serves a `publish` reads what its
  clients publish through the service's name, as the member that has
  the name of the `publish`'s parameter in its declaration:
  `audit.event` for `publish audit(event: T)`, and `marks.by_symbol`
  for `publish marks(by_symbol: dict<str, f64>)`. No member name is
  fixed: the declaration gives it, as it gives that of a served
  channel (SVC-32). The member is a read-only connection of
  `dict<requestor_id, T>`, the [`publish`'s dictionary](#terms): the
  stream of each client, under that client's `requestor_id` (SVC-50).

  1. An entry is its client's stream and reads as the argument reads.
     It joins as SVC-55 says. After the join it ticks with the argument
     and carries its delta where it has one (TYPE-16). A tick of one
     field of a struct is that tick of the entry.
  2. The dictionary is valid from when the adaptor's graph starts, and
     empty then.
  3. It is the only member that the name of a served `publish` gives,
     and nothing is assigned to that name: `audit = x` rejects. The
     parameter may be named `status`, which SVC-48 keeps from a
     channel's parameter: for `publish audit(status: i64)`,
     `audit.status` is the dictionary. The status of a link is a
     member of a channel alone (SVC-17).
  4. When a client has an entry is SVC-55's. Core's CSVC-44 gives the
     same type.
  5. On each join or rejoin the entry samples every valid window in
     the argument, at any depth. While the entry stays joined it
     samples a window exactly when the argument itself samples it
     (TYPE-11). An ordinary arrival keeps its delta even when it
     makes a nested window valid or adds a fresh window to a
     collection (item 1).
     At a sample or an exit without an arrival the window ticks
     without a delta and the dictionary counts as modified. Where
     the entry itself is the window, its key is absent from
     `updated` (CTRL-2).
     A read of the window's value gives all it holds where the window
     is `all_valid`. A plain read fails with `value.unset_read` below
     its minimum (TYPE-11), including when exits have emptied it or
     it joins with fewer values.
     SVC-53, item 7, says what of it crosses a feedback.

  Accepted observations, two `publish` entries that stay joined
  (SVC-52, SVC-53). A struct with fields `tag: i64` and
  `prices: rolling_window<f64, 3>` joins with only `tag` valid.
  When 4.0 first arrives at `prices`, the entry's delta includes
  `prices: 4.0`. A `dict<i64, rolling_window<i64, 3>>` joins empty.
  When a new mapped child produces 4 at key 1, the inner dictionary's
  `updated` includes `1: 4`. If the child returns a sampled outer
  window instead, `updated` omits 1. A feedback delivers each of
  these observations one smallest step later. Conformance planned.
- **SVC-55.** A client of a `publish` has an entry of the `publish`'s
  dictionary (SVC-52) while its argument is valid (TIME-1), and none
  while it is not. Nothing else of a client reaches the adaptor.

  1. A client joins in the first cycle its argument is valid, with
     what the argument then holds. One that is built with its argument
     already valid joins in the cycle it is built, though the argument
     publishes nothing in it (CTRL-2). The join samples each valid window
     in the argument (SVC-52, item 5). Until it joins it has no entry.
  2. A client's removal reaches the adaptor as the removal of its
     entry, which names its `requestor_id`, and as nothing else. A
     client in a child that a temporal `if`, a `switch`, a `map` or a
     mesh builds leaves when the child is removed (SVC-9, item 4). No last
     value is published for it.
  3. An entry that leaves in a cycle does not tick in it. Where the
     argument ticks in the cycle its client is removed, the adaptor
     reads the removal alone: one delta of a dictionary does not both
     update and remove a key (TYPE-16).
  4. A client that is removed while it has no entry, its argument
     never valid or no longer valid, changes nothing in the
     dictionary, and the adaptor reads nothing of it.
  5. A client whose argument stops being valid leaves in that cycle,
     and joins again, under the same `requestor_id`, in the first cycle
     the argument is valid, as a client of a `subscribe` leaves and
     joins its key (SVC-37).
  6. A `requestor_id` is one client's for as long as that client is
     built, and no other client of the run has it then or later
     (core's CSVC-14). So an adaptor may hold state under it.
  7. Core's CSVC-45 and CSVC-47 give the same.

## Channels

- **SVC-13.** A `channel` is the only way an outside event enters a run.

  1. A channel is called only in an adaptor's body, and in no function
     that the body calls or writes, an anonymous one included. A call
     anywhere else rejects.
  2. An adaptor's graph has at most one call of a given channel, and
     the channel's members read through its name are that call's
     (SVC-17). The calls counted are those composed: a call written
     once in a loop is one for each pass the loop is unrolled to
     (CTRL-7, CTRL-15), so `for i in 0..<2 { ... wire(i) ... }` composes
     two. With no composed call there is no instance from which
     to read `status` or `error` (SVC-48). A composed read of either
     then rejects, as a second call does, or fails construction if
     only wiring shows it (RUN-4). SVC-40 counts a site in a temporal
     child even when the child is never selected.
  3. A client never holds a channel: it goes through a service of an
     adaptor that calls it.
  4. An instance of a channel has at most one caller, the graph of
     one bound adaptor. Admission fails where two call one instance.
     Each binding of an adaptor is a graph of its own, and so is each
     instantiation of a generic one (SVC-3b): two of one declaration
     that call one instance fail as two adaptors do. An instance that
     is bound and that nothing calls is admitted, and what serves it
     is started all the same (SVC-11, item 10). Nothing takes from
     it: core has it hold no arrival, whatever a native adaptor
     offers to it or an HGL adaptor assigns (CSVC-39).
- **SVC-14.** A `channel` has at most one input and at most one output.
  The adaptor that calls it chooses how to carry several kinds of
  message, by an enum or a struct. A channel with no input is called
  with no argument, `inbound()`. A call of one with no output is a
  statement and gives no connection.
- **SVC-15.** A `channel` declares a signature, and nothing of how it is
  provided or received. It has no configuration parameter. The options
  of a transport, a host or a port, belong to the native adaptor that
  serves it (SVC-30), and the way it is received to the adaptor that
  calls it (SVC-16).
- **SVC-16.** The adaptor that calls a channel chooses how its
  [arrivals](#terms) are received, where it writes the call: one in a
  cycle; all that wait, or as many as `max_burst` admits, as a list; or all
  that wait merged into one. The table writes the forms for the `fix_channel`
  of [`examples.market`](#model).

  | Use | Delivery | Type, for an output type R |
  | --- | --- | --- |
  | `fix_channel(x)` | One arrival in a cycle, each in a later cycle than the one before | R |
  | `burst(fix_channel(x))` | All that is [pending](#terms), once in a cycle, in arrival order: a delta for each arrival (item 7) | `atomic<list<delta<R>>>` |
  | `conflate(fix_channel(x))` | The pending arrivals as one when the cycle runs: merged in arrival order, the later winning where two change one thing, so for a scalar or an atomic the most recent alone | R |

  Accepted illustration, complete module:

  ```hgl
  module examples.services.received

  export feed heard() -> i64
  export feed batches() -> atomic<list<i64>>

  channel wire() -> i64
  channel batch_wire() -> i64

  adaptor single serves heard {
      heard = wire()
  }

  adaptor batched serves batches {
      batches = burst{max_burst: 500}(batch_wire())
  }

  adaptor seven serves wire {
      wire = 7
  }

  adaptor eight serves batch_wire {
      batch_wire = 8
  }

  fn heard_once() -> i64 => heard()

  fn heard_batched() -> atomic<list<i64>> => batches()

  test received {
      bind single
      bind batched
      bind seven
      bind eight
      assert eval heard_once() == [_, 7]
      assert eval heard_batched() == [_, [8]]
  }
  ```

  `single` is given the 7, and `batched` a list with the one arrival 8.

  Expected observation, for the `fix_channel` of [`examples.market`](#model),
  whose result
  is an `atomic<Msg>`: its native adaptor's offers of three messages
  `a`, `b` and `c`, in that order, are accepted before a cycle
  begins, with nothing pending before them, and none follows. Under
  the call alone and under `burst` three arrivals are then pending,
  and under `conflate` one, `c` (core's CSVC-11). A member of
  `burst`'s list is a message.

  | Use | That cycle | The next | The one after |
  | --- | --- | --- | --- |
  | `fix_channel(x)` | `a` | `b` | `c` |
  | `burst(fix_channel(x))` | `[a, b, c]` | No tick | No tick |
  | `burst{max_burst: 2}(fix_channel(x))` | `[a, b]` | `[c]` | No tick |
  | `conflate(fix_channel(x))` | `c` | No tick | No tick |

  The items are numbered through the sub-rules.

  1. `burst` and `conflate` are forms that take the channel call itself,
     and no connection.
     - Each is the callee of a call, in an adaptor's body, whose one
       argument is a channel call.
     - Applied to anything else, a binding that holds a channel call's
       result among them, each rejects.
     - As the callee of a call in an adaptor's body each name is its form,
       whatever else binds it (LEX-10).
     - In any other position it is an ordinary name: the second `burst` of
       `burst{max_burst: burst}(wire())` reads what binds that name.

  SVC-16a. **`max_burst`.** The option `max_burst` bounds how many arrivals
  one cycle takes, `burst{max_burst: 500}(fix_channel(x))`.

  In [SVC-16](#channels)'s table of `a`, `b` and `c`, `max_burst: 2` gives
  `[a, b]` in one cycle and `[c]` in the next.

  2. `burst` takes the option `max_burst`, an `i64` more than zero.
     - A cycle then takes at most that many arrivals, the earliest.
     - The rest stay pending for the next cycle and, on a native adaptor's
       queue, count against `max_pending` (SVC-20).
     - With no `max_burst` a cycle takes all that is pending.
  3. `max_burst` is known at admission, wherever in the body the call
     stands, in a temporal child included (SVC-40).
     - It is a constant expression as a hook's is (FN-1), which may also
       read the adaptor's options (SVC-10).
     - A value known only when a graph is built, one read from the store
       among them (FN-9), rejects.
  4. `max_burst` is at most the `max_pending` that the channel's binding
     writes (SVC-20). Admission fails otherwise: both are known then.
     - `max_pending` bounds what accumulates on a native adaptor's queue,
       and `max_burst` what one cycle takes.
     - A binding that writes no `max_pending`, as that of an HGL adaptor
       never does, gives this item nothing to compare.
     - No bound applies to what an HGL adaptor's arrivals accumulate to
       (core's CSVC-12).
     - Where none is written, a native adaptor's queue has a default bound
       (CSVC-10), with which no `max_burst` is compared: one above it is
       accepted, and is never reached, since a cycle takes no more than is
       pending.

  SVC-16b. **Where the forms apply.** The choice is the caller's alone.

  5. The adaptor that serves the channel does nothing for these: they apply to
     the channel's pending arrivals where the call takes them. Core's
     [services contract](https://github.com/hhenson/hgl_core/blob/main/spec/services.md)
     says how (CSVC-3).
  6. A channel with no output has nothing to receive: `burst` or
     `conflate` of its call rejects.

  SVC-16c. **An arrival is a delta (item 7).** The members of `burst`'s list
  are deltas, and the call alone is given the same ones.

  Expected observation, an HGL adaptor:
  `channel book() -> dict<str, i64>` is served by a stub
  that assigns a dictionary which gains `"a": 1` in one cycle and
  `"b": 1` in the next, with the call selected in neither (SVC-40).
  Two arrivals are pending when the call is next selected, the
  deltas that set `"a"` and that set `"b"`, and they do not
  collapse. `burst(book())` then gives
  `[delta<dict<str, i64>>(updated: {"a": 1}), delta<dict<str, i64>>(updated: {"b": 1})]`
  in that cycle, and `book()` the first in it and the second in the
  next. Both readers are given the same deltas, and a graph that
  applies the list's members holds what the result of `book()`
  holds, `{"a": 1, "b": 1}`.

  7. `burst`'s list holds deltas: each member is a `delta<R>` (TYPE-16),
     one for each arrival taken, in order, as it was held.
     - Every arrival is a delta, whatever serves the channel (core's
       CSVC-20). Item 8 says what a native adaptor offers.
     - A tick of what an HGL adaptor assigns makes an arrival that is that
       tick's delta, whatever the tick leaves unset, but for a list's
       `size_modified`, which SVC-16e gives. For a struct `Pair`
       that has two fields, `a` and `b`, each an `i64`, a stub whose result
       ticks `delta<Pair>(a: 1)` in one cycle and `delta<Pair>(b: 2)` in
       the next makes two arrivals, and after the first the call's result
       holds no `b`.
     - SVC-16e gives the one arrival that an HGL adaptor makes with no tick.
     - A native adaptor that offers the two deltas of `Pair` makes two
       arrivals as well, where a cycle takes the first before the second is
       accepted: one accepted while the first is pending may collapse into
       it (SVC-16f).
     - The call alone and `burst` are given the same deltas: where the
       dictionary that an HGL adaptor assigns gains `"a"` in one cycle and
       `"b"` in a later one, the call alone ticks with each, and the
       members of `burst`'s lists are those two deltas.

  SVC-16d. **What `burst`'s list may hold (item 7).** `burst` gives the
  deltas of R, for each R that has one.

  For `channel lists() -> atomic<list<i64>>`, `burst(lists())` is an
  `atomic<list<list<i64>>>`.

  - `burst` applies no member to anything and keeps no value of R: what
    the members change is for the graph that reads the list to apply.
  - `burst` has this one form, and a take publishes at most one list.
  - It admits an R that has a delta, so that `atomic<list<delta<R>>>` is
    a type, and one that has none rejects as `delta<R>` written does
    (TYPE-16).
  - Where `delta<R>` is R itself, as for a scalar, or the V of an
    `atomic<V>` whose V is not nullable, the members are the values that
    arrived.
  - This rule does not say which output types the call alone and
    `conflate` receive: SVC-41 gives the types a channel carries.

  SVC-16e. **What an arrival removes (item 7).** An arrival changes what it
  names and nothing else, so a key that is to go is named.

  A connection that an HGL adaptor assigns is published whole as
  `{"a": 1}` and then as `{"b": 2}`. It drops `"a"` (TIME-7), so the second
  arrival sets `"b"` and removes `"a"`, and both readers, the call alone
  and the one that applies `burst`'s members, end with `{"b": 2}`, as the
  connection does.

  - What serves a channel removes a key or a member that is to go by a
    delta that names it. An HGL adaptor's graph does so wherever the
    connection it assigns loses a part.
  - Where that connection goes from valid to not valid, which is no tick
    (TIME-7), an arrival is made in that cycle all the same, if it held a
    part. Its delta names as removed each key, member, field or position
    that was held, and for a list its size as the next item gives it.
    It is held and delivered as every arrival that an HGL adaptor makes is,
    by core's
    [services contract](https://github.com/hhenson/hgl_core/blob/main/spec/services.md#arrivals)
    (CSVC-3, CSVC-12, CSVC-19, CSVC-20).
  - An arrival that an HGL adaptor makes counts a list's size from the
    arrivals made before it, and not from the cycle before. Where it has a
    delta for the list, `size_modified` there is the size the list then has
    if that differs from the size those arrivals leave it, and else null.
    That difference is the only condition, and the result replaces what the
    tick's own delta has there (TYPE-16e).
    - The arrivals leave a list no position, a size of zero, where they gave
      it none, and where the last that names the list, or what it stands
      in, names that as removed: a key that is dropped, and a field or a
      position that stays and is then wholly invalidated (TIME-7g,
      condition 1). One that names as removed the list's own positions, and
      gives no size, leaves its size as it was (TIME-7h, condition 5).
    - A list that is not valid can change its size and stay not valid. That
      is no tick (TIME-7h) and makes no arrival of its own.
    - All this holds of a `list<V>` at every depth of the result, as of one
      in a field of a struct that stays valid.
    - The arrival names no position as removed for the size alone: one that
      was dropped while it held no value lost none.
    - A size that changed and changed back is not carried, also where the
      tick itself changes it back. Say that the arrivals leave a list two
      positions, neither valid, and that it then grows to three with no
      tick. A tick of `delta<list<i64>>(updated: {0: 7}, size_modified: 2)`
      makes the arrival `delta<list<i64>>(updated: {0: 7})`.
    - The size of no other collection needs this. A `list<V, N>` keeps its
      size. That of a set is its members, and that of a dictionary, which
      `len` gives, its entries that are valid (TIME-9a, condition 3): each
      change of either is named in a tick's delta or in that of the loss
      above.
    - None of this is of a native adaptor. Its arrival holds the delta it
      offered, or those that collapsed into one (SVC-16f), with no size
      added or taken away. One offer, pending alone, of
      `delta<list<i64>>(updated: {0: 7})` extends a list that has no position
      (TYPE-16e, item 4), and `burst` gives that same delta as its member.
  - The receiver takes it as any arrival. Applied to a struct, a tuple or a
    list that keeps a position, it leaves no child valid: the result of the
    call is then not valid, and does not tick (TIME-7h). Applied to a
    dictionary, a set or a list reduced to no position, it leaves the result
    valid and empty. `burst` gives the delta as a member, and its list ticks.
  - A connection that publishes whole, as a scalar or an `atomic<V>`, has no
    part and no delta that removes one. Its becoming not valid makes no
    arrival: the receiver holds the last value until the next replaces it.
  - A service whose values are to replace one another declares an atomic
    result. For `channel book_whole() -> atomic<dict<str, i64>>` each
    arrival is the dictionary, the delta of an atomic being its value: none
    collapses with another, each take leaves the result holding that
    dictionary alone, and `burst` gives an `atomic<list<dict<str, i64>>>`.

  Accepted illustration, complete module, the last valid field removed. Its
  cycles rest on proposed timing, that of the relative `yield` in `steps`
  ([SOURCE-2](control-flow-and-sources.md#generators)).
  [TYPE-16](types-and-values.md#agreed-temporal-shapes) declares `delta` and
  its constructor. [TIME-3](temporal-model.md#rules) gives `valid` in a `when`
  header, and [TIME-9](temporal-model.md#rules) the `valid` of an endpoint:

  ```hgl
  module examples.services.removed_part

  struct Pair {
      a: i64
      b: i64
  }

  export feed held() -> Pair
  export feed changes() -> atomic<list<delta<Pair>>>

  channel pair_wire() -> Pair
  channel batch_wire() -> Pair

  adaptor single serves held {
      held = pair_wire()
  }

  adaptor batched serves changes {
      changes = burst(batch_wire())
  }

  fn steps() -> Pair {
      yield 0s: delta<Pair>(a: 1)
      yield 1us: delta<Pair>(removed: {"a",})
      yield 1us: delta<Pair>(b: 2)
  }

  adaptor pair_stub serves pair_wire {
      pair_wire = steps()
  }

  adaptor batch_stub serves batch_wire {
      batch_wire = steps()
  }

  fn a_valid(pair: Pair) -> bool {
      when valid([]) { return valid(pair.a) }
  }

  fn a_held() -> bool => a_valid(held())

  fn pair_held() -> Pair => held()

  fn pair_changes() -> atomic<list<delta<Pair>>> => changes()

  test removed_part {
      bind single
      bind batched
      bind pair_stub
      bind batch_stub
      assert eval a_held() == [_, true, false, false]
      assert eval pair_held() == [_, delta<Pair>(a: 1), _, delta<Pair>(b: 2)]
      assert eval pair_changes() == [
          _, [delta<Pair>(a: 1)], [delta<Pair>(removed: {"a",})], [delta<Pair>(b: 2)],
      ]
  }
  ```

  | Cycle | The stub's `steps()` | The arrival taken | `held()` after it |
  | --- | --- | --- | --- |
  | 1 | `a` is 1 | None | Not valid |
  | 2 | Loses `a`: not valid, and no tick | `delta<Pair>(a: 1)` | `a` is 1 |
  | 3 | `b` is 2 | `delta<Pair>(removed: {"a",})` | Not valid, and no tick: `a_valid` wakes (TIME-3) |
  | 4 | | `delta<Pair>(b: 2)` | `b` is 2, and `a` is not valid |

  Without the arrival of the third cycle the result would hold both fields
  in the fourth, and `a_held` would end true. Conformance planned.

  Accepted illustration, complete module, a list made shorter while it is
  not valid. Its cycles rest on proposed timing, that of the relative `yield`
  in `steps` ([SOURCE-2](control-flow-and-sources.md#generators)).
  [TYPE-16](types-and-values.md#agreed-temporal-shapes) declares `delta` and
  its constructor, [TIME-9](temporal-model.md#rules) `modified` and
  `all_valid`, and [TIME-9a](temporal-model.md#rules) gives `len` of a list:

  ```hgl
  module examples.services.size_while_invalid

  export feed held() -> list<i64>

  channel list_wire() -> list<i64>

  adaptor single serves held {
      held = list_wire()
  }

  fn steps() -> list<i64> {
      yield 0s: [10, 20]
      yield 1us: delta<list<i64>>(removed: {0, 1})
      yield 1us: delta<list<i64>>(size_modified: 1)
      yield 1us: delta<list<i64>>(updated: {0: 7})
  }

  adaptor list_stub serves list_wire {
      list_wire = steps()
  }

  fn measured(xs: list<i64>) -> tuple<i64, bool> {
      when modified(xs) { return (len(xs), all_valid(xs)) }
  }

  fn sent() -> tuple<i64, bool> => measured(steps())

  fn received() -> tuple<i64, bool> => measured(held())

  test size_while_invalid {
      bind single
      bind list_stub
      assert eval sent() == [(2, true), _, _, (1, true)]
      assert eval received() == [_, (2, true), _, _, (1, true)]
  }
  ```

  | Cycle | The stub's `steps()` | The arrival taken | `held()` after it |
  | --- | --- | --- | --- |
  | 1 | `[10, 20]` | None | Not valid |
  | 2 | Two positions, neither valid: no tick | `delta<list<i64>>(updated: {0: 10, 1: 20}, size_modified: 2)` | `[10, 20]` |
  | 3 | One position, not valid: no tick and no arrival | `delta<list<i64>>(removed: {0, 1})` | Two positions, neither valid: no tick |
  | 4 | `[7]`: its tick's delta names no size | None | As before |
  | 5 | | `delta<list<i64>>(updated: {0: 7}, size_modified: 1)` | `[7]`, and all valid |

  From the silent change in cycle 3 the two ends differ in size, while
  neither is valid. The arrival of cycle 5 makes them the same again.
  Without its size the result would hold two positions, the second with no
  value, and `received` would end `(2, false)`. An adaptor that receives the
  channel with [`burst`](#channels) (SVC-16) is given each arrival of the
  table in the same cycle, as the one member of a list. Conformance planned.

  Expected observation, a list in an entry, whose size does not change: a
  stub assigns a connection of `dict<str, list<i64>>` to a channel. Its entry
  `"b"` holds `[1]` throughout, so each loss below is a tick of the
  dictionary. The table gives what each tick does to `"a"`, and the part of
  its arrival that is of `"a"`.

  | The stub's `"a"` | The arrival | The receiver's `"a"` after it |
  | --- | --- | --- |
  | `[10, 20]` | In `updated`, `delta<list<i64>>(updated: {0: 10, 1: 20}, size_modified: 2)` | `[10, 20]` |
  | Loses positions 0 and 1: two positions, neither valid | `"a"` in `removed` (TIME-7a, condition 6) | None: the key is dropped |
  | Position 0 is 7: two positions, the first valid. The tick's delta names no size | In `updated`, `delta<list<i64>>(updated: {0: 7}, size_modified: 2)` | Two positions, the first 7 and the second not valid |

  Without the size the receiver's `"a"` would be `[7]`. A list in a field of
  a struct, whose other field stays valid, has the same three deltas.
  Conformance planned.

  Expected observation, replacement: for
  `channel book_whole() -> atomic<dict<str, i64>>` with a native
  adaptor bound, the adaptor offers `{"a": 1}` and then `{"b": 2}`,
  each a delta of the atomic, which is its value, and each accepted
  before a cycle begins, with nothing pending before them. Neither
  collapses.

  | Use | That cycle | The next |
  | --- | --- | --- |
  | `book_whole()` | `{"a": 1}` | `{"b": 2}`: the result holds that dictionary alone |
  | `burst(book_whole())` | `[{"a": 1}, {"b": 2}]` | No tick |
  | `conflate(book_whole())` | `{"b": 2}`: the later replaced the one pending | No tick |

  SVC-16f. **A native adaptor's queue collapses deltas (item 8).** Core's
  CSVC-20 says which accepted deltas join a pending arrival, and when two
  conflict.

  Expected observation, deltas: for `channel book() -> dict<str, i64>`
  with a native adaptor bound, the adaptor offers
  `delta<dict<str, i64>>(updated: {"a": 1})`, then
  `delta<dict<str, i64>>(updated: {"b": 2})`, then
  `delta<dict<str, i64>>(updated: {"a": 3})`, each accepted before a
  cycle begins, with nothing pending before them. Under the call
  alone and under `burst` the second collapses into the first, and
  the third names `"a"` again: two arrivals are pending. Under
  `conflate` each merges into the one pending (core's CSVC-11).

  | Use | That cycle | The next |
  | --- | --- | --- |
  | `book()` | The first arrival: `"a"` and `"b"` are modified | The second: `"a"` is modified |
  | `burst(book())` | `[delta<dict<str, i64>>(updated: {"a": 1, "b": 2}), delta<dict<str, i64>>(updated: {"a": 3})]` | No tick |
  | `conflate(book())` | One arrival, the three merged, the later `"a"` winning: `"a"` and `"b"` are modified | No tick |

  Bound with `max_pending: 2`, all three offers are accepted under the call
  alone and under `burst`: the bound counts the two arrivals (SVC-20). A
  fourth offer made before the cycle, of a delta that sets `"c"`, is then
  refused or waits, though it names no key of the second arrival and would
  collapse into it: the queue is at its bound. Under `conflate` the bound
  refuses nothing (SVC-20, item 4). No arrival here replaces the dictionary:
  `"b"` stays (SVC-16e).

  8. A native adaptor offers deltas of the result type, and nothing else
     (core's CSVC-20): for a scalar, and for an `atomic<V>` whose V is not
     nullable, the delta is the value.

  SVC-16g. **What does not collapse, and what a call publishes (item 8).**
  Collapsing is for a native adaptor's queue alone.

  Each of the two offers on `book_whole` in [SVC-16e](#channels), whose result
  is atomic, is an arrival of its own.

  - No arrival that an HGL adaptor makes collapses: collapsing is the
    queue's, and an HGL adaptor has none (core's CSVC-12).
  - Under `conflate` arrivals merge instead, conflict or none, until the
    call takes them (core's CSVC-11). No form merges as it takes.
  - The plain call takes one arrival in a cycle, and it and `conflate`
    publish what they take as that change (TIME-7), whatever it leaves
    unset: a delta has no required field (TYPE-16), and none is held
    back.
  - That holds where the result holds no value too, as that of a temporal
    child started again holds none (SVC-40): it then holds what the delta
    names, and no more (core's CSVC-3).

  Conformance planned.
- **SVC-17.** A channel reports the state of its link, so that the
  adaptor that calls it sees it.

  1. The adaptor reads it through the channel's name, as it reads
     `quotes.keys`: for the `fix_channel` of [`examples.market`](#model),
     `fix_channel.status`, a connection of core's enum
     `channel_status` (CSVC-4).

     | Member | Meaning |
     | --- | --- |
     | `not_connected` | Before the first connect, and after a clean close |
     | `connecting` | The first attempt, and every reconnect |
     | `connected` | Up |
     | `failed` | Down; an `error` beside the status says why. The link may go back to `connecting` |

  2. There is no member for a stopped link: no cycle runs after a run
     stops (RUN-4, core's CRUN-2), so nothing could read it.
  3. A channel's output type may be a `result<T, error>`, so that what
     serves it reports an error of its own as an arrival. A full bound
     on pending arrivals (SVC-20) that a native adaptor cannot handle is
     a failure of the link: the status becomes `failed`, with the error
     beside it (core's CSVC-2, CSVC-21).
  4. The run fails no request on a failed channel. The adaptor's graph
     reads the status and answers its outstanding requests, and the run
     guarantees the time-out only (SVC-7).
  5. A native adaptor has a limit on the changes of its status, set
     where it is bound, with a default (SVC-20, SVC-44). A link that
     passes it is flapping. The part of the native adaptor that the
     compiler supplies detects that and stops the adaptor: the run does
     not decide it. The adaptor ends with a final `failed`, whose error
     has the code `channel.flapping` (core's CSVC-34). That `failed`
     is terminal: the settings that still wait are discarded, and it
     is delivered next. Arrivals already accepted stay pending, and
     are taken as any are (core's CSVC-40). A native adaptor may
     also end itself, with a terminal `failed` and an error of its
     own: core gives it a way to, beside its status setter (CSVC-9).
     The limit is not applied to that `failed`, which waits behind
     no setting and keeps the adaptor's error, however many settings
     wait (core's CSVC-40, item 7). The rest holds of it as of the
     final `failed` of a link that flaps: the settings that still
     wait are discarded, it is delivered next, arrivals already
     accepted stay pending, and its adaptor stays stopped until a
     reset (item 6).
  6. An adaptor that a terminal `failed` ended stays stopped until it
     is reset. Only such an adaptor is started again, and only an
     explicit reset starts it: the start of a temporal child that its
     channel call stands in starts none (SVC-40, core's CSVC-13).
     While it is stopped what the call sends is dropped, and is no
     failure, and so is what the adaptor's own code sends. A reset
     starts it with an empty queue of settings (core's CSVC-40). One
     that comes while the terminal `failed` still waits starts
     nothing and is not kept, so that the terminal `failed` is always
     delivered. Core gives too the cycle of the start and what the
     adaptor is given in it (CSVC-42). SVC-47 says how a reset is
     written.
- **SVC-18.** Sending a value on a channel says nothing of its delivery:
  the call gives no receipt. Where a protocol has one, what serves the
  channel sends it back as an arrival, and the adaptor's graph acts on
  it.
- **SVC-19.** An arrival never joins a cycle that is under way: it is
  delivered in a later one. Arrivals of one channel are delivered in the
  order they arrived. Core's
  [services contract](https://github.com/hhenson/hgl_core/blob/main/spec/services.md)
  gives the time of the cycle an arrival runs in (CSVC-1). How many
  threads a target uses is not stated (RUN-5).
- **SVC-20.** A native adaptor holds the pending arrivals of the channel
  instance it serves on a queue of its own, which the part of it that
  the compiler supplies fills and bounds outside any cycle (core's
  CSVC-2). The bound on that queue is an option of `bind` itself,
  written in braces after the word, as the application of
  [`examples.market`](#model) writes it:
  `bind{max_pending: 10_000} market::fix_socket{host: "fix.example", port: 9876}`.

  1. `max_pending` is an `i64` more than zero, value code as an
     adaptor's option is (SVC-11). It bounds the arrivals that the
     target code of the native adaptor that the `bind` binds has
     offered and no cycle has yet taken, and nothing else.
  2. An HGL adaptor has no such queue, and no bound applies to the
     arrivals it makes (core's CSVC-12). `max_pending` on a `bind` of
     an adaptor that is not native rejects, whether or not the adaptor
     serves a channel.
  3. Core's contract says what an offer at the bound does: it is refused
     or it waits, as what serves the channel chooses (CSVC-2). The bound
     counts arrivals, and not the deltas offered: a delta that collapses
     into a pending arrival adds none ([SVC-16f](#channels), core's CSVC-2,
     CSVC-20). At the bound no offer is accepted, that of a delta that
     would collapse among them. So collapsing needs room on the queue:
     under `max_pending: 1` one pending arrival fills the queue, and
     each delta that is accepted is an arrival of its own, none
     collapsed. An offer that is refused, or that waits, counts for
     nothing. Item 4 has the exception for `conflate`.
  4. Where the `bind` writes no `max_pending`, as that application's
     `fix_socket` at `"venue.b"` writes none, the queue has core's
     default bound, `10_000` (CSVC-10). Under
     `conflate` a new arrival
     merges into the one pending, or is held beside the one that a cycle
     under way may still take, so that the bound refuses nothing
     (CSVC-11).
  5. The limit on a native adaptor's status changes (SVC-17) is set
     where the adaptor is bound too, and has a default. SVC-44 gives
     the option that writes it. `bind` has no other option.
- **SVC-32.** An HGL adaptor that serves a channel reads what is sent on
  it (SVC-9) through the channel's name, as the member that has the name
  of the channel's parameter in its declaration: `wire.send` for
  `channel wire(send: i64) -> i64`, and `orders.batch` for
  `channel orders(batch: Msg)`. No member name is fixed: the declaration
  gives it. The adaptor assigns the channel's result by the channel's
  name, `wire = ...`, as it assigns any output (SVC-10). A channel with
  no parameter gives it no such member. SVC-48 gives a name that no
  channel's parameter takes.
- **SVC-33.** The adaptor that calls a channel reads the error beside a
  `failed` status (SVC-17) as `fix_channel.error` (for the `fix_channel`
  of [`examples.market`](#model)), a connection of
  `error`. It ticks, with that setting's error, in each cycle in which a
  setting of `failed` is delivered (core's CSVC-13). A `failed`
  delivered after another, with no other setting between, is a tick of
  its own with its own error. A setting that is discarded before its
  cycle (SVC-17, item 5) is not delivered: neither `status` nor
  `error` ticks for it. It is not valid before the first failure that
  is delivered, and holds the last error whatever the status becomes
  afterwards.
- **SVC-34.** The status of a channel instance that an HGL adaptor
  serves is `connected` from the start of the run, and stays so unless
  the adaptor sets another. An HGL adaptor may set the status of the
  channel it serves, a `failed` with its error among them, so that a
  test simulates a failure of the link. SVC-49 gives the setting its
  written form. It is delivered in a later cycle than the one it is
  set in (core's CSVC-13): the next, one smallest step later (core's
  CSVC-38).
- **SVC-48.** A channel's parameter is not named `status`:
  `channel wire(status: i64) -> i64` rejects where it is declared.
  `error` names no parameter as it is, a reserved word (LEX-9).

  1. Through a channel's name, `status` and `error` are members of the
     instance the adaptor calls (SVC-17, SVC-33), and the member that
     has the name of the channel's parameter is of the instance it
     serves (SVC-32).
  2. That holds in an adaptor that serves a channel and calls it too,
     at another path (SVC-12): there `wire.send` reads what is sent on
     the instance it serves, `wire.status` and `wire.error` read the
     instance it calls, and any other member rejects (SVC-10). "The
     channel's members" of SVC-13, item 2, and of SVC-40, item 3, are
     those two.
  3. The parameter of a `subscribe` or of a `request` gives no member,
     and may be named `status`: `subscribe held(status: str) -> i64`
     is accepted.
- **SVC-49.** An HGL adaptor sets the status of a channel it serves (SVC-34)
  by assigning the channel's `status`, `wire.status = link` for a connection
  `link`. It is the member by which an adaptor that calls a channel reads it
  (SVC-17).

  Accepted illustration, complete module:

  ```hgl
  module examples.services.link_status

  export feed seen() -> channel_status

  channel wire(send: i64) -> i64

  adaptor listener serves seen {
      let got = wire(7)
      seen = wire.status
  }

  fn link(sent: i64) -> result<channel_status, error> {
      when { return ok(.connecting) }
  }

  adaptor echo serves wire {
      wire = wire.send
      wire.status = link(wire.send)
  }

  fn observed() -> channel_status => seen()

  test link_status {
      bind listener
      bind echo
      assert eval observed() == [.connected, .connecting]
  }
  ```

  `echo` is given the 7 in the first cycle and sets `connecting`. `listener`
  reads `connected` in that cycle (SVC-34), and `connecting` in the next, one
  smallest step later (core's CSVC-38). Conformance planned.

  The items are numbered through the sub-rules.

  SVC-49a. **Which statement it is.** The statement is a `status_assignment`
  of the chapter's [grammar](#grammar), and is for the `status` of a channel
  that the adaptor serves.

  Deliberate rejections, source checking, bounded fragments in
  [`examples.services.wire`](#simulation-and-tests), for a graph
  `link(sent: i64) -> result<channel_status, error>`:

  | In | Written | Rejects because |
  | --- | --- | --- |
  | `echo` | `wire.error = failures(wire.send)`, for a graph `failures(sent: i64) -> error` | A member that is not `status` (item 2) |
  | `listener` | `wire.status = link(7)` | A channel that it calls and does not serve (item 2) |
  | `echo` | `wire.status = link(wire.send)`, twice | A second one (item 5) |
  | `echo` | `if wire.send > 0 { wire.status = link(wire.send) }` | It stands in a block (item 5) |

  1. A `status_assignment` is one more alternative of the `statement` of
     [control flow](control-flow-and-sources.md), beside `output_assignment`:
     a block's statement may be one.
     - It is one only where its name resolves to an interface (UNIT-10):
       `wire.status = link`, and `market::wire.status = link` for a channel
       read through an alias (UNIT-2).
     - Where a binding hides the name (UNIT-12), `p.status = 1` for a local
       `p` of a struct among them, the statement is EXPR-3's `assignment`, as
       SVC-10, item 5, has `ticks = 2` (GEN-21).
  2. This excepts SVC-10, item 5, for the member `status` of a channel the
     adaptor serves, and for no other. A `status_assignment` rejects:
     - where its member is another, `wire.error = ...` and `wire.send = ...`;
     - where its name is of an interface that is no channel the adaptor
       serves: a channel that it calls and does not serve, a service, or an
       interface it neither serves nor calls.

  SVC-49b. **What is assigned.** Each tick of the connection is one setting
  of the status, but for an `ok` of `failed`, which fails (item 4).

  Accepted illustration, bounded fragment: in
  [`examples.services.wire`](#simulation-and-tests), `echo` is
  written with a second statement,
  `wire.status = link(wire.send)`, for a graph
  `link(sent: i64) -> result<channel_status, error>` whose result
  ticks once, an `err` of an error `e1`, in the cycle `sent` first
  ticks. `listener` reads `wire.status` as `connected` in the first
  cycle (SVC-34). In the next cycle, one smallest step later (core's
  CSVC-38), `wire.status` ticks `failed` and
  `wire.error` ticks `e1` (SVC-33). Written instead as
  `heard = wire(count_of(wire.status))`, for a graph `count_of` wired
  to its argument, `listener` sends what it works out from the status,
  and admission still finds no cycle (item 7).

  Expected observation: in
  [`examples.services.wire`](#simulation-and-tests), with `echo`
  written with `wire.status = link(wire.send)`, for a graph
  `link(sent: i64) -> result<channel_status, error>` whose result ticks
  `ok(.failed)` in the cycle `sent` first ticks, the run has an
  execution failure in that cycle (item 4), and `listener` reads no
  `failed`. Conformance planned.

  3. What is assigned is a connection of `result<channel_status, error>`. Each
     tick of it is one setting, one equal to the tick before it among them
     (core's CSVC-13).
     - An `ok` of a member sets that status, and an `err` sets `failed` with
       its error (core's CSVC-4).
     - So one cycle makes at most one setting of an instance.
     - Each is an ordinary setting: an HGL adaptor makes no terminal `failed`
       (SVC-17, core's CSVC-40).
  4. An `ok` of `failed` gives the setting no error. Its tick is an execution
     failure (ERR-1), and sets nothing.

  SVC-49c. **Where it stands, and what it is not.** It is written beside the
  adaptor's outputs, and is none of them.

  For `channel sink(send: i64)`, which has no result type,
  `sink.status = link(sink.send)` is the one statement its adaptor writes for
  `sink`, with the `link` of
  [`examples.services.link_status`](#channels).

  5. The statement stands where an `output_assignment` stands: in an adaptor's
     body itself, in no block inside it (SVC-38), and in no other body.
     - It is written at most once for a served channel, and a second rejects.
     - An adaptor that writes none sets no status (SVC-34).
  6. It assigns no output, and SVC-10, item 6, counts it for none. A served
     channel with no result type may write it, which excepts SVC-9, item 6.
  7. The step from what is assigned to the `status` and the `error` that the
     calling adaptor reads is no step of a cycle (SVC-39, item 1), as an
     arrival is none: the setting is delivered in a later cycle (SVC-34). So
     `wire.status = link(wire.send)` closes no cycle with a caller that sends
     what it works out from `wire.status`.
  8. In an adaptor that serves `wire` and calls it at another path (SVC-12),
     `wire.status = link` sets the status of the instance it serves, and a
     read of `wire.status` is of the instance it calls (SVC-48), as
     `wire = ...` assigns the one and `wire(x)` calls the other.
- **SVC-44.** The limit on a native adaptor's status changes
  (SVC-17, SVC-20) is written as `bind`'s option `max_status_pending`,
  beside `max_pending`, for the `fix_socket` of [`examples.market`](#model):
  `bind{max_pending: 10_000, max_status_pending: 50} market::fix_socket{host: "fix.example", port: 9876}`.
  It is an `i64` more than zero, value code as `max_pending` is: the
  number of settings of the instance's status waiting for delivery, on
  a queue of their own, at which one more stops the adaptor (core's
  CSVC-34). A `bind` that writes none has 100. The limit is for the
  settings that the adaptor makes with its status setter: the terminal
  `failed` with which a native adaptor ends itself is not counted
  against it, and is not replaced by the `channel.flapping` one
  (SVC-17, item 5, core's CSVC-40). On a `bind` of an
  adaptor that is not native it rejects.
- **SVC-47.** A reset of a native adaptor that a terminal `failed`
  ended (SVC-17) is written as an option of the channel call,
  `reset`: for the `fix_channel` of [`examples.market`](#model),
  `fix_channel{reset: again}(x)`. Its argument is a
  connection, taken as a `signal` parameter takes one (TYPE-12): each
  tick of it is a reset, whatever it holds. No declaration writes
  `reset`: every channel has it, as every interface has `path`
  (SVC-3). This excepts SVC-11, item 5, which gives a call no other
  option.

  1. A reset while the adaptor is so stopped starts it again (core's
     CSVC-13), with an empty queue of settings (core's CSVC-40). One
     before the terminal `failed` is delivered starts nothing. A reset
     sends nothing of itself. What the call sends in the cycle in
     which a reset starts the adaptor is given to nothing: where
     `again` and `x` tick together, that tick of `x` is dropped. The
     adaptor is given what the call sends from the next cycle on
     (SVC-25). Core gives the cycle of the start and what its failure
     does (CSVC-42).
  2. A reset at any other time does nothing: of an adaptor that is not
     stopped, of one whose channel an HGL adaptor serves, and in a
     cycle in which the call's temporal child is not selected (SVC-40).
  3. The calling adaptor decides when: it reads `fix_channel.status`
     and `fix_channel.error` (SVC-33), and its graph makes the
     connection that ticks.

  Accepted illustration, bounded fragment: in [`examples.market`](#model),
  `fix` written
  with `fix_channel{reset: again}(...)`, for an `again` that its graph
  ticks thirty seconds after `fix_channel.error` ticks with the code
  `channel.flapping`, resets its socket thirty seconds after the cycle
  that delivers the final `failed` (SVC-33). The delay runs from that
  delivery, and not from the stop of the adaptor: the final `failed` is
  delivered next, in a cycle that begins after it is set, and the
  settings that waited before it are discarded (core's CSVC-40).
  Conformance planned.
- **SVC-40.** A channel call may stand in a child that a temporal `if` or
  `switch` of the adaptor's body selects (CTRL-2). While the child is not
  selected the call sends nothing and takes nothing.

  Accepted illustration, complete module:

  ```hgl
  module examples.services.gated

  feed heard() -> i64

  channel wire(send: i64) -> i64

  fn opened(n: i64) -> bool {
      when { return n > 0 }
  }

  adaptor listener serves heard {
      heard = if opened(1) { wire(7) }
  }

  adaptor echo serves wire {
      wire = wire.send
  }

  fn listened() -> i64 => heard()

  test gated {
      bind listener
      bind echo
      assert eval listened() == [_, 7]
  }
  ```

  The branch is selected in the first cycle, and sends the 7 then. A `map`'s
  child is built from a function, where no channel call stands (SVC-13).
  Conformance planned.

  The items are numbered through the sub-rules.

  1. The calls SVC-13 counts are call sites as composed, whatever a cycle
     selects: a site in such a child is one call however often its child is
     started, and a second start fails nothing.
  2. Two sites of one channel reject, in two branches of one temporal `if` or
     `switch` as anywhere else, though no cycle selects both. Of an ordinary
     one only the branch it selects is composed (CTRL-1, CTRL-15), so only a
     site there counts (SVC-13, item 2).
  3. The members read through the channel's name (SVC-17) are those of the
     instance the one site names (SVC-12): connections of the adaptor's
     graph, read anywhere in its body, which hold and tick whether or not the
     site's child is then selected.

  Deliberate construction failure (SVC-13), bounded declarations and
  test. Conformance planned.

  ```hgl
  channel sink(send: i64)
  feed state_of_link() -> channel_status

  adaptor reader{enabled: bool, first: bool} serves state_of_link {
      if enabled {
          if first { sink{path: "a"}(7) } else { sink{path: "b"}(7) }
      }
      state_of_link = sink.status
  }

  adaptor changing serves sink { sink.status = ok(.connecting) }
  adaptor quiet serves sink {}
  fn observe() -> channel_status => state_of_link()

  test no_site {
      bind reader{enabled: false, first: true}
      bind changing at "a"
      bind quiet at "b"
      eval observe()
  }
  ```

  Wiring composes neither call. The read has no instance, whichever
  call is written first. No cycle runs.

  SVC-40a. **What is sent and taken as the child comes and goes.** A
  child that starts again sends what its argument holds, where that is a
  whole value, and takes from what waited.

  Accepted illustration, bounded fragment: in `listener` of
  [`examples.services.wire`](#simulation-and-tests), with
  `socket` bound,
  `heard = if open { wire(7) }`, for a connection `open` of `bool` that
  is true, then false, then true. The body composes one call of `wire`,
  and the second start of the child is the same call. `socket`, which
  no terminal `failed` ends here (SVC-17), is given
  7 in the first cycle and again in the cycle `open` is true again, and
  nothing between. While `open` is false `heard` is not valid (CTRL-13),
  what `socket` offers stays pending (CSVC-19), and `wire.status` ticks
  with each setting that is delivered. In the cycle `open` is true
  again the call takes the earliest pending arrival. Conformance
  planned.

  4. In a cycle in which its child is not selected the call sends nothing and
     takes nothing.
     - A tick of its argument in that cycle sends nothing, and what the
       argument holds is next sent as item 5 says.
     - Core says what its instance then does with offers and pending arrivals
       (CSVC-19).
     - In the first cycle its child is selected again the call takes from what
       was pending as that cycle began.
  5. In the cycle its child starts, an argument that is already valid counts
     as modified, published in that cycle or not (CTRL-2), and is sent where
     it has a whole value to read (core's CSVC-20): the constant of `wire(7)`
     is sent at each start. The call's result is its branch's (CTRL-2,
     CTRL-13).

  SVC-40b. **The call in the child, or its argument alone.** Selecting the
  call and selecting what it sends are two programs, and the two can give
  their outputs in different cycles.

  Accepted illustrations of item 6, bounded fragments. `quotes` is a
  `subscribe` of `i64` by a key of `i64`, and `wire` a channel that takes
  and gives an `i64`, whose stub gives back each value sent. `one_of`
  gives the key that joins, and `told` a dictionary with ten times what it
  takes, under it. `open`, a connection of `bool`, is true from the start.

  | In the adaptor | The client `quotes(x)`, given 3 | `quotes(next(quotes(x)))`, `next` giving 4 for 30 |
  | --- | --- | --- |
  | `quotes = if open { told(wire(one_of(quotes.keys))) }`: `quotes` depends on `quotes.keys`, which reach the adaptor through a feedback | `[_, _, 30]` | `[_, _, _, _, 40]` |
  | `let sent = if open { one_of(quotes.keys) }` and `quotes = told(wire(sent))`: it does not | `[_, 30]` | `[_, _, 40]` |

  In `quotes = if wanted(quotes.keys) { told(wire(1)) }` the output depends
  on `quotes.keys` through the condition.

  Now `number` gives 1 to 5, one in each cycle from the first, one smallest
  step apart, and `open` is true in the first cycle, false in the third and
  true again in the seventh:

  | In the adaptor | What `heard` gives |
  | --- | --- |
  | `heard = if open { wire(number) }`: the 2 that arrives in the third cycle waits | `[_, 1, _, _, _, _, 2, 5]` |
  | `let sent = if open { number }` and `heard = wire(sent)` | `[_, 1, 2, _, _, _, _, 5]` |

  Conformance planned.

  6. What the call sends, the child sends, wherever the argument is made.
     - So an output made from what the call takes depends on every input that
       the child takes (SVC-23), whether the input reaches the child through
       the argument or through the condition.
     - Where the argument alone is selected, `let sent = if open { x }` and
       then `wire(sent)`, the call stands in the adaptor's own graph, and
       there is no such dependence. That is another program: the call is live
       while `open` is false, and takes what arrives then.
- **SVC-41.** The parameter type of a channel and its result type are
  each written with no `rolling_window` and no `signal` at any depth,
  the argument of a `delta` aside (TYPE-12), and the parameter's
  is no `T?` of a T that is no ordinary value type (TYPE-14). A value
  of the parameter's type is sent whole (SVC-36, core's CSVC-20), an
  arrival is a delta of the result type (SVC-16, item 7), and
  the result of a receiving form, what it takes in a cycle or a
  `burst`'s list (SVC-16), is published as a `return` of that
  result is (TIME-7, core's CSVC-3). A member of `burst`'s list is a
  delta of the result type (SVC-16, item 7).
  A `rolling_window` is published one value at a time and ticks with no
  arrival where a value leaves it (TYPE-11), a `signal` holds nothing,
  and the `?` of `atomic<Quote>?` marks an argument that may be left
  out (UNIT-8) and is part of no value that is sent. A channel that
  declares one of them, in a parameter or a result, whatever its
  generic arguments, rejects where it is declared. Where either type is
  written with a generic parameter of the channel, alone or at any
  depth, this rule asks the same of the type with the generic arguments
  in place, as each place a type parameter stands in asks of what is
  bound to it (GEN-1a). Each instantiation is tested, wherever a call,
  a `serves` or a `bind` gives its arguments: for
  `channel batches<T>() -> dict<str, T>`,
  `batches<rolling_window<i64, 2>>` rejects and `batches<i64>` does
  not. The call alone and
  `conflate` then receive every channel's output, and `burst` every one
  that has a delta (SVC-16, TYPE-16).

## Timing

- **SVC-21.** A service adds the fewest cycles its adaptor's graph
  allows. The adaptor's graph decides that number, and no call does: it
  is the same for every client of an instance. SVC-22 to SVC-25 give it.
- **SVC-22.** What an adaptor publishes reaches its clients in the cycle
  it is published: the adaptor's nodes rank before the clients that read
  them (TIME-2). A `feed`, and a stream that comes from a channel, add
  no cycle. A response is the exception: one answered in the graph
  crosses a feedback (SVC-24), and any response waits where its call
  is delivered another in that cycle (SVC-8).
- **SVC-23.** What a client sends, a key or a request, reaches the
  adaptor in the cycle it is sent, where no client could close a cycle
  in the graph through the adaptor. Where an output of the adaptor
  [depends](#terms) on the input, the input arrives one cycle later.
  This rule alone times what a client sends, the requests of a
  `request` included. What a client publishes is timed by the same
  test (SVC-53). Core says what reaches the adaptor of a
  request whose time-out is due in the cycle a feedback delivers it
  (CSVC-25), and of one whose client is removed in that cycle
  (CSVC-36).

  1. An output depends on an input where a path of connections in the
     adaptor's graph leads from the input's member, `keys`, `requests`
     or a `publish`'s dictionary (SVC-9, SVC-52), to an expression the
     adaptor assigns. A path through a
     channel call is none (SVC-25). Where one path passes through a
     channel and another through none, the output depends on the input.
     A child graph is one step of such a path (TIME-2): each thing it
     takes, its condition or selector among them, leads to each it
     gives, sends or publishes, whether or not the two are joined inside
     it, and so too where a channel call in it is all that joins them
     (SVC-40). The `status` and the `error` of that channel are
     connections of the adaptor's graph, and no child gives them.
     A call that the body makes of a `subscribe`, of a `request` or of a
     mesh is a step of such a path, from its argument to its result, as a call
     of a function is.
  2. The outputs judged are all those the adaptor assigns, of the same
     service as the input and of every other it serves: a client can
     close a loop through two of them. The result that it assigns for
     a channel it serves (SVC-32) is not one of them: where it reaches
     the channel's call it does so as an arrival, which is no step of
     a cycle (SVC-39, item 1).
  3. An input that some output depends on is delivered to the adaptor
     through a [feedback](#terms) (TIME-2): the adaptor sees in one
     cycle what was sent in the cycle before. Every other input it sees
     in the cycle it is sent.
  4. What a client's graph does with what it reads is not judged: the
     delay is the adaptor's, the same for every client. SVC-39 says
     what becomes of a cycle that these feedbacks leave.
- **SVC-24.** A `request` answered in the adaptor's graph always takes
  two cycles, one on the request and one on the response. One whose
  output does not depend on its `requests`, as where they go out through
  a channel call that stands in no child graph and the reply comes back
  through it, adds none on the
  response, and none on the request where no other output of the
  adaptor depends on them. SVC-23 times the request, and this rule the
  response, by the request's own output. The table is for a request
  that is still outstanding in the cycle the table has it reach the
  adaptor, and for a response the adaptor publishes. Core says what a
  time-out due by that cycle leaves to reach the adaptor (CSVC-25),
  what a client removed by it leaves (CSVC-36), and the cycle of a
  time-out's response (CSVC-27).

  | The output assigned for the `request` | The request reaches the adaptor (SVC-23) | The response reaches the client |
  | --- | --- | --- |
  | Depends on its own `requests` | Through a feedback, in the next cycle | Through a feedback, in the cycle after the adaptor publishes it |
  | Does not, and another output the adaptor assigns does | Through a feedback, in the next cycle | In the cycle the adaptor publishes it |
  | Does not, and no output of the adaptor does | In the cycle it is sent | In the cycle the adaptor publishes it |

  1. The test is dependence alone (SVC-23), whatever else the requests
     do: an output that depends on its own `requests` is in the first
     row though they also go out on a channel.
  2. In the first row the two cycles are fixed, so that the count is the
     same for every client and no cycle between graphs can form. An
     adaptor that publishes a response in the cycle it sees a request
     has the request answered in that cycle, one after it was sent
     (core's CSVC-35). The response is [delivered](#terms) to its
     client no earlier than the cycle after, two after the request
     was sent.
  3. A reply that comes back through a channel is an arrival, in a
     later cycle than the request went out in (SVC-25).
  4. A response that its call cannot yet deliver waits (SVC-8): the
     cycle the table gives is then the earliest.
  5. An adaptor may itself call a `request` that another adaptor serves:
     each such call is timed by this rule on its own.
  6. The run inserts a feedback only in these places and in SVC-23's.
     Source text writes none (EXPR-4).
  7. Core schedules the cycle that delivers a fed-back value, one
     smallest step after the cycle that published it (CSVC-5), so it
     runs in simulation as it does in real time (core's CRUN-4).

  In [`examples.market`](#model), `quotes` depends on `quotes.keys`
  through `quotes_of`,
  which reads them, so `fix` sees a new key one cycle after a client
  joins it. `place` does not depend on `place.requests`: they reach
  `acks_of` only through `fix_channel`, and no other output reads them.
  So a request goes out in the cycle it is sent, in one `Msg` with
  every other sent in that cycle, and its response is delivered in the
  cycle its reply arrives: the third row.

  Expected observation, `fix` of [`examples.market`](#model) with one line
  changed, where `count_of` is a graph wired to its argument:

  | `fix` is written with | The request reaches `fix` | The response reaches the client | Row |
  | --- | --- | --- | --- |
  | `place = acks_of(msgs)` | In the cycle it is sent | In the cycle `fix` publishes it | Third |
  | `place = acks_of(msgs)`, and for a served `feed pending() -> i64`, `pending = count_of(place.requests)` | In the next cycle | In the cycle `fix` publishes it | Second |
  | `place = acks_of(msgs, place.requests)`, an `acks_of` that reads both arguments | In the next cycle | In the cycle after `fix` publishes it | First |

  In the second line a client may build its order from `pending()`, and
  no cycle forms: the request it sends crosses a feedback. Conformance
  planned.
- **SVC-25.** The output of a channel never depends on its input in the
  same cycle, whether a native adaptor or an HGL one serves it. What is
  sent on a channel and reaches what serves it reaches it in the cycle
  it is sent, and what that sends back is an arrival, delivered in a
  later cycle (SVC-19). Two sends reach nothing. One that leaves
  nothing to publish is given to neither kind of adaptor (SVC-9, item
  7, core's CSVC-33). And a native adaptor that a terminal `failed`
  has ended is given nothing until a reset has started it again
  (SVC-17, item 6): the sends of the cycle in which the reset starts
  it are dropped too, and it is given what the call sends from the
  next cycle on (core's CSVC-42). So an adaptor has the same cycle
  counts with its channel served in HGL as it has with it served
  natively, where the two make the same arrivals and no terminal
  `failed` has ended the native one.
  Each tick of what an HGL adaptor assigns, where a call names the
  instance (SVC-9, item 7), is an arrival, whatever it leaves unset
  (SVC-16, item 7), and so is its becoming not valid where it held a
  part, though that is no tick (SVC-16e). A change that is no tick and no
  such loss makes none. An arrival that an HGL adaptor makes gives a list's
  size wherever it differs from the size that the arrivals before it leave
  (SVC-16e). A publication that changes nothing is no tick (TIME-7) and
  makes none, where a native adaptor's offer of a delta that names nothing,
  accepted with none pending, is an arrival (core's CSVC-20), which `burst`
  gives as a member. A call sends only where its argument has a whole value
  to read (SVC-36, core's CSVC-20). SVC-40 says what a call in a temporal
  child sends.
- **SVC-53.** What a client publishes reaches the adaptor as a key or a
  request does (SVC-23): in the cycle it is published, or, where an output
  that the adaptor assigns for a service depends on it, one cycle later, if a
  cycle of the run follows. The `publish`'s dictionary (SVC-52) is an input
  of that rule's test, as `keys` and `requests` are.

  Accepted illustration, bounded fragment, with the bodies of its two
  graphs left out. The result of `batch_of` is a connection of
  `atomic<Batch>`: one `Batch` in each cycle an entry ticks, of the
  events of those entries. `count_of` counts the entries.

  ```hgl
  export publish audit(event: Event)
  export feed seen() -> i64

  struct Event {
      who: str
      what: str
  }

  struct Batch {
      events: list<Event>
  }

  channel journal_wire(send: atomic<Batch>)

  fn batch_of(events: dict<requestor_id, Event>) -> atomic<Batch> { /* body left out */ }
  fn count_of(events: dict<requestor_id, Event>) -> i64 { /* body left out */ }

  export adaptor journal serves audit, seen {
      journal_wire(batch_of(audit.event))
      seen = count_of(audit.event)
  }
  ```

  Expected observation: client A is in the run's graph, and client B
  in a child that a temporal `if` builds in the second cycle and
  removes in the fourth. A publishes in the first cycle and B in the
  second, each a whole event: the tick sets both fields.

  | `journal` is written | A's entry joins | B's entry joins | B's entry leaves |
  | --- | --- | --- | --- |
  | As the fragment has it: `seen` depends on `audit.event` | Second cycle | Third | Fifth |
  | With `serves audit` alone, and no last line | First cycle | Second | Fourth |

  In each row `batch_of` gives the `Batch` that holds an event in the
  cycle `journal` reads its entry join, and `journal` sends it on
  `journal_wire` in that cycle (SVC-25). B's leaving sends none: no
  entry ticks then.

  The items are numbered through the sub-rules.

  SVC-53a. **When there is a feedback.** Only an output that the adaptor
  assigns for a service, and that depends on the dictionary, puts one
  there.

  In the fragment of `journal` in [SVC-53](#timing), `seen` is such an output. With
  `serves audit` alone there is none.

  1. Where no output that the adaptor assigns for a service depends on the
     dictionary, the adaptor reads each tick of an entry, each entry that
     joins and each that leaves in the cycle it happens.
     - A `publish` has no output of its own, so an adaptor that serves no
       other service, or whose outputs do not depend on the dictionary,
       adds no cycle.
  2. Where such an output depends on it, that of a `feed`, a `subscribe` or
     a `request` which the adaptor also serves, the dictionary is delivered
     through a feedback (TIME-2): the adaptor sees in one cycle the
     dictionary's delta of the cycle before. A `rolling_window` in it
     crosses as item 7 says.
  3. The outputs judged are those that SVC-23, item 2, judges: what the
     adaptor assigns for the services it serves, and not the result that it
     assigns for a channel it serves.
     - In an adaptor that serves `publish audit(event: i64)` and
       `channel wire() -> i64`, `wire = count_of(audit.event)`, for a graph
       `fn count_of(events: dict<requestor_id, i64>) -> i64` wired to its
       argument, adds no feedback, whether or not anything calls `wire`.
     - A path through a channel call is no dependence either, where the
       call stands in no child graph (SVC-23, item 1).

  SVC-53b. **What the feedback does.** It puts the adaptor one cycle behind
  the client.

  Of `journal` in [SVC-53](#timing)'s table, the first row, which has a
  feedback, has each join and the leaving one cycle after the second row.

  4. The feedback delays joins, ticks and removals alike, and changes
     nothing else, a `rolling_window` being delivered as item 7 says.
     - The delta of each cycle is delivered, in order, one cycle later
       (core's CSVC-5), and none is merged with another.
     - One that the run's end comes before is not delivered, and no cycle
       runs for it: what a client publishes in a cycle that no cycle of the
       run follows does not reach an adaptor that reads the dictionary
       through a feedback (core's CSVC-46).
  5. What a client publishes, to the dictionary it joins, is a step of a
     cycle of connections, as what a client sends is (SVC-39, item 2).
  6. What the adaptor's graph does with what it reads, and when, is its own
     (SVC-50, item 3): it may send it on a channel in that cycle, hold it in
     a node, or put the channel call in a temporal child (SVC-40). A send is
     timed from its channel call (SVC-25).

  SVC-53c. **A window through the feedback.** The adaptor reads what it
  would have read with no feedback one cycle before, `all_valid` included.

  Accepted illustration of item 7, bounded fragment, with the body of
  its graph left out. `count_of` counts the entries.

  ```hgl
  export publish recent(prices: rolling_window<f64, 3>)
  export feed seen() -> i64

  fn count_of(windows: dict<requestor_id, rolling_window<f64, 3>>) -> i64 { /* body left out */ }

  export adaptor book serves recent, seen {
      seen = count_of(recent.prices)
  }
  ```

  `seen` depends on `recent.prices`, so `book` reads it through a
  feedback. Expected observation: a client is built at T, in a child
  that a temporal `if` builds, with a window that already holds 1.0,
  2.0 and 3.0, and 4.0, 5.0 and 6.0 arrive at that window at
  T + 2us, T + 3us and T + 4us. The smallest step is 1us
  (core's CRUN-3). An empty cell is a cycle in which the entry does
  not tick.

  | Cycle | The entry of an adaptor that serves `recent` alone | The entry of `book` |
  | --- | --- | --- |
  | T | Joins, and holds 1.0, 2.0 and 3.0. No delta | None |
  | T + 1us | | Joins, and holds 1.0, 2.0 and 3.0. No delta |
  | T + 2us | Holds 2.0, 3.0 and 4.0. Delta 4.0 | |
  | T + 3us | Holds 3.0, 4.0 and 5.0. Delta 5.0 | Holds 2.0, 3.0 and 4.0. Delta 4.0 |
  | T + 4us | Holds 4.0, 5.0 and 6.0. Delta 6.0 | Holds 3.0, 4.0 and 5.0. Delta 5.0 |
  | T + 5us | | Holds 4.0, 5.0 and 6.0. Delta 6.0 |

  In the cycle an entry joins, its adaptor's dictionary counts as
  modified and the dictionary's delta names no entry for it (SVC-52,
  item 5). `count_of` counts the entry from that cycle, and a read of
  the entry's value gives `[1.0, 2.0, 3.0]` there: the entry is
  `all_valid` from its join.

  7. A `rolling_window` in the dictionary, an entry or at any depth in one,
     crosses the feedback as it would cross any feedback (core's CSVC-5,
     item 6): the adaptor reads a window of the same type in its place.
     - Whenever an entry samples a window (SVC-52, item 5), the adaptor
       receives that sample one smallest step later, even if nothing
       arrived.
     - It receives all the values held, including any arrival in the sampled
       cycle, with each arrival time shifted forward by one smallest step.
       The dictionary counts as modified.
     - The sample reports neither a window delta nor a removal (TYPE-11). An
       entry that is itself a window contributes no update for its key.
     - Each ordinary arrival, including the first in a nested window of a
       continuing entry, crosses as an arrival one smallest step later.
     - An exit by itself causes no delivery. Each value the adaptor's window
       holds leaves by that window's own rule (TYPE-11), one cycle after it
       left the client's.

  SVC-53d. **Joins at an arrival or an exit, observed.** These follow from
  item 7, for the two adaptors of [SVC-53c](#timing)'s table: the direct entry
  is that of the adaptor that serves `recent` alone, and the delayed one
  `book`'s.

  - Let 4.0 arrive at T and 5.0 at T + 1us instead.

    | | The direct entry | The entry of `book` | A reader already following the client's window |
    | --- | --- | --- | --- |
    | Joins | At T with `[2.0, 3.0, 4.0]` and no delta | At T + 1us with `[2.0, 3.0, 4.0]` and no delta | |
    | `removed_value` at the join | An `err` coded `value.unset_read` | The same | `ok(1.0)` at T |
    | One step after the join | At T + 1us has delta 5.0 and gives `ok(2.0)` for `removed_value` | At T + 2us the same | |

    Each dictionary ticks at the join without an update for that key.
  - For a `publish` of a `rolling_window<f64, 3us, 0s>` served in the same
    two ways, let the first value arrive at 0us and the second at 1us.

    | The client | The client's values leave | The adaptor that reads through the feedback |
    | --- | --- | --- |
    | Joins at 0us, as the first value arrives | At 4us and at 5us | Samples the first at 1us with no delta and receives the second as an arrival at 2us. They leave at 5us and at 6us. The feedback delivers nothing for either exit |
    | Is built at 2us instead, its window holding both values | The same | Its entry joins at 3us holding both, as having arrived at 1us and at 2us, and they leave it at 5us and at 6us |
    | Joins at 4us, as the first value expires | The same | Only the second value is in the sample. The direct entry at 4us and the delayed entry at 5us both give an `err` coded `value.unset_read` for `removed_value`. One step later each reports the second value leaving |

    In the first two rows, each entry ticks at its second exit and is left
    valid, empty and not `all_valid`, and a read of its value fails
    (TYPE-11).

  Conformance planned.
- **SVC-39.** A run's graph has no cycle of connections once every feedback
  of SVC-23 and SVC-24 is in place. A run that has one fails before its
  first cycle.

  Deliberate rejection, bounded declarations and test: the run fails
  admission, and no cycle runs.

  ```hgl
  feed a() -> i64
  feed b() -> i64

  adaptor first serves a {
      a = b() + 1
  }

  adaptor second serves b {
      b = a() + 1
  }

  fn observed() -> i64 => a()

  test cycle {
      bind first
      bind second
      eval observed()
  }
  ```

  `a` needs `b` and `b` needs `a`: calls between two `feed`s, and neither
  has a key or a request for SVC-23 to delay.

  The graph judged is the whole of it: the entry's and each bound
  adaptor's, with each client joined to what serves it. A cycle leaves it no
  ranks (TIME-2), and fails admission, or, where only the building of the
  graph shows it, the graph's construction (RUN-4). The items are numbered
  through the sub-rules.

  1. A feedback is no step of a cycle, and nor is an arrival: the step from
     what serves a channel to the result of its call (SVC-25). The same
     holds of a status that an HGL adaptor sets (SVC-49).
  2. Every other connection is a step. Among them are:
     - what a client sends, to the `keys` or `requests` it joins;
     - what a client publishes, to the dictionary it joins (SVC-53);
     - what an adaptor assigns, to each client that reads it;
     - what is sent on a channel, to what an HGL adaptor that serves it
       reads (SVC-9).
  3. A cycle is judged wherever it runs: through an assigned output or
     through none, in one adaptor's graph or through several, and through a
     client's graph, which SVC-23 does not judge.

  SVC-39a. **Cycles through a key, a channel or a client.** A cycle can run
  through things that no adaptor's own graph joins.

  Deliberate rejections, bounded fragments, with every adaptor bound.
  `one_of`, `parse` and `total_of` are graphs wired to their arguments.
  `acks` is one that reads its argument alone, and `wire.send` is SVC-32's.

  | Declared | The cycle |
  | --- | --- |
  | For `subscribe quotes(symbol: str) -> f64` and `channel wire(send: str) -> f64`: `caller` serves `quotes` with `quotes = parse(wire(one_of(quotes.keys)))`, and `stub` serves `wire` with `wire = quotes(wire.send)` | `quotes.keys`, what is sent on `wire`, the key `stub` joins of `quotes`: the path from `keys` to the output is through the channel, so SVC-23 adds no feedback |
  | For `channel wire(send: i64) -> i64`, `feed echo_sent() -> i64` and a `request ask` of `i64`: `spy` serves both `wire` and `echo_sent` with `wire = 0` and `echo_sent = wire.send + 1`, `caller` serves `ask` with `ask = acks(wire(total_of(ask.requests)))`, and a client is written `ask(echo_sent())` | The client's request, `ask.requests`, what is sent on `wire`, `echo_sent`, the client's argument: a client closes it, through two adaptors, and the output of `ask` does not depend on its `requests`, so no feedback stands on it |

  SVC-39b. **Adaptors that call each other.** An adaptor's body may call
  services, and only `request`s are called in a cycle.

  Accepted illustration, bounded fragment: for
  `request steps{timeout: duration = 1s}(n: i64) -> response<i64, i64>`,
  an adaptor serves `steps` and assigns an output built from the responses
  of calls of `steps` that it makes itself, for the requests it reads. The
  output depends on `steps.requests` through those calls (SVC-23), so every
  request and every response crosses a feedback (SVC-24), and no cycle is
  left.

  Deliberate rejections, bounded fragments, with every adaptor bound.
  `count_of` is a graph wired to its argument, and `answer` to both of its.

  | Declared | The cycle |
  | --- | --- |
  | For `feed a() -> i64`: `own` serves `a` with `a = a() + 1` | An adaptor that calls a `feed` it serves itself |
  | For two `subscribe`s `s1` and `s2` of `i64` by a key of `i64`: `a1` serves `s1` with `let u = s2(count_of(s1.keys))` and `s1 = {:}`, and `a2` is the same with the two names exchanged | `s1.keys`, the key `a1` joins of `s2`, `s2.keys`, the key `a2` joins of `s1`: calls between two `subscribe`s. No assigned output depends on either `keys`, so neither is fed back |
  | For `feed held() -> result<i64, error>` and `request ask{timeout: duration = 1s}(n: i64) -> response<i64, i64>`: `first` serves `held` with `held = ask(1).outcome`, and `second` serves `ask` with `ask = answer(ask.requests, held())` | `first` calls `ask`, and `second`, which serves it, calls `held`, which `first` serves: a cycle of calls with a `feed` on it (item 4). The output of `ask` depends on its `requests`, so both of its legs cross a feedback (SVC-24) and no cycle of connections is left: admission fails all the same |

  4. Adaptors call in a cycle where one calls an instance that it serves
     itself, or an instance whose adaptor calls, directly or through further
     adaptors, an instance that the first serves.
     - Every call on such a cycle is a call of a `request`.
     - A cycle with a call of a `feed`, of a `subscribe` or of a `publish`
       on it leaves the adaptors no ranks, and admission fails, whatever
       each adaptor does with what it reads, and whatever feedbacks stand on
       the cycle's other calls.
     - Joined meshes count here as one adaptor that serves a `subscribe`
       (MESH-8, condition 4).
  5. So `request`s may call each other in a cycle, and an adaptor may call a
     `request` it serves itself.
     - Such a cycle runs through the two feedbacks of SVC-24, one on the
       request and one on the response, which stand wherever the output of a
       `request` depends on its `requests` (SVC-23).
     - A cycle through a `request` that no feedback breaks is a cycle as any
       other is.

  SVC-39c. **A child graph is one node.** What a branch sends and what it
  reads are joined in the graph judged, though nothing in the branch joins
  them.

  Deliberate rejections, bounded fragments, with every adaptor bound, and with
  `wire`, `echo_sent`, `ask`, `spy` and `caller` of [SVC-39a](#timing)'s last
  row:

  | The client | The cycle |
  | --- | --- |
  | `fn client(on: bool, y: i64) -> i64 { return if on { ask(y).request + echo_sent() } else { 0 } }` | The branch, `ask.requests`, what is sent on `wire`, `echo_sent`, the branch: it sends the one and reads the other (item 6), though `y` does not come from `echo_sent`. With `let sent = if on { ask(y).request } else { 0 }`, `let seen = if on { echo_sent() } else { 0 }` and `return sent + seen` in its body it is accepted |
  | `fn client(closed: bool, y: i64) -> i64`, whose body is `if closed { return 0 }` and then `return ask(y).request + echo_sent()` | The same: what follows the `if` is one child. A graph with that `if` which then returns `ask(y).request` alone, and a caller that adds `echo_sent()`, are accepted |

  6. A child graph is one node of the graph judged, as SVC-23, item 1, has
     it.
     - So one that sends, and reads what its sending leads to with no
       feedback on the way, closes a cycle, though nothing in it joins the
       two.
     - Sending in one `if` and reading in another is no cycle: they are two
       nodes.
     - What follows a branch that returns is a child graph too (TIME-2),
       though no `if` is written around it.

  Conformance planned.

Accepted illustration, complete module: three services answered in the
graph, and their timing in simulation.

```hgl
module examples.services.desk

export feed limit() -> i64
export subscribe scaled(key: i64) -> i64
export request doubled{timeout: duration = 1s}(value: i64) -> response<i64, i64>

const fn tenfold(keys: set<i64>) -> dict<i64, i64> {
    var entries: dict<i64, i64> = {:}
    for key in keys { entries[key] = key * 10 }
    return entries
}

const fn twice(value: i64) -> result<i64, error> => ok(value * 2)

adaptor desk serves limit, scaled, doubled {
    limit = 100
    scaled = tenfold(scaled.keys)
    doubled = map(twice, doubled.requests)
}

fn under(value: i64) -> bool => value < limit()

fn looked_up(key: i64) -> i64 => scaled(key)

fn answered(outcome: result<i64, error>) -> i64 {
    when { return outcome }
}

fn asked(value: i64) -> i64 => answered(doubled(value).outcome)

fn sent(value: i64) -> i64 => doubled(value).request

test timing {
    bind desk
    assert eval under(value: [7, 200]) == [true, false]
    assert eval looked_up(key: [3]) == [_, 30]
    assert eval asked(value: [1, _, 5]) == [_, _, 2, _, 10]
    assert eval sent(value: [1]) == [_, _, 1]
}
```

`limit` is a constant, published when the graph starts, and reaches
`under` in that cycle (SVC-22). `scaled` depends on `scaled.keys`, so
`desk` sees the key 3 one cycle after `looked_up` joins it, and what it
publishes then reaches the client in that cycle (SVC-23). `doubled`
depends on `doubled.requests`: each request reaches `desk` in the next
cycle and its response reaches `asked` in the cycle after (SVC-24).
`asked` gives the outcome whole to `answered`, whose handler reads its
`i64` in that cycle (ERR-15), and `sent` gives the request
the response carries. Bound to an adaptor that never assigns an entry,
`asked(value: [1])` has one response, the `Err` of its time-out
(SVC-7), and it fails the node of `answered` (ERR-5). The
time-out is due one second after the request's cycle (core's CSVC-25),
and core gives the cycle that delivers its response (CSVC-27). Under
`desk`
itself, whose `doubled` reads `doubled.requests`, a client written
`doubled{timeout: 1us}(value)` has its time-out due in the cycle the
request would reach `desk` through the feedback: the request never
joins `doubled.requests`, `desk` answers nothing for it, its one
response is the time-out's, and the first row of SVC-24's table is not
for it.
Deliberate rejections: the test with no `bind`, where `limit`
is called and not bound (admission, SVC-11); a second `scaled = ...` in
`desk`, and `desk` with no `limit = ...` (SVC-10);
`fn hurried(value: i64, wait: duration) -> result<i64, error> => doubled{timeout: wait}(value).outcome`,
a connection given as a time-out, and `doubled{timeout: 0s}(value)`, a
time-out that is not more than zero (SVC-7);
`export subscribe priced(key: f64) -> f64` (`key.unstable`, SVC-42);
`export request quick(value: i64) -> response<i64, i64>`, which declares
no `timeout`, and `export request other{timeout: duration = 1s}(value: i64) -> i64`,
whose result is no `response` (SVC-2); and
`const fn direct() -> i64 => limit()`, a service called in value code
(`call.role`, SVC-3); and `if open { limit = 100 }` in `desk`, for a
connection `open` of `bool`, an output assigned in a block (SVC-38).
Conformance planned.

## Simulation and tests

- **SVC-27.** An adaptor that calls no channel is ordinary HGL. It runs
  in simulation, under `eval`, as it runs in real time, and needs
  nothing more: [`examples.services.desk`](#timing).
- **SVC-28.** A channel is stubbed by binding an HGL adaptor that serves
  it. The adaptor that calls the channel runs unchanged, and a test
  binds a stub the same way (SVC-11), one it declares itself among
  them (TST-1). Only a native adaptor cannot run
  in simulation: one bound in a run written `eval` fails admission
  (RUN-3, core's CRUN-4). Every other adaptor runs in simulation, a
  channel served by an HGL adaptor included.
- **SVC-29.** What crosses a `feed` or a `subscribe` may be recorded in
  one run and replayed in another in its adaptor's place: for a `feed`
  its output, and for a `subscribe` its keys and the dictionary
  assigned. A `request` has no such wrapper: recorded replies match only
  the requests that were recorded.

Accepted illustration, complete module: a channel, the adaptor that
calls it, a native adaptor for real time and an HGL one for simulation.

```hgl
module examples.services.wire

export feed heard() -> i64

channel wire(send: i64) -> i64

export adaptor listener serves heard {
    heard = wire(7)
}

export native adaptor socket{host: str, port: i64 = 9000} serves wire

adaptor echo serves wire {
    wire = wire.send
}

export fn listened() -> i64 => heard()

test stubbed {
    bind listener
    bind echo
    assert eval listened() == [_, 7]
}
```

`listener` sends the constant 7 when the graph starts, and what serves
`wire` is given it in that cycle (SVC-25). `echo` reads the 7 as
`wire.send` in that cycle (SVC-32) and assigns it back; that tick is an
arrival, which SVC-25 puts in a later cycle and core's CSVC-12 in the
next, one smallest step later, so the trace is `[_, 7]`. With `socket` bound in `echo`'s
place by an application that writes `run`, `listener` is unchanged, and
`heard` ticks when the outside sends.

Expected observation (SVC-34): under `bind echo`, which sets no status,
a read of `wire.status` in `listener` is `connected` in the first cycle
and never ticks again, and `wire.error` is never valid.

Expected observation (SVC-33, with the delivery of a setting core's
CSVC-13 and the status at the start core's CSVC-22): `socket` is bound
in a real-time run, and its link fails with
an error `e1`, reconnects, fails with `e2`, and is set `failed` again
with `e3` before any other setting. `listener` reads:

| The setting delivered | `wire.status` | `wire.error` |
| --- | --- | --- |
| None yet | `not_connected` (CSVC-22) | Not valid |
| `connecting`, then `connected` | Ticks with each | Not valid |
| `failed`, with `e1` | Ticks: `failed` | Ticks: `e1` |
| `connecting`, then `connected` | Ticks with each | No tick: holds `e1` |
| `failed`, with `e2` | Ticks: `failed` | Ticks: `e2` |
| `failed`, with `e3` | Ticks: `failed` again | Ticks: `e3` |

Deliberate rejections: `bind socket{host: "wire.example"}` in place of
`bind echo` in the test, a native adaptor under `eval` (admission,
SVC-28); the test with `bind listener` alone, where `wire` is called
and not bound, and one that binds both `echo` and `socket`, two adaptors
serving `wire` (admission, SVC-11); `fn tapped() -> i64 => wire(1)`, a
channel called outside an adaptor, a second `wire(8)` in `listener`,
and `for i in 0..<2 { let got = wire(i) }` there, which composes two calls
(SVC-13); `let got = wire(7)` followed by `heard = conflate(got)`, a
form given a binding, and `burst{max_burst: n}(wire(7))` for an `n`
that `listener` reads from the store where its graph is built
(SVC-16);
`channel wide(a: i64, b: i64) -> i64` (SVC-14);
`heard = if open { wire(7) } else { wire(8) }` in `listener`, for a
connection `open` of `bool`, two sites of one channel (SVC-40);
`channel samples() -> rolling_window<f64, 5>`, called alone or under
`conflate`, and, for a struct `Quote`,
`channel held(send: atomic<Quote>?) -> i64` (SVC-41); and
`bind{max_pending: 8} echo` in the test, a bound on an adaptor that is
not native (SVC-20). Conformance planned.

## Native adaptors

- **SVC-30.** `native adaptor name{options} serves a_channel` declares
  an adaptor that target code implements. It follows the conventions of
  a native declaration.

  1. A native adaptor serves exactly one interface, a channel.
  2. Its declaration has no body, and `export` is written on it and
     nowhere else (NATIVE-1). Its options are configuration parameters,
     declared as an adaptor's are (SVC-10) and given by `bind` (SVC-11).
  3. Its implementation is written in a part of its module, the same
     head with a body that lists the hooks `start` and `stop`, each
     once, and `when`, once, where the channel has a parameter
     (NATIVE-3): `start` and `stop` are the link's, and `when` is the
     entry for what is sent on the channel. A `when` for a channel with
     no parameter rejects, and `start` and `stop` then stand with no
     `when`, which a node's hooks may not (NATIVE-3). A hook written
     twice rejects, a `when` too, where a node's repeated `when` adds
     nothing. The body injects nothing. `{}` keeps meaning a graph, and
     is no implementation of a native adaptor.
  4. An implementation completes the declaration of its name whose
     options and served channel it repeats (NATIVE-2), and a selected
     provider supplies it (NATIVE-4, NATIVE-7).
  5. The typed interface the target code implements is derived from the
     channel's signature (SVC-14): where the channel has a parameter, an
     input entry that takes its type, and where it has a result type
     R, a way to offer a `delta<R>` into the run (SVC-16, item 8): the
     value for a scalar, and for an `atomic<V>` whose V is not nullable.

  Accepted illustration, the selected part for `socket` of
  [`examples.services.wire`](#simulation-and-tests), which
  declares `channel wire(send: i64) -> i64` and
  `export native adaptor socket{host: str, port: i64 = 9000} serves wire`:

  ```hgl
  module examples.services.wire part provider

  native adaptor socket{host: str, port: i64 = 9000} serves wire {
      start;
      when;
      stop;
  }
  ```

  Deliberate rejections: `export` on the part's `socket`;
  `native adaptor socket{host: str, port: i64 = 9000} serves wire {}`,
  a graph's body; `native adaptor both serves wire, heard`, a second
  interface, and `native adaptor feeder serves heard`, a service; and a
  part's `native adaptor absent serves wire { start; when; stop; }`,
  which no declaration of the module names (NATIVE-2). Conformance
  planned.
- **SVC-31.** What a target's implementation of a native adaptor is
  given, and what it must do, is core's
  [services contract](https://github.com/hhenson/hgl_core/blob/main/spec/services.md)
  (CSVC-9): its options, a start and a stop, one entry for the input
  where the channel has one, a way to offer a delta of the output type
  into the run where it has one, which is the value for a scalar and
  for an `atomic<V>` whose V is not nullable, a way to set the status,
  and a way to end itself with a terminal `failed` (SVC-17). The last
  three, with
  the queues they fill and their bounds, are the part of the adaptor
  that the compiler supplies (SVC-20). The channel contract
  passes no handle to HGL: what
  the link holds, a socket or a session, stays in target code (TIME-6,
  NATIVE-6).

## Core boundary

Core owns the delivery of outside events and the queue of a native
adaptor with its bound (CSVC-1, CSVC-2), the receiving of
`burst` and `conflate` (CSVC-3, CSVC-11), `channel_status`, the delivery
of its settings, the status at the start and the stop of a link that
flaps (CSVC-4, CSVC-13, CSVC-21, CSVC-22), the scheduling of fed-back
values (CSVC-5), `requestor_id`, `request_id`, a request's key and the
types of what an adaptor reads and assigns (CSVC-6, CSVC-14, CSVC-23,
CSVC-24),
`response<Req, Resp>`, the cycle and the `err` of a time-out, the
priority of cancellation, reply and time-out, and the delivery of
responses at most one in a cycle in no guaranteed order (CSVC-7,
CSVC-15 to CSVC-17, CSVC-25, CSVC-26), a client that holds
no key while its argument is not valid (CSVC-29), the measure of a link
that flaps and what its terminal `failed` leaves (CSVC-34, CSVC-40),
the arrival an HGL
adaptor makes and a channel call in a branch that is not selected
(CSVC-12, CSVC-19), a value that
a call sends whole (CSVC-20), and what a target provides for a
native adaptor and its life (CSVC-9, CSVC-18, CSVC-30, CSVC-31).
Core owns too the default bound of a queue with none written
(CSVC-10), and when a request counts as answered (CSVC-35).
Core owns as well the cycles in which responses that wait are
delivered (CSVC-27), how a request's entry is published (CSVC-32),
what a value sent gives what serves the channel (CSVC-33), the
cancelling of a removed client's requests (CSVC-36), the cycle of a
setting that an HGL adaptor makes (CSVC-38), what is offered or
assigned to an instance of a channel that nothing calls (CSVC-39),
and when the `stop` of
an adaptor that a terminal `failed` ends and the `start` of a reset
are called, with a reset that comes before the terminal `failed` is
delivered and what the call sends in the cycle of the reset
(CSVC-42). The collapsing of deltas on a native adaptor's queue, what
two deltas conflict in, and the delta that an HGL adaptor's arrival
is are core's too (CSVC-3, CSVC-20).
Core owns the `requestor_id` of a
`publish`'s client and that the run holds no queue for one (CSVC-43),
the type of what its adaptor reads, when a client has an entry, and
the cycles in which its changes reach the adaptor (CSVC-44 to
CSVC-47).
`response`, `requestor_id`, `request_id` and `channel_status` are
prelude names
(UNIT-11). The language owns the declarations, `bind`, the receiving
forms, and the timing rules.
