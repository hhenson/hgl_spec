# Services and adaptors: design note

Status: design note, not specification. It records a design session with the
owner on 2026-12-12 and is input for drafting the chapters. Nothing here is
an agreed rule of the language until a chapter states it. Each item is
marked **Owner** (the owner decided it in the session) or **Owner (review)**
(decided in the review below). Spellings are the ones used in the session.
Rule IDs are provisional.

Reviewed by the owner with the operator on 2026-12-12 (evening) against the
architect's validation (hgl_spec#477): decisions from that review are marked
**Owner (review)**, the architect's proposals that the review kept among
them. No item is left unconfirmed. The outside link is now a `channel`;
"connection" stays the spec's word for a graph edge.

The owner decided further points on 2026-12-13, with the operator. They
are listed under [Decisions of 2026-12-13](#decisions-of-2026-12-13) and
marked **Owner (13 Dec)**. Where one replaces an item above, the item
stands as the session of 2026-12-12 left it, and the later decision
holds.

The owner decided the points then left open on 2026-12-20, with the
operator. They are listed under
[Decisions of 2026-12-20](#decisions-of-2026-12-20) and marked
**Owner (20 Dec)**, on the same terms: an earlier item stands as it was
left, and the later decision holds.

The C++ in the last section is an illustration of the shape a target must
give. It is here because the session fixed it; a chapter would state the
contract and leave the symbols to the target.

## Scope

How a program reaches the world outside a run: shared streams and calls that
many graphs use (services), the code that provides them (adaptors), and the
one construct through which an outside event enters a cycle (a channel).

Not covered: networked distribution of services, authentication, retry and
deployment policy.

## Where this starts from

- Core's execution chapter has no rules yet for outside events in real time.
  The library holds no real-time adaptor until core has that contract
  (STD-10).
- A source is a `fn` with `yield` (SOURCE-1). It sets its own next time.
  Nothing lets another thread deliver a value.
- The injectables are a closed list (TIME-8). A resource handle is no
  ordinary state or cache value (TIME-6), and a native type is a temporal
  payload only where its capabilities admit it (NATIVE-6).
- A graph is ranked and has no feedback (TIME-2, EXPR-4).
- The application file chooses the mode: `run` is real time, `eval` is
  simulation (RUN-3). Source text does not read the host clock to choose its
  meaning.
- An operator's identity is `(module, name)` (GEN-4). A native is bound when
  the run is admitted, with no registry at run time (NATIVE-7).

## Model

Four interface kinds and two kinds of implementation.

| Construct | Role | Callers |
| --- | --- | --- |
| `feed` | No input, one shared output | Any number |
| `subscribe` | A stream for each key; equal keys share one | Any number |
| `request` | One request, one correlated response | Any number |
| `channel` | The link to the outside: at most one input and one output | One, in an adaptor |
| `adaptor … serves …` | An HGL graph that implements `feed`, `subscribe` and `request` interfaces, or a `channel` for simulation (SVC-28) | |
| `native adaptor … serves …` | Target code that implements a `channel` | |
| `bind … [at "path"]` | Chooses an implementation; application files and tests only | |

Sketch of module `market` from the 2026-12-12 session (types, helper
functions, `strategy`, and `sim_fix_channel`'s body are left out; later
decisions below replace `order: Order` with `atomic<Order>` and `-> Msg`
with `-> atomic<Msg>`):

```text
module market

export feed ticks() -> Tick
export subscribe quotes(symbol: str) -> f64
export request place{timeout: duration = 5s}(order: Order) -> response<Order, Ack>

channel fix_channel(send: Msg) -> Msg

export adaptor fix serves ticks, quotes, place {
    let msgs = burst(fix_channel(outbound(place.requests, quotes.keys)))
    ticks = ticks_of(msgs)
    quotes = quotes_of(msgs, quotes.keys)
    place = acks_of(msgs)
}

export native adaptor my_fix_channel{host: str, port: i64} serves fix_channel

adaptor sim_fix_channel serves fix_channel {
    /* HGL, for simulation: reads what is sent and assigns fix_channel's
       output (SVC-9, SVC-10); body left out */
}
```

```hgl
application desk.live
use market as market
bind market::fix
bind{max_pending: 10_000} market::my_fix_channel{host: "fix.example", port: 9876}
bind market::fix at "venue.b"
bind market::my_fix_channel{host: "fix-b.example", port: 9876} at "venue.b"
run market::strategy()
```

`strategy` is an entry that `market` exports.

A client calls an interface as it calls a function:

```hgl
let last = ticks()
let px = quotes("ABC")
let ack = place(order)                  # the declared 5 s time-out
let ack_fast = place{timeout: 1s}(order)
let px_b = quotes{path: "venue.b"}("ABC")
```

## Interfaces

- **SVC-1.** Owner: there is no adaptor kind apart from services. What hgraph
  calls an adaptor is an implementation of service interfaces.
- **SVC-2.** Owner: the keyword of a declaration names its kind: `feed`,
  `subscribe`, `request`, `channel`. Owner (review): each is a keyword only
  where a declaration begins.
- **SVC-3.** Owner: an interface's identity is nominal, `(module, name)`. A
  bound instance is named with a `path` option on the call,
  `quotes{path: "venue.b"}(key)`. Owner (review): `path` is a `str` and a
  compile-time constant (GEN-8, UNIT-13), for `at "path"` and `{path: …}`
  alike, so every instance is known when the run is admitted; a call with no `path` names
  the interface's default instance, but for a channel called by an adaptor
  bound at a path, which SVC-12 gives. Sharing (SVC-4, SVC-5) is within one
  bound instance: `quotes("ABC")` and `quotes{path: "venue.b"}("ABC")` are
  two streams.
- **SVC-3a.** Owner (review): a `feed`, a `subscribe` and a `request` are
  the same as any other function, as an operator is: each has a function
  type (FN-17) and can be passed where a function is expected,
  `map(quotes, symbols)`. Options such as `path` or `timeout` are fixed
  where it is passed, `map(quotes{path: "venue.b"}, symbols)`. A `channel`
  is not passed: it is only called, once, in an adaptor's body (SVC-13).
- **SVC-3b.** Owner (review): generic interfaces are supported. A `bind`
  binds either the generic implementation or one instantiation. When the
  generic is bound, each point of use instantiates the generic
  implementation for its type arguments. A binding may specialise the
  implementation for given type arguments; the specialisation is used for
  those, the generic for the rest.
- **SVC-4.** Owner: a `feed` has no input and one output that every caller
  of one bound instance reads.
- **SVC-5.** Owner: a `subscribe` gives a stream for each key. Callers of
  one bound instance with equal keys share it. It is also the form for a stream made for one user:
  the key is that user's request value. Owner (review): the key's type must
  be one a `set` takes (TYPE-1, `key.unstable`): a type holding an `f64` at
  any depth is no key.
- **SVC-6.** Owner: a `request` is a true request and reply. Each tick of the
  argument is one request and has exactly one response, unless its client
  is removed first (SVC-9): then it has none. Its parameter is the plain
  request type; there is no `request<T>` marker.
- **SVC-7.** Owner: a `request` returns a response, which holds the request
  that was sent and the outcome. Owner (review): its type is
  `response<Req, Resp>`: `.request` is a `Req` and the outcome is a
  `result<Resp, error>`, using the built-in `error` (no error type
  parameter). A time-out, which the run gives, and a rejection or a failure
  that the adaptor reports, a failed channel among them, are `Err`. A failed
  channel alone settles no request: the adaptor answers (SVC-17). Client
  code holds no correlation id. Owner (review): the time-out is a
  configuration parameter of the `request` declaration with a default,
  `request place{timeout: duration = 5s}(...)`, overridable at the call
  (FN-18); the run, not the adaptor, enforces it, so that every request
  whose client remains has exactly one response.
- **SVC-8.** Owner: where several responses for one call site arrive in a
  cycle, they are delivered one in each cycle in arrival order. Owner
  (review): there is no list option: a request call takes one request at a
  time and its responses are unrolled one per engine cycle in arrival
  order, however many there are and however they were enqueued (one by one
  or as a batch). The adaptor still sees its
  outstanding requests together, as a dictionary by `request_id` (SVC-9).
  `burst` and `conflate` apply to a channel call only.

## Adaptors

- **SVC-9.** Owner: an implementation sees its clients batched.

  | Kind | Reads | Assigns |
  | --- | --- | --- |
  | `feed` | Nothing | The output |
  | `subscribe` | `set<K>`, the keys in use | `dict<K, V>` |
  | `request` | The outstanding requests, by request id | The responses, by request id |
  | `channel`, served in HGL (SVC-28) | What is sent on it | Its output; each tick is one arrival |

  An outstanding request leaves once it is answered or times out; the adaptor
  learns of a time-out as that removal. Owner (review): a client in a `map`
  or `switch` child joins when the child is built and leaves when it is
  removed: a `subscribe` key leaves `keys` unless another caller still uses
  it; the child's outstanding requests leave `requests` as a time-out does,
  and no response is delivered to a removed child; a `feed` has nothing to
  join or leave. Owner (review): a request id is a
  core opaque type, `request_id`: a dictionary key that can be compared, and
  that user code can neither build nor do arithmetic on.
- **SVC-10.** Owner: one implementation may serve several interfaces, so an
  implementation is a declared unit, `adaptor name{options} serves a, b, c`,
  whose body is one graph. It reads each served interface's input by the
  interface's name and assigns each one's output. Owner (review): each
  served interface's output is assigned exactly once in the body; never
  assigned, or assigned twice, is a compile error. The interface's name
  gives read-only members: `keys` for a `subscribe`, `requests` for a
  `request`, `status` for a `channel`.
- **SVC-11.** Owner: an implementation is chosen only by `bind`, in an
  application file or in a test. `bind adaptor{options}` binds every
  interface it serves. `bind adaptor{options} at "path"` binds them on a
  named path. Owner (review): an interface that is called and not bound, and
  two adaptors serving one interface on one path for the same type
  arguments, each fail admission (a specialisation beside the generic is
  no duplicate: SVC-3b selects first);
  "called" includes calls in every branch, case and child that wiring lays
  out, selected or not (FN-3).
  Owner (review): in a test, `bind` stands inside the test and binds for that
  test only.
  The application file's statement list (UNIT-14) and a test's (TST-3) are
  extended to admit `bind`; nowhere else admits it.
  Owner (review): an adaptor's properties (its options, such as a host or a
  port, and `bind`'s own `max_pending`) are given only where it is bound,
  never at a point of use. A call gives only the interface's own options
  (`path`, and a `request`'s `timeout`). Start-up replaces an entry's
  arguments only (RUN-2), not a `bind`'s options.
- **SVC-12.** Owner: an adaptor bound at a path uses the `channel` bound at
  that path, unless its call names another.

## Channels

- **SVC-13.** Owner: a `channel` is the only way an outside event enters a
  run. It stands only in an adaptor's body and is called once there. A client
  never holds a channel; it goes through an adaptor's `feed`, `subscribe`
  or `request`.
- **SVC-14.** Owner: a `channel` has at most one input and at most one
  output. The adaptor chooses how to carry several kinds of message, by an
  enum or a struct.
- **SVC-15.** Owner: a `channel` declares a signature and nothing of how it
  is received or provided. Options of the transport (a host, a port) belong
  to the native adaptor that serves it.
- **SVC-16.** Owner: the adaptor chooses how arrivals are received, where it
  uses the channel.

  | Use | Delivery | Type |
  | --- | --- | --- |
  | `fix_channel(x)` | Tick by tick, each at least one engine cycle after the last | `Msg` |
  | `burst(fix_channel(x))` | All that is pending, once in a cycle, in arrival order | `atomic<list<Msg>>` |
  | `conflate(fix_channel(x))` | The most recent arrival when the cycle runs | `Msg` |

  The native adaptor does nothing for these: the run applies them to the
  channel's pending arrivals. Owner (review): `burst(...)` gives
  `atomic<list<R>>`, R the channel's output type. `burst` and `conflate` are
  forms that take the channel call itself, not a stream value, so they apply
  to a channel and nothing else. `burst` takes an option `max_burst`,
  `burst{max_burst: 500}(fix_channel(x))`: at most that many arrivals in
  one cycle, in arrival order; the rest stay pending for the next cycle
  (and count against `bind{max_pending: …}`). With no `max_burst`, a burst
  takes all that is pending. `max_pending` bounds how much can accumulate;
  `max_burst` bounds how much one cycle processes, and must be at most
  the channel binding's `max_pending`: admission fails otherwise, since both
  are known then.
- **SVC-17.** Owner: a channel reports its status, as a core enum that the
  connector emits, so that the adaptor sees the state of the link. Owner
  (review): the enum is `channel_status`:

  | Member | Meaning |
  | --- | --- |
  | `not_connected` | Before the first connect, and after a clean close |
  | `connecting` | The first attempt, and every reconnect |
  | `connected` | Up |
  | `failed` | Down; an `error` beside the status says why. The native adaptor may go back to `connecting` |

  The adaptor reads it through the channel's declared name, as it reads
  `quotes.keys`: `fix_channel.status`. There is no `stopped`: no cycle runs
  after stop, so nothing could read it (RUN-4, CRUN-2). Owner (review):
  overflow is an error on the channel's output, which may carry a
  `result<…, error>` for that. Since the connector offers both a trying and a
  blocking enqueue, overflow is a problem only when the native adaptor cannot
  handle it; then it is a failure of the link: the status goes to `failed`
  with the error beside it. Withdrawn by the
  architect in the validation: the run failing outstanding requests on a
  failed channel; the adaptor's graph answers them, and the run guarantees
  the time-out only.
- **SVC-18.** Owner: enqueueing an outbound value says nothing of its
  delivery. Where a protocol has a delivery receipt, the native adaptor sends
  it back on the output and the adaptor's graph acts on it.
- **SVC-19.** Owner (review): in real time an arrival from outside runs in a
  cycle whose time is the host clock's, no earlier than one step after the
  previous cycle and no later than the next scheduled time. In simulation,
  where an HGL adaptor serves the channel, the host clock drives nothing:
  core schedules the later cycle. Order is kept within a channel. Owner
  (review): an arrival never joins a cycle already under way; how many
  threads a target uses is not stated (RUN-5).
- **SVC-20.** Owner (review): at the bound on pending arrivals, an offer is
  refused or waits, as the caller of the connector chooses. Owner (review):
  the bound belongs to the run, which holds the pending arrivals, so it
  applies alike to a native channel and to an HGL simulation of one. It is
  an option of `bind` itself, in the usual options position:
  `bind{max_pending: 10_000} market::my_fix_channel{host: "fix.example", port: 9876}`.

## Timing

- **SVC-21.** Owner: the tick count is the lowest that can be supported, and
  it is decided by the adaptor's graph, not by a call site.
- **SVC-22.** Owner: what an adaptor publishes reaches its clients in the
  same cycle. A `feed`, and a stream that comes from a `channel`, add no
  tick. The response of a `request` answered in the graph is the exception
  (SVC-24).
- **SVC-23.** Owner: what a client sends reaches the adaptor in the same
  cycle where that closes no cycle in the graph. Where an adaptor's output
  depends on its input in the graph, the input is one cycle later. This is
  judged on the adaptor's graph alone (SVC-21): a client could close the
  loop, so the delay applies whether or not a given client does.
- **SVC-24.** Owner: a `request` whose reply is produced in the graph is
  always two ticks, one on the request and one on the response. This is fixed
  so that it is the same for every client and no cycle between graphs can
  form. A `request` that goes out through a `channel` and whose reply comes
  back through it adds no tick: the reply arrives when the outside answers.

  Owner (review), the mechanism, as hgraph does it: the delay is a
  *feedback*, an edge whose value is delivered in the next engine cycle and
  which therefore does not count for ranking (TIME-2 is amended to admit it;
  user code still writes no feedback, EXPR-4). The run inserts one only
  where a client could otherwise close a cycle through the adaptor, by the
  adaptor's graph and not by what one call site does:

  | Case | Request into the adaptor | Result back to the client |
  | --- | --- | --- |
  | Adaptor's result depends on the request in the graph | Through a feedback: the adaptor sees it next cycle | Through a feedback: the client sees it the cycle after (the adaptor may itself call another `request` server) |
  | Request goes out on a `channel`, or the result is not tied to the request | Same cycle, no feedback | No feedback; where it comes back as a channel arrival it is still at least one engine cycle later |

  Core schedules the cycle that delivers a fed-back value, so it runs in
  simulation as well as live (CRUN-4). Whether a cycle would form is judged
  across all the interfaces one adaptor serves, since a client can close a
  loop through two of them. In the example above, `fix` is the second
  row: `place.requests` reaches `acks_of` only through `fix_channel`.
  Written `acks_of(msgs, place.requests)`, the result would depend on the
  request in the graph, and the first row would apply.
- **SVC-25.** Owner (review): the output of a `channel` never depends on its input
  in the same cycle, whether a native adaptor or an HGL adaptor serves it. An
  adaptor then has the same tick counts with its channel stubbed as it has
  live.
- **SVC-26.** Dropped (owner review): a report of each interface's tick count
  is compiler documentation, not a rule (ERR-1).

## Simulation and tests

- **SVC-27.** Owner: an adaptor with no `channel` is ordinary HGL and needs
  nothing more to run in simulation.
- **SVC-28.** Owner: a `channel` is stubbed by binding an HGL adaptor that
  serves it. The adaptor that uses the channel runs unchanged. A test
  binds stubs the same way. Owner (review): only a native channel adaptor
  cannot run in simulation: one bound under `eval` fails admission (RUN-3,
  CRUN-4). Every other adaptor runs in simulation, and so does a channel
  served by an HGL simulation implementation. TST-17 narrows from
  "adaptors" to native channel adaptors.
- **SVC-29.** Owner: a coarse wrapper that records and replays what crosses
  an interface is supported for `feed` and `subscribe`. It does not suit
  `request`, whose recorded replies match only the requests that were
  recorded.

## What a target provides for a native adaptor

- **SVC-30.** Owner: `native adaptor name{options} serves a_channel`
  declares the implementation. The compiler derives a typed interface from
  the `channel` signature, and the target code implements it. Owner
  (review): it follows the existing native conventions: a declaration with
  no body, `export` on that declaration only (NATIVE-1), and the target's
  implementation supplies the hooks `start`, `when` (the input entry,
  where the channel has an input) and `stop` (NATIVE-3); `{}` keeps meaning
  a graph.
- **SVC-31.** Owner: the implementation has the options as fields, a start, a
  stop, and, where the channel has an input (SVC-14), one entry for it.
  Where the channel has an output it is given a way to send into the run.
  What it sends is a delta of the output type, the value for a scalar and
  for an atomic that is not nullable (20 Dec, "Everything sent is a
  delta" below). Owner (review): the run calls start, stop and the input entry one at a time,
  and none of them may block; the channel contract passes no handle to
  HGL. Owner (review): a trying send and
  setting the status may be called from any thread, and a blocking send
  from any thread but one the run is calling start, stop or the input entry
  on; after stop they do nothing; a failed start fails the run's start
  phase.

Illustration, C++:

```cpp
// from: channel fix_channel(send: Msg) -> Msg
struct FixLinkConnector {
    bool try_send(Msg value);        // any thread; false at the pending bound
    void send_blocking(Msg value);   // waits for room; not from start(),
                                     // stop() or on_input(), which may not block
    void set_status(ChannelStatus status);  // any status but failed
    void set_failed(Error error);    // failed, with the error beside it
};

struct MyFixLink : FixLinkConnector {
    std::string host;                // options, set before start()
    int64_t port;

    void start();
    void stop();
    void on_input(const Msg& value);
};
```

## Decisions of 2026-12-13

- **Requests and keys.** Owner (13 Dec): a request has a single atomic
  argument, and so has a subscription key. Neither can be partial, and
  neither is a `T?`. This replaces the plain `Order` of the example
  above, which is written `atomic<Order>`. The `requests` an adaptor
  reads are keyed by the tuple `<requestor_id, request_id>`, and so are
  the outcomes it assigns. The request is the entry's value and part of
  no key: `map` over `requests` gives the adaptor each request, and it
  may attach the request to its response. So a request need not be
  usable as a key, and any single atomic type is one, an `f64` among
  them (SVC-9). The key replaces that of the session's record, the
  tuple of the requestor's id and the request (owner, 13 Dec, about
  11:00).
- **Responses.** Owner (13 Dec): each response belongs to its request.
  At most one response is returned in an engine cycle for one call, and
  the others wait. The order of delivery is a light best effort, by the
  time each request was received for example, and is not guaranteed.
  This replaces "in arrival order" in SVC-8. A response and a time-out
  in one cycle: the response wins. A time-out due in the cycle its
  client is removed wins over the removal. The
  [decision of 20 Dec](#decisions-of-2026-12-20) replaces this last
  point.
- **The bound.** Owner (13 Dec): `max_pending` bounds only the queue
  that a native adaptor's external thread fills toward the graph. That
  queue, and the logic of its bound, belong to the part of the native
  adaptor that the compiler supplies, and sit outside any cycle. An HGL
  adaptor has no such queue, and the bound does not apply to its
  arrivals. This replaces "applies alike" in SVC-20. An offer that has
  waited longest gets freed room first.
- **Status.** Owner (13 Dec): settings of a status are delivered in
  order, one in a cycle, none merged. A native adaptor has a limit on
  its status changes, set where it is bound, with a default. The part
  of the adaptor that the compiler supplies detects a link that flaps,
  by the size of the queue its settings wait on, and stops itself: the
  run does not decide it. The adaptor then stays stopped for the run,
  but one inside a child of a temporal `if` or `switch` is started
  again when its branch is. A stub is `connected` by default and may
  set its status, to simulate failures in tests.
- **What crosses a channel.** Owner (13 Dec): a delta value, which for
  an atomic is the value. An implementation compacts the deltas on the
  queue where the structure allows: deltas of a dictionary collect until
  one names a key that the collected delta already holds.
- **A channel in a temporal child.** Owner (13 Dec): a channel call may
  stand in a child of a temporal `if` or `switch`. One site is one call
  however often the child starts, two sites reject, in exclusive
  branches too, and the status ticks while the child is not selected.
- **What an HGL adaptor reads of a channel.** Owner (13 Dec): what is
  sent is read as the channel's name and the name of its parameter in
  the declaration, `fix_channel.send` above, and the result is assigned
  by the channel's name. No member name is fixed. This settles the last
  item of "Not decided in the session".
- **Cycles of calls.** Owner (13 Dec): calls between services other
  than `request` may form no cycle, since the adaptors would have no
  ranks: the program rejects. `request` services may call each other in
  a cycle, an adaptor's own among them, through the two feedbacks of
  SVC-24.
- **Smaller points.** Owner (13 Dec): a bound adaptor is started though
  nothing calls its services. A `timeout` of zero or less rejects. A
  `request_id` converts to `str`, with a text the implementation
  chooses, equal for equal ids and unequal for unequal ones. A test may
  declare an adaptor of its own, a stub only. Generic interfaces and
  adaptors follow a function's signature rules, `requires` included.
  Each served interface names every type parameter of a generic
  adaptor. An output is assigned at the level of the adaptor's body
  only.
- **Accepted as proposed.** Owner (13 Dec): the chapter's SVC-33,
  SVC-37 and SVC-41, and core's rules for the settings and the start of
  a status, ids, keys and requests, the cycle of a time-out, a
  channel call that is not live and the life of a native adaptor. Of a
  removed client the owner decided the tie with a time-out, above. The
  record is on hgl_spec#481 and hgl_core#566.
- **Answers of about 11:30.** Owner (13 Dec), to the review of the
  record: `conflate` merges deltas until the value is taken, which
  for deltas replaces "the most recent arrival" of SVC-16 above. In
  normal queueing, merging stops when the next delta would touch a key
  already merged, and that delta starts the next tick. `burst` gives every
  delta, or every tick so formed: two forms. Only an adaptor that the
  flap guard stopped can be started again, by an explicit reset, and
  not by the restart of a branch: this replaces "started again when its
  branch is" above. Status changes wait on a queue of their own,
  `max_status_pending`, 100 by default, and when it is full the adaptor
  ends with a final `failed` and the error `channel.flapping`.
  `max_pending` on the `bind` of an HGL adaptor rejects. A client whose
  argument has no value holds no key, on trial.
- **Answers of about 13:00.** Owner (13 Dec): a native adaptor with no
  `max_pending` written gets a default bound. The part of the adaptor
  that the compiler supplies holds no base for a delta to change: each
  delta sits in the queue as offered. As the push node takes from the
  queue into the graph it merges successive deltas into one tick, and
  stops when the queue is empty or when the next delta would touch a
  key already merged, the rule of normal queueing above. This replaces
  "compacts the deltas on the queue" above. What a tick whose merged
  deltas leave a required field unset gives is left to a proposal. A
  request is answered when its response is taken.
- **Answers of about 16:30.** Owner (13 Dec): the default bound is
  `10_000`. The deltas of a dictionary, a struct, a set and a list
  merge as they are taken, each until the next would touch a key, a
  field, a member or a position already merged. A delta has no
  required field by definition, so a tick of merged deltas leaves none
  unset: this replaces "left to a proposal" above. Ordinary settings
  of a status are delivered in order, one in a cycle. A terminal
  `failed`, the flap guard's included, discards the settings still
  queued and is delivered next. Arrivals already accepted are still
  delivered. After the terminal `failed`, further sends are dropped. A
  reset starts the adaptor again with an empty status queue.
- **Not designed.** Owner (13 Dec): a stream mode, in which requests
  and replies are independent streams with no time-out, waits for a
  use. The decision of 20 Dec on `publish`, below, replaces it.

## Decisions of 2026-12-20

- **The queue collapses.** Owner (20 Dec): "The queue holds delta
  values, deltas can be collapsed when the result does not conflict, a
  burst is a drain of the queue into a list to provide to the user.
  Whilst queuing the deltas can collapse." Collapsing is required
  whenever the result does not conflict, so that every implementation
  queues the same deltas, and it is the only behaviour: there is no
  uncollapsed form. A list delta whose `size_modified` is not null
  names every position, which is the conflict rule for a change of a
  list's size. Merging is then the queue's, as it fills, and not the
  take's: this replaces "merges successive deltas into one tick" as
  the push node takes, and "each delta sits in the queue as offered",
  in the answers of 13:00 and of 16:30 above.
- **`burst`.** Owner (20 Dec): "burst is a list of deltas, the delta is
  held in the list. Its application is the receiver's responsibility."
  The members of the list are `delta<T>` for every adaptor, and a
  whole value arrives as a full delta. This replaces `atomic<list<R>>`
  in SVC-16 above. `burst` has one form, which replaces the two forms
  of the answers of 11:30. The drain into the list is delta by delta,
  as a mental picture: an implementation may give a list view over the
  queue. The example's channel is then written with the result
  `atomic<Msg>`, whose delta is the message, so that `msgs` stays a
  list of messages.
- **Everything sent is a delta.** Owner (20 Dec), of a stub that is
  given `a: 1` and then `b: 1`: "a burst would have seen a:1, b:1
  then so would have a normal non-burst reader." What a stub assigns
  arrives as its deltas, one for each tick, and a plain reader and a
  reader of `burst` are given the same deltas. And of the queue: "The
  queue is only provided deltas. This is a channel specific
  constraint. The channel could be configured as atomic<dict<...>>, in
  which case we stream full dicts, since the delta of an atomic is its
  value." A native adaptor offers deltas of its channel's result type
  and nothing else, so no whole value is held on its queue. A service
  whose values are to replace one another declares an atomic result:
  each arrival is then the value, and none collapses with another. A
  stub follows TIME-7 as any node does: where its connection is
  published whole, the tick's delta carries the removals. Each
  tick of what a stub assigns, where a call names the instance, is an
  arrival, whatever it leaves unset. A publication that changes
  nothing is no tick (TIME-7) and makes none, where a native adaptor's
  offer of a delta that names nothing, accepted with none pending, is
  an arrival. The rule of 13 Dec, that a stub's tick is an
  arrival only where it leaves a whole value to read, is dropped for
  arrivals, and stays for what a call sends. This replaces "a whole
  value arrives as a full delta" above. What a stub assigns can also
  become not valid, which is no tick. The parts it lost are an arrival
  all the same (SVC-16e): the next delta would otherwise join parts
  that the stub no longer holds.
- **An offer at the bound.** Owner (20 Dec): "We can't be sure it will
  collapse and so we have to assume it won't." A delta offered when
  the queue is at its bound is refused or waits, as any offer there,
  whether or not it would collapse. Of a bound of one, the owner:
  "a queue of length 1 (blocking) is effectively delta by delta and
  they never collapse. The collapsing queue is obviously different."
- **`max_burst`.** Owner (20 Dec): it is not compared with the default
  bound. A larger value is accepted and never reached.
- **Status.** Owner (20 Dec): a native adaptor gets a terminal `failed`
  of its own, and what the answers of 16:30 say of a terminal `failed`
  covers it. A reset is an option of the channel call,
  `fix_channel{reset: again}(x)`, with `again` a signal. A reset
  before the terminal `failed` is delivered starts nothing and is not
  kept: the `failed` is always delivered. A reset sends nothing of
  itself, and the restarted adaptor gets the next value sent. A stub
  sets its status with `wire.status = link`, where `link` is a
  `result<channel_status, error>`. A channel parameter named `status`
  is rejected where it is declared.
- **A removed client.** The owner (20 Dec) gave removal priority
  over both a reply and a time-out in the same cycle, whatever the
  ranks. "If not removed and no result then time-out can proceed."
  This replaces the tie with removal decided on 13 Dec. The run
  knows the deadline at the start of the cycle. The entry leaves
  `requests` then, even through a feedback, before the run knows
  whether the client will leave or the adaptor will reply.
- **Names.** Owner (20 Dec): in an adaptor, a name that hides an
  interface it serves or a channel it calls is rejected.
- **Accepted as proposed.** Owner (20 Dec): core's rules for the cycles
  in which responses are delivered, how a request's entry is published,
  what a value sent gives what serves the channel, the cancelling of a
  removed client's requests, the cycle of a setting that a stub makes,
  what is offered or assigned to a channel that nothing calls, and the
  calls of a stop and of a reset. The record is on hgl_spec#481 and
  hgl_core#566.
- **`publish`.** Owner (20 Dec): "There is one more service type we did
  not discuss, that would be what I propose we call publish. This
  would be a service that takes a ticking input with no output." And:
  "No keys (if we need that we can accept a dict), but requestor id's
  would make sense. The implementation is similar to request reply and
  resolves the pending item we had for streaming request/reply. I.e.
  not required anymore, replaced with publish, where the impl will
  support requestor_id and the stream to publish. How the impl decides
  to combine the independent requestors is the impl's problem to
  resolve." An adaptor serves it, as it serves every service: "the pub
  is connected to an adaptor impl, this will receive the publish
  inputs as input and can connect the stream as it seems fit, so from
  an adaptor impl it may not connect it to a sink, it may be to a
  compute node or a connector or a sink." It has no queue and no
  back-pressure: "If there is a need for back-pressure this should be
  part of the service design, not a framework feature. The graph will
  only proceed one tick at a time, back pressure is an implementation
  issue (i.e. if we pass the inputs over to a connector)", and "if not
  there is no possibility to backup." This replaces the stream mode of
  13 Dec, which is not designed. Owner (20 Dec, on five points of the
  first text): it is declared `publish audit(event: Event)`, and a
  client writes `audit(event)` as a statement (SVC-51). Its parameter
  is of any temporal type, and the adaptor reads each tick as it is
  published (SVC-54). The adaptor reads `audit.event`, a
  `dict<requestor_id, Event>`, "as per other services": the member
  takes the parameter's name, and no fixed word (SVC-52). A client has
  an entry from its first valid value, and the entry leaves when the
  client goes away (SVC-55). What is published reaches the adaptor in
  the same cycle, or one cycle later through a feedback where an
  output of the same adaptor depends on it, as for a `subscribe` and a
  `request` (SVC-53). Core's CSVC-44 to CSVC-47 give the run's part.
  Of the temporal types only a `signal` is kept out: it is the value
  of no entry of a dictionary and has no delta (SVC-54). A
  `rolling_window` is published. Owner (20 Dec), on one that crosses a
  feedback: "The simplest way I can think of is replication, i.e. a
  feedback accepts the delta (the additions) and forwards them on to
  the source adaptor of the feedback, where it implements the window
  with the same settings (it will run one engine tick behind as per
  design), and we only need to enter the addition change (which is
  possible). The removals will be natural as per the standard
  implementation of the window protocol." (SVC-53, item 7; core's
  CSVC-5.) Owner (20 Dec), on what the far end has of the values a
  window held before it first crossed: "A feedback in hgraph uses the
  copy_input -> output logic to prepare itself, this would sample the
  state initially and then copy the deltas. This means that asked the
  delta it would say nothing (it the state did not tick), but asked
  the value it would hold [1.0, 2.0, 3.0], we need to follow the same
  behaviour whenever we hit these window sampled type issues. We
  can't show the "delta" as a value, we can mark the dependencies as
  ticked, but delta returns nothing when there is no actual "tick" on
  windows. This is a compromise, but the best solution I can think of
  unless anyone disagrees with the assessment." So the far window is
  given what the near one held, counts as modified and has no delta
  (TYPE-11). Owner (20 Dec), on giving each sampled value as having
  arrived one smallest step after it arrived at the near window, which
  keeps the far window one step behind in its exits and in
  `all_valid`: "yes that makes sense (the time-shift)".


## Rules this touches

- SOURCE-1 stays as it is: a `yield` source is not a channel.
- The services add nothing to TIME-8's list of injectables. The earlier idea of a `sender`
  injectable was dropped in favour of `channel`.
- TIME-6 and NATIVE-6 hold: the channel contract passes no handle to HGL.
- RUN-3 holds: the mode still comes from `run` or `eval`, and an
  implementation differs by what the application binds.
- NATIVE-7 holds: every binding is fixed at admission.
- Core owns outside-event delivery (SVC-19, SVC-20), `response<Req, Resp>`,
  `channel_status`, `burst` and `conflate`. The language owns the declarations,
  `bind`, and the timing rules.

## Not decided in the session

- The grammar, and the diagnostic codes of each rejection named here.
- The recording format of SVC-29 and its relation to core's `record` and
  `replay`.
- The contract for targets other than C++.
- The spelling by which an HGL adaptor that serves a `channel` reads what
  is sent on it.
