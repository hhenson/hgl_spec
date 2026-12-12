# Services and adaptors: design note

Status: design note, not specification. It records a design session with the
owner on 2026-12-12 and is input for drafting the chapters. Nothing here is
an agreed rule of the language until a chapter states it. Each item is
marked **Owner** (the owner decided it in the session) or **Architect** (put
forward in the session and not yet confirmed). Spellings are the ones used in
the session. Rule IDs are provisional.

The C++ in the last section is an illustration of the shape a target must
give. It is here because the session fixed it; a chapter would state the
contract and leave the symbols to the target.

## Scope

How a program reaches the world outside a run: shared streams and calls that
many graphs use (services), the code that provides them (adaptors), and the
one construct through which an outside event enters a cycle (a connection).

Not covered: networked distribution of services, authentication, retry and
deployment policy.

## Where this starts from

- Core's execution chapter has no rules yet for outside events in real time.
  The library holds no real-time adaptor until core has that contract
  (STD-10).
- A source is a `fn` with `yield` (SOURCE-1). It sets its own next time.
  Nothing lets another thread deliver a value.
- The injectables are a closed list (TIME-8). A resource handle is no state
  and no temporal value (TIME-6, NATIVE-6).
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
| `connect` | The connection to the outside: at most one input and one output | One, in an adaptor |
| `adaptor … serves …` | An HGL graph that implements `feed`, `subscribe` and `request` interfaces | |
| `native adaptor … serves …` | Target code that implements a `connect` | |
| `bind … [at "path"]` | Chooses an implementation; application files and tests only | |

```hgl
module market

export feed ticks() -> Tick
export subscribe quotes(key: str) -> f64
export request place(order: Order) -> response<Ack>

connect fix_link(send: Msg) -> Msg

export adaptor fix serves ticks, quotes, place {
    let link = fix_link(outbound(place.requests, quotes.keys))
    let msgs = burst(link)
    ticks = ticks_of(msgs)
    quotes = quotes_of(msgs, quotes.keys)
    place = acks_of(msgs, place.requests)
}

export native adaptor my_fix_link{host: str, port: i64} serves fix_link {}

adaptor sim_fix_link serves fix_link { /* HGL; for simulation */ }
```

```hgl
application desk.live
bind market::fix
bind market::my_fix_link{host: "fix.example", port: 9876}
bind market::fix at "venue.b"
bind market::my_fix_link{host: "fix-b.example", port: 9876} at "venue.b"
run strategy()
```

A client calls an interface as it calls a function:

```hgl
let last = ticks()
let px = quotes("ABC")
let ack = place{timeout: 5s}(order)
let px_b = quotes{path: "venue.b"}("ABC")
```

## Interfaces

- **SVC-1.** Owner: there is no adaptor kind apart from services. What hgraph
  calls an adaptor is an implementation of service interfaces.
- **SVC-2.** Owner: the keyword of a declaration names its kind: `feed`,
  `subscribe`, `request`, `connect`. Architect: each is a keyword only where
  a declaration begins.
- **SVC-3.** Owner: an interface's identity is nominal, `(module, name)`. A
  connection is named with a `path` option on the call,
  `quotes{path: "venue.b"}(key)`. Architect: `path` is a constant, so every
  connection is known when the run is admitted; a call with no `path` names
  the interface's default connection.
- **SVC-4.** Owner: a `feed` has no input and one output that every caller
  reads.
- **SVC-5.** Owner: a `subscribe` gives a stream for each key. Callers with
  equal keys share it. It is also the form for a stream made for one user:
  the key is that user's request value.
- **SVC-6.** Owner: a `request` is a true request and reply. Each tick of the
  argument is one request and has exactly one response. Its parameter is the
  plain request type; there is no `request<T>` marker.
- **SVC-7.** Owner: a `request` returns `response<R>`. It holds the request
  that was sent and the outcome. Architect: it reads as `result<R, error>`
  with a `.request` property; a time-out, a rejection and a lost connection
  are `Err`; user code holds no correlation id; the time-out is an option of
  the call; the run, not the adaptor, enforces it, so that every request has
  one response.
- **SVC-8.** Owner: where several responses for one call site arrive in a
  cycle, they are delivered one in each cycle in arrival order, with an
  option to take them as a list.

## Adaptors

- **SVC-9.** Owner: an implementation sees its clients batched.

  | Kind | Reads | Assigns |
  | --- | --- | --- |
  | `feed` | Nothing | The output |
  | `subscribe` | `set<K>`, the keys in use | `dict<K, V>` |
  | `request` | The outstanding requests, by request id | The responses, by request id |

  An outstanding request leaves once it is answered or times out; the adaptor
  learns of a time-out as that removal.
- **SVC-10.** Owner: one implementation may serve several interfaces, so an
  implementation is a declared unit, `adaptor name{options} serves a, b, c`,
  whose body is one graph. It reads each served interface's input by the
  interface's name and assigns each one's output.
- **SVC-11.** Owner: an implementation is chosen only by `bind`, in an
  application file or in a test. `bind adaptor{options}` binds every
  interface it serves. `bind adaptor{options} at "path"` binds them on a
  named connection. Architect: an interface that is called and not bound, and
  two adaptors serving one interface on one path, each fail admission.
- **SVC-12.** Owner: an adaptor bound at a path uses the `connect` bound at
  that path, unless its call names another.

## Connections

- **SVC-13.** Owner: a `connect` is the only way an outside event enters a
  run. It stands only in an adaptor's body and is called once there. A client
  never holds a connection; it goes through an adaptor's `feed`, `subscribe`
  or `request`.
- **SVC-14.** Owner: a `connect` has at most one input and at most one
  output. The adaptor chooses how to carry several kinds of message, by an
  enum or a struct.
- **SVC-15.** Owner: a `connect` declares a signature and nothing of how it
  is received or provided. Options of the transport (a host, a port) belong
  to the native adaptor that serves it.
- **SVC-16.** Owner: the adaptor chooses how arrivals are received, where it
  uses the connection.

  | Use | Delivery | Type |
  | --- | --- | --- |
  | `fix_link(x)` | Tick by tick, each at least one engine cycle after the last | `Msg` |
  | `burst(fix_link(x))` | All that is pending, once in a cycle, in arrival order | `list<Msg>` |
  | `conflate(fix_link(x))` | The most recent arrival when the cycle runs | `Msg` |

  The native adaptor does nothing for these: the run applies them to the
  connection's pending arrivals. Architect: `burst` and `conflate` take a
  connection and nothing else, since a stream inside a graph has one tick in
  a cycle already.
- **SVC-17.** Owner: a connection reports its status, as a core enum that the
  connector emits. It includes started and stopped. Architect: the members
  are `starting`, `up`, `down`, `stopped`; the run sets the first and last
  around start and stop, and the native adaptor sets `up` and `down`; the
  reason for `down` is an `error` beside it, as an enum member carries no
  payload; the adaptor reads it as `link.status`; outbound overflow is
  reported there; the run fails outstanding requests with `Err` on `down`.
- **SVC-18.** Owner: enqueueing an outbound value says nothing of its
  delivery. Where a protocol has a delivery receipt, the native adaptor sends
  it back on the output and the adaptor's graph acts on it.
- **SVC-19.** Architect: an arrival runs in a cycle whose time is the host
  clock's, no earlier than one step after the previous cycle and no later
  than the next scheduled time. Order is kept within a connection.
  Evaluation is on one thread.
- **SVC-20.** Architect: a bound on pending arrivals is an option of the
  native adaptor. At the bound, an offer is refused or waits, as the caller
  of the connector chooses.

## Timing

- **SVC-21.** Owner: the tick count is the lowest that can be supported, and
  it is decided by the adaptor's graph, not by a call site.
- **SVC-22.** Owner: what an adaptor publishes reaches its clients in the
  same cycle. A `feed`, and a stream that comes from a `connect`, add no
  tick.
- **SVC-23.** Owner: what a client sends reaches the adaptor in the same
  cycle where that closes no cycle in the graph. Where an adaptor's output
  depends on its input in the graph, the input is one cycle later.
- **SVC-24.** Owner: a `request` whose reply is produced in the graph is
  always two ticks, one on the request and one on the response. This is fixed
  so that it is the same for every client and no cycle between graphs can
  form. A `request` that goes out through a `connect` and whose reply comes
  back through it adds no tick: the reply arrives when the outside answers.
- **SVC-25.** Architect: the output of a `connect` never depends on its input
  in the same cycle, whether a native adaptor or an HGL adaptor serves it. An
  adaptor then has the same tick counts with its connection stubbed as it has
  live.
- **SVC-26.** Architect: the compiler reports the tick count of each bound
  interface.

## Simulation and tests

- **SVC-27.** Owner: an adaptor with no `connect` is ordinary HGL and needs
  nothing more to run in simulation.
- **SVC-28.** Owner: a `connect` is stubbed by binding an HGL adaptor that
  serves it. The adaptor that uses the connection runs unchanged. A test
  binds stubs the same way. Architect: a `connect` with no binding in a
  simulation fails admission.
- **SVC-29.** Owner: a coarse wrapper that records and replays what crosses
  an interface is supported for `feed` and `subscribe`. It does not suit
  `request`, whose recorded replies match only the requests that were
  recorded.

## What a target provides for a native adaptor

- **SVC-30.** Owner: `native adaptor name{options} serves a_connect {}`
  declares the implementation. The compiler derives a typed interface from
  the `connect` signature, and the target code implements it.
- **SVC-31.** Owner: the implementation has the options as fields, a start, a
  stop, and one entry for the input. It is given a way to send a value of the
  output type into the run. Architect: start, stop and the input entry run on
  the evaluation thread and must not block; sending and setting the status
  may be called from any thread; after stop they do nothing; a failed start
  fails the run's start phase; a socket or a session is never an HGL value.

Illustration, C++:

```cpp
// from: connect fix_link(send: Msg) -> Msg
struct FixLinkConnector {
    bool try_send(Msg value);        // any thread; false at the pending bound
    void send_blocking(Msg value);   // any thread; waits for room
    void set_status(Status status);  // up, or down with an error
};

struct MyFixLink : FixLinkConnector {
    std::string host;                // options, set before start()
    int64_t port;

    void start();
    void stop();
    void on_input(const Msg& value);
};
```

## Rules this touches

- SOURCE-1 stays as it is: a `yield` source is not a connection.
- TIME-8's list of injectables does not grow. The earlier idea of a `sender`
  injectable was dropped in favour of `connect`.
- TIME-6 and NATIVE-6 hold: handles stay in target code.
- RUN-3 holds: the mode still comes from `run` or `eval`, and an
  implementation differs by what the application binds.
- NATIVE-7 holds: every binding is fixed at admission.
- Core owns outside-event delivery (SVC-19, SVC-20), `response<R>`, the
  status enum, `burst` and `conflate`. The language owns the declarations,
  `bind`, and the timing rules.

## Not decided in the session

- The option of SVC-8 for taking responses as a list: its name.
- What a `response<R>` gives beside the outcome and the request.
- Whether `at "path"` and `{path: …}` accept any constant expression or a
  literal alone.
- How a generic interface and a generic adaptor resolve together.
- How a client inside a `map` or `switch` child joins and leaves.
- The grammar, and the diagnostic codes of each rejection named here.
- The status enum's name and its members' names.
- Whether a test's `bind` stands in the test or in its file.
- The recording format of SVC-29 and its relation to core's `record` and
  `replay`.
- The contract for targets other than C++.
