# Generics and operators

Status: agreed generic, pack, and nominal-operator baseline. Detailed core
operation domains belong to core and retain their own decision status.
GEN-17, a function's parameters read as a named pack, is agreed, and so
are the `any` of GEN-10, its binding through the alternatives of a
membership included, GEN-3's `strip_null`, and the law predicates of
GEN-18. GEN-34 and GEN-35, of a membership that gives alternatives for
a parameter's type, and GEN-36, what `!=` is in a `requires`, are
proposed.
GEN-22 and GEN-23, the codes of four rejections of GEN-6, are proposed.
GEN-24, the code of two rejections of GEN-16 and one of GEN-10, and
GEN-25, that a modifier stands nowhere else in a constraint call, are
proposed. GEN-28, the code of a rejection of GEN-10, and GEN-29 to
GEN-32, of an expansion among type arguments, are proposed.
GEN-19, which
reads are calls of `getitem_` and `getattr_`, is agreed. GEN-20, what an
assignment into a place binds, is agreed. GEN-26, the name, kind and
values of its list option, and GEN-27, the parameter names of
`setitem_` and `setattr_` in an illustration of GEN-20 or GEN-21, are
proposed. GEN-21, the same identities in composition, is agreed.
GEN-33, the code of the rejection of a constant index outside a
fixed-size list, read or assigned, is proposed. GEN-37, the code of the
rejection of a candidate of `getattr_` or `setattr_` declared outside
core's mandatory module for a struct, an `error`, a native type, a
type with date or clock properties (TYPE-2) or `bytes` (TYPE-24), is
proposed.
GEN-39, how a `dispatch` chooses while the program runs, GEN-41, that the
nearer of two parents goes first at an operator too, and GEN-42, the codes
of GEN-39, are agreed. So is GEN-40, how a `mesh` chooses for a key.
GEN-43, that a program defines a comparison with `compare_` alone, and
GEN-44, that a candidate of it can state that its type has no order, are
agreed. GEN-45, how that is written, GEN-46, the codes of the three,
GEN-47, what a repeat of the order test gives, and GEN-48, that a less
specific candidate says nothing of a type's order, are proposed.
GEN-49, which types of a signature let a project declare a candidate, and
GEN-50, the code of the rejection of one that it may not, are proposed.
GEN-51, that a candidate of `getattr_` or `setattr_` for a delta rejects
where it is declared, is proposed.
GEN-52, that a candidate declared `final` admits no more refined one from
outside, is agreed. GEN-53, the rest of its syntax, GEN-54, which
of two candidates rejects, GEN-55, when two overlap, GEN-56, the code, and
GEN-57, that a call which a `final` candidate holds stays its own, are
proposed.
GEN-58, what a call reports where the failure type of its operands rules
out more than one candidate, or more than one choice of one, is proposed.
GEN-59, `R has S`, a struct that has the fields of another, is agreed.
[Meshes](meshes.md) has the other rules of a mesh.
GEN-38, the code of the rejection of a candidate of `getitem_` or
`setitem_` declared outside core's mandatory module for a list, a
dictionary, a tuple, a `str`, a `bytes` or a window, or of `slice` for
one of these but a dictionary, is proposed. Each
is the code for the `T?` or the `result` of its own types too (GEN-19e).

## Terms

Each term means what the rule named beside it defines. An entry is a
short reading of that rule and adds none. A rule links a term where it
first uses it.

| Term | Reading | Rule |
| --- | --- | --- |
| Operator | A name that declares the parameters and the result its candidates share. It has no body: a call of it selects a candidate | GEN-4, GEN-6 |
| Candidate | An `impl fn` or an `impl const fn`: one implementation of an operator, for the parameter types it writes. Of a dispatch, an `impl fn` for the structs that it writes | GEN-4, GEN-39 |
| Final | Of a candidate: no other library or project may declare one that takes a call which it accepts | GEN-52 |
| Dispatch | A name that declares a signature and may have a body, its default block. A call of it runs the candidate, or the block, that the struct of its selector takes, and changes to another as that struct changes | GEN-39 |
| Selector | The first parameter of a dispatch, whose type is the `atomic` of an abstract struct | GEN-39 |
| Value candidate | An `impl const fn`. It computes with ordinary values, as a value function, a `const fn`, does | GEN-4, FN-1 |
| Temporal candidate | An `impl fn`: a graph or a node, as a temporal `fn` is | GEN-4, FN-2 |
| Composition | The body of a graph, and the call an `eval` or a `run` takes: a test's target call, and the entry call of an application's run statement. A call there wires connections, and reads no current value of one | FN-2, FN-3, TST-3, UNIT-14 |
| Connection | In composition, a temporal parameter, or the result of a temporal or lifted call | FN-3 |
| Value code | A test's statements outside the call an `eval` or a `run` takes, and an application's statements, the arguments of its run statement's call among them but not that call itself, which is composition | TST-3, UNIT-14 |
| Lifted | Of a value function or a value candidate called in composition with a temporal argument: it becomes a node, and its temporal arguments the node's inputs | FN-6 |
| Admit | A candidate admits a call where it passes A1 to A6 | GEN-5 |
| Outrank | At a rank step, R1 to R8, the candidate the step prefers outranks the other, which is discarded, but in a circle at R6 (GEN-41) | GEN-5 |
| Requested output | The result type a call asks for, where it asks for one: what the generic arguments it writes say of the result, `parsed<i64>("a")`, then what its place expects of it. For an operator given as a function, the function type's result | GEN-2, GEN-8, FN-17 |
| Option | What a call gives by name beyond the operator's parameters: a generic value parameter, which can select among candidates, or a parameter a candidate declares of its own, in its braces or in its parentheses. The call writes it in braces after the callee or after a symbol, `opt{fast: true}(1)`, `a /{zero: .ieee} b`, or, but for one declared in braces, as a named argument, `ratio(a, b, zero: .error)`. A named operator requirement writes one in its braces alone | GEN-6, GEN-8, GEN-16, FN-18, EXPR-10, EXPR-14 |
| Condition | A `requires` clause, or a term of one: an operator's, a candidate's, a function's or a struct's | GEN-3 |
| Widened | Of an argument taken as a wider type than its own: a T as `T?`, a delta as the delta of the nullable, a tuple of its positions' deltas as the tuple's delta, a struct as one it inherits from, any value as `any` | TYPE-14, TYPE-16, TYPE-3, TYPE-8 |
| Read | Of an ordinary `T?` given where a T is expected, an ordinary `result<T, error>` given where a `T?` is, or an ordinary `result<T, E>` given where a T is and ERR-5 lets its failure be raised: in a value function that gives a `result<U, F>`, where E is F, and elsewhere where E is `error`. Its value is taken. A null fails the read; a failure is raised or, as a `T?`, is null. R1 counts with the reads a connection of `result<T, error>` or `result<T?, error>` given as a `T?`, though no payload is read where the graph is built | ERR-12, ERR-15, ERR-5 |
| Whole | Of a `T?` or a `result<T, E>` operand, E any type: given as it is, and not read | ERR-12, ERR-15 |
| Integer literal | `1`: an `i64`, or an `f64` where its place expects one. Taking it as an `f64` is no widening: that word is for the five widenings above | EXPR-5 |
| Inline sequence literal | Brackets written where the value is used, `[8, 13]`: a list, whatever the place expects | EXPR-9 |
| Generic parameter | A name a declaration writes in `<...>`: a type parameter; a value parameter, `const N: i64`, which is a constant; or a type pack, `...Ts` | GEN-1, GEN-13 |
| Generic argument | What a generic parameter is in a call or an application: written after the name, `count<i64>(3)`; given by name, as an option is, `div_(a, b, zero: .error)`; resolved from the place and the arguments; bound by a `requires`; or the default of a value parameter the call leaves out | GEN-2, GEN-3, GEN-8 |
| Instance | A generic declaration with the generic arguments a call gives it: `less(1, 2)` makes the instance of `less` whose `T` is `i64` | GEN-7, GEN-13 |
| Membership | A term of a `requires` written with `in`: what stands on its left is one of what its right lists or names. The right lists types, `T in {i64, f64}`, or values, `M in {.fast, .slow}`, or names a category, `T in struct`. The left is a parameter, the type of a value parameter, `type(N)`, or another type or constant the `requires` may write | GEN-3, GEN-10, GEN-13 |
| Constraint predicate | A term of a `requires` written as a call that tests what is known where the program is compiled, as `associative(f)` tests a law of the function given. One may also be the default of a generic value parameter of type `bool`, `<const associative: bool = associative(f)>` | GEN-16, GEN-18 |
| Named operator requirement | A term of a `requires` that names an operator and types, with a result, `kind_of(U) -> i64`, or without: one most-specific candidate of the operator takes those types, of the candidates that the declaration could call. It may name options in braces, `add_{invalid: .identity}(T, T) -> T`. The types and the result are taken as written, with no `T?` and no `result` read, but that a value candidate takes an `atomic<X>` as its X where a value call is asked for. An argument may state `var` or `const`, `iadd_(var T, T)`, and the candidate then marks it so | GEN-16 |
| Pass | One turn of a loop that is unrolled, a statement or a loop form: its body, or its expression, is taken once for each key, field, element or number the loop is over | CTRL-7, CTRL-12, CTRL-15, CTRL-16, EXPR-17, FN-19 |
| Expansion | `...Ts` written among type arguments, `Pair<...Ts>`: it stands for as many arguments as the pack holds | GEN-10 |
| Configuration parameter | A parameter a declaration writes in braces between its name and its parameters, `rounded{places: i64 = 2}(value: f64)`. A call gives it only by name and only in braces, after the callee, `rounded{places: 3}(x)`, or after a symbol; it may leave out one that has a default | FN-18, EXPR-10 |
| Parameter pack | A parameter that captures the arguments the fixed parameters leave. A positional pack captures those given by position, all of one type, `values: ...i64`, or each of its own, `items: ...Ts`. A named pack captures those given by name, `named: ...{Fields}`, or those a call of a function parameter takes, `args: ...{As for f}`. A pack follows the fixed parameters and has no default and no `const`. A cardinality bounds how many it takes: `{n}` exactly n, `{n:*}` n or more, `{n:m}` from n to m. With none it takes any number, none included | FN-8, GEN-10 |

## Grammar

```ebnf
generic_parameters = "<", generic_parameter, { ",", generic_parameter }, [ "," ], ">" ;
generic_parameter = IDENTIFIER | "...", IDENTIFIER, [ cardinality ]
                  | "const", IDENTIFIER, ":", value_type, [ "=", const_expression ] ;
cardinality = "{", INTEGER_LITERAL, [ ":", ( INTEGER_LITERAL | "*" ) ], "}" ;
generic_arguments = "<", generic_argument, { ",", generic_argument }, [ "," ], ">" ;
generic_argument = type, [ key_parts ] | key_holder, [ "?" ], [ key_parts ]
                 | const_expression | type_expansion ;
type_expansion = "...", type ;
requires_clause = "requires", constraint_expression ;
constraint_expression = constraint_or ;
constraint_or = constraint_and, { "||", constraint_and } ;
constraint_and = constraint_term, { "&&", constraint_term } ;
constraint_term = "!", constraint_term | "(", constraint_expression, ")"
                | constraint_relation | constraint_call | IDENTIFIER
                | ( "each" | "any" ), IDENTIFIER, "in", constraint_operand,
                  "{", constraint_expression, "}" ;
constraint_relation = constraint_operand, ( "==" | "!=" | "in" | "is" ), constraint_operand
                    | constraint_operand, "has", required_fields ;
required_fields = type | "struct", "{", [ required_field, { ",", required_field }, [ "," ] ], "}" ;
required_field = member_name, ":", type ;
constraint_operand = type | additive_expr | constraint_set | type_category ;
type_category = "struct" | "abstract", "struct" | "enum" ;
constraint_set = "{", constraint_operand, { ",", constraint_operand }, [ "," ], "}" ;
constraint_call = ( IDENTIFIER | qualified_name ), [ constraint_options ], "(",
                  [ constraint_argument, { ",", constraint_argument } ], ")",
                  [ "->", type ] ;
constraint_options = "{", constraint_option, { ",", constraint_option }, [ "," ], "}" ;
constraint_option = member_name, ":", ( type | additive_expr ) ;
constraint_argument = [ "var" | "const" ], constraint_operand ;
operator_decl = [ "export" ], "operator", callable_name, [ generic_parameters ],
                [ configuration_parameters ], function_signature,
                [ requires_clause ], { operator_properties } ;
dispatch_decl = [ "export" ], "dispatch", callable_name, [ generic_parameters ],
                [ configuration_parameters ], function_signature,
                [ requires_clause ], [ function_body ] ;
operator_properties = "properties", "<", value_type, { ",", value_type }, ">",
                      "{", operator_property, { ",", operator_property }, [ "," ], "}" ;
operator_property = "associative" | "commutative" | "identity", "=", const_expression ;
instantiate_decl = "instantiate", instantiation, { ",", instantiation }, [ "," ] ;
instantiation = callable_name, "<", materialization_argument,
                { ",", materialization_argument }, [ "," ], ">" ;
materialization_argument = type, [ key_parts ] | key_holder, [ "?" ], [ key_parts ]
                         | const_expression | "_" ;
```

Constraint semantic forms disambiguate type equality, constant equality, and
operator signatures. This is a restricted compile-time language.
Unparenthesized relations and Boolean connectives belong to the constraint
expression; group a constant expression that uses them as operand data.
A `{` after a name in a `requires` opens `constraint_options` only where a
`(` directly follows its `}` (LEX-27), as in `eq_{abs: f64}(T, T)`. One
after the `struct` of a `has` opens the fields of `required_fields`
(GEN-59), and after any other `struct` that is no category (GEN-3a) the
body of a struct type without a name (TYPE-27). Any
other opens what follows the `requires`: the body, in
`requires stable { return 1 }`.

## Rules

- **GEN-1.** A [generic parameter](#terms) is one name through the whole
  declaration that writes it. Every use of the name there stands for the
  same thing, and what that may be is what all of its uses admit
  together.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.generic_scope

  const fn same<T>(a: T, b: T) -> T => a

  const fn either<A, B>(a: A, b: B) -> A => a

  const fn second<T, const N: i64>(xs: list<T, N>, ys: list<T, N>) -> list<T, N> => ys

  const fn widest<T>(a: T, b: T) -> T requires T in {i64, f64} {
      var best: T = a
      if b > best {
          best = b
      }
      return best
  }

  const fn mixed() -> i64 {
      # expect-error(type, "type.mismatch")
      return same(1, "a")
  }

  const fn sized(xs: list<i64, 2>, ys: list<i64, 3>) -> i64 {
      # expect-error(type, "type.mismatch")
      return second(xs, ys)[0]
  }

  test scope {
      assert same(1, 2) == 1
      assert either(1, "a") == 1
      assert widest(2, 5) == 5
      assert widest(2.0, 5) == 5.0
  }
  ```

  The `T` of `widest` is one name in its parameters, its result, its
  `requires` and its body. `same(1, 2)` binds `T` as `i64`, and
  `same(1, "a")` rejects: `T` is `i64`, and `"a"` does not fit it.
  `widest(2.0, 5)` binds `T` as `f64`, and takes `5` as an `f64`.
  `either(1, "a")` binds `A` as `i64` and `B` as `str`, each on its own.
  `second` takes two lists of one size `N`, so sizes 2 and 3 reject. The
  `T` of `same` and the `T` of `second` are two parameters.

  1. Generic scope covers the whole declaration.
  2. Repeated parameters require equivalent types or one constant
     (UNIT-13).
  3. Differently named variables are independent.
  4. The table names the sub-rules for what the occurrences of one
     parameter ask of it, and for what follows where they do not agree.

  | Case | Rejects with | Sub-rule |
  | --- | --- | --- |
  | What each place a type parameter stands in asks of it | `type.not_ordinary`, `signal.position`, `endpoint.position`, `ref.position`, `delta.unsupported_shape`; the code FRAME-13 proposes: `frame.row_type` | GEN-1a |
  | A type parameter that is only a result, and may be none | `type.mismatch` | GEN-1b |
  | What decides a parameter, and a use that does not fit it | `type.mismatch`, `operator.no_candidate` | GEN-1c |

  GEN-1a. **What each place asks.** A type parameter may stand in places
  of several kinds, and each kind asks something of the type. A type
  bound to it, by a call or by an application, must satisfy every one of
  them.

  1. Occurrence requirements intersect.
  2. The table says what each kind of occurrence asks.

  | Occurrence | Asks | Rejects with |
  | --- | --- | --- |
  | An ordinary position: one where FN-1, TYPE-9, TYPE-11, TYPE-13, TYPE-14 or GEN-13 asks an ordinary value type, in a value function and in a temporal declaration or a struct alike | An ordinary value type (TYPE-12) | `type.not_ordinary` |
  | A temporal position | Admits the temporal shapes, each where its rule places it (TYPE-9 to TYPE-12). A `signal` is the whole type of a temporal parameter or of its positional [pack](#terms), and stands nowhere else (GEN-7, I11). A `ref` mark rejects on a `signal` parameter, and on a parameter or a result whose own type is a window (FN-16) | `signal.position`, `ref.position` |
  | Delta formation, `delta<T>` | Its own admitted domain (TYPE-16) | `delta.unsupported_shape` |
  | The row of a table, `frame<T>` or `frame<...Ts>` | A well-formed type that may be a row (FRAME-2); an ill-formed `Row` rejects with its own code first (FRAME-13) | `delta.unsupported_shape`, `signal.position`, `endpoint.position`, `type.not_ordinary`, or the ill-formed type's own code; else the code FRAME-13 proposes: `frame.row_type` |

  3. An alternative of a [membership](#terms) that is no type with the
     types bound does not hold, and asks nothing of a parameter. A
     `result` holds an ordinary value (TYPE-13): with T a window,
     `O in {T, result<T, error>}` lets O be T alone.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.generic_occurrences

  struct Quote { bid: f64 }

  fn passed<T>(x: T) -> T => x

  const fn kept<T>(x: T) -> T => x

  const fn published<T>(change: delta<T>) -> delta<T> => change

  fn whole(quote: atomic<Quote>) -> atomic<Quote> => passed(quote)

  fn window(prices: rolling_window<f64, 5>) -> rolling_window<f64, 5> => passed(prices)

  const fn keyed(change: delta<dict<str, f64>>) -> delta<dict<str, f64>> => published(change)

  fn rejected(prices: rolling_window<f64, 5>) -> rolling_window<f64, 5> {
      # expect-error(type, "type.not_ordinary")
      return kept(prices)
  }

  test occurrences {
      assert eval whole(quote: [Quote(bid: 1.0)]) == [Quote(bid: 1.0)]
  }
  ```

  The `T` of `passed` stands in temporal positions alone, a parameter
  and a result, and is an `atomic<Quote>` in `whole` and a
  `rolling_window<f64, 5>` in `window`.
  The `T` of `kept` stands in the ordinary positions of a value
  function: the result `rejected` declares makes it a window, which is
  no ordinary value type. The `T` of `published` is a `dict<str, f64>`,
  which has a delta.

  GEN-1b. **A result that may be none.** A function may give no result.
  A type parameter that stands only for a result can follow it: given a
  function that gives none, the parameter is bound to none, and a
  declaration whose result it is gives none as well.

  1. A result position also admits none: a type parameter whose every
     occurrence in the signature is a result written as the parameter
     alone admits no result. That result is the declaration's own,
     `-> R`, or a function type's, `fn(i64) -> R`.
  2. An occurrence anywhere else needs a type: a parameter's type, a
     function type's parameter among them; an argument of another type,
     `-> list<R, N>` or `dict<K, R>`; or a `requires`. Where it needs a
     type, a function that gives none does not fit (`type.mismatch`,
     FN-17).
  3. A function given that gives none binds such a parameter to none
     (FN-17).
  4. The declaration then gives no result where its result is that
     parameter, and its call is a statement.
  5. That [instance](#terms)'s body is judged as GEN-7's I4 says.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.generic_result_none

  fn record(value: i64) {
  }

  fn plus_one(value: i64) -> i64 => value + 1

  fn through<R>(f: fn(i64) -> R, a: i64) -> R => f(a)

  fn listed<R>(f: fn(i64) -> R, a: i64) -> list<R, 1> => [f(a)]

  fn counted(count: i64) -> i64 => through(plus_one, count)

  fn recorded(count: i64) {
      through(record, count)
  }

  fn rejected(count: i64) {
      # expect-error(type, "type.mismatch")
      listed(record, count)
  }

  test result_none {
      assert eval counted(count: [1]) == [2]
  }
  ```

  `R` of `through` is a result and nothing else. `through(plus_one, count)`
  binds it as `i64`. `through(record, count)` binds it to none: the call
  gives no result and is a statement. `R` of `listed` also stands inside
  `list<R, 1>` and needs a type, so `record` does not fit.

  GEN-1c. **What decides a parameter, and a use that does not fit.** One
  use of a parameter decides what it is, and every other use is held to
  that.

  1. What decides a parameter is GEN-2's. Among these sources, the
     first that says what it is decides it: the
     [generic arguments](#terms) a call or a struct's constructor
     writes, a constructor all of them or none (GEN-8); the type the
     place expects, of a call's result or, where it is the same struct,
     of a constructor; then a call's arguments in declared order, or a
     constructor's fields. What a `requires` binds and a default are as
     GEN-2 has them.
  2. One later argument or field changes what an earlier one decided: an
     abstract struct that the type decided inherits from
     [widens](#terms) the parameter to it. What the call writes, or
     its place expects, is not widened (GEN-2). And where a type without
     the parts of a key has decided it, a later set or dictionary adds
     them (GEN-2b, condition 8).
  3. Every other use is checked against what is so decided, as a value
     is against its place (EXPR-5): a literal takes the type, an
     ordinary `T?` or `result` is [read](#terms) for it, and a
     connection fits as ERR-15's table has it (ERR-12, ERR-15).
  4. For a function or a struct, a use that does not fit rejects
     (`type.mismatch`).
  5. For an [operator](#terms), a [candidate](#terms) that an argument
     does not fit is not admitted, and the call rejects as GEN-5 has it
     where none is left
     (`operator.no_candidate`).

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.generic_decided

  abstract struct Shape {
      name: str
  }

  struct Round : Shape {
      radius: f64
  }

  struct Pair<T> {
      left: T
      right: T
  }

  const fn same<T>(a: T, b: T) -> T => a

  operator joined<T>(a: T, b: T) -> T

  impl const fn joined(a: i64, b: i64) -> i64 => a + b

  const fn named(round: Round, shape: Shape) -> str => same(round, shape).name

  const fn narrowed(round: Round, shape: Shape) -> str {
      # expect-error(type, "type.mismatch")
      return same<Round>(round, shape).name
  }

  const fn paired() -> f64 {
      # expect-error(type, "type.mismatch")
      return Pair(left: 1.0, right: "a").left
  }

  const fn mixed() -> i64 {
      # expect-error(operator, "operator.no_candidate")
      return joined(1, "a")
  }

  test decided {
      assert same<f64>(1, 2) == 1.0
      let wide: f64 = same(1, 2)
      assert wide == 1.0
      assert same(1, 2) == 1
      assert Pair(left: 1.0, right: 2).right == 2.0
  }
  ```

  `same<f64>(1, 2)` is decided by what it writes, `wide` by the type its
  place expects, and `same(1, 2)` by its first argument: an `i64`. In
  `named`, `round` decides `T` as `Round` and `shape` widens it to
  `Shape`. `narrowed` writes `Round`, which is not widened, so `shape`
  does not fit. `Pair`'s first field decides `T` as `f64`: `2` is taken
  as one, and `"a"` does not fit. `joined(1, "a")` leaves no candidate.
- **GEN-2.** A call or a struct application seldom writes all of its
  [generic arguments](#terms): the rest are resolved from what stands
  around it. This rule says where each
  [generic parameter](#terms) is looked for, in what order, and when a
  default is taken.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.generic_resolution

  struct Box<T> { value: T }

  const fn same<T>(left: T, right: T) -> T => left

  const fn repeat<T>(n: i64) -> list<T> => []

  const fn keep<const size: i64 = 3>(values: list<f64>) -> i64 => size

  const fn unresolved() -> i64 {
      # expect-error(type, "generic.unresolved")
      let names = repeat(3)
      return 1
  }

  test resolution {
      assert same(1, 2) == 1
      let real: f64 = same(1, 2)
      assert real == 1.0
      assert same<f64>(1, 2) == 1.0
      assert Box(value: 7).value == 7
      let names: list<str> = repeat(3)
      assert names == []
      let xs: list<f64> = [1.0]
      assert keep(xs) == 3
  }
  ```

  `same(1, 2)` resolves `T` from its arguments, as `i64`; `real` from
  the type its place expects; `same<f64>(1, 2)` from what it writes.
  `Box(value: 7)` is a `Box<i64>`, from its field. No argument of
  `repeat(3)` says what `T` is: the place of `names` does, a
  `list<str>`, and where nothing does the call rejects. `keep(xs)`
  takes the default of `size`.

  1. Resolve every needed generic from actual inputs,
     [requested output](#terms), or solvable equality.
  2. A call that leaves a generic parameter unresolved rejects, as GEN-8
     has it (`generic.unresolved`).
  3. A type pack is a sequence, not a singular source type (GEN-10).
  4. The table names the sub-rules.

  | Case | Rejects with | Sub-rule |
  | --- | --- | --- |
  | A struct's application: every argument or none | `generic.argument_count` | GEN-2a |
  | A call: what decides a parameter, and in what order | `type.mismatch`, `sequence.context_type`; of an [operator](#terms), `operator.no_candidate` | GEN-2b |
  | A result that is a type parameter, in a nullable place | `generic.unresolved` | GEN-2c |
  | The default of a generic value parameter | `requires.unmet`, `generic.unresolved`, `generic.argument_constant`, `constant.failure`; of an operator, `operator.no_candidate` | GEN-2d |
  | A struct's constructor that writes no arguments | `type.mismatch` | GEN-2e |

  GEN-2a. **A struct's generic arguments.** An application of a generic
  struct writes every argument or none. What it writes decides them. A
  type that writes none stands only where each parameter has a default,
  or where the struct's only parameter is a pack that admits none:
  `Row`, for `struct Row<...Ts>` (GEN-10). A constructor that writes
  none infers them (GEN-2e).

  1. A generic struct application supplies all arguments or infers them
     from constructor fields and expected type.
  2. Partial applications and `_` struct arguments are not admitted: an
     application that gives another number of arguments rejects
     (`generic.argument_count`, GEN-10). The number is checked before
     a default is taken: one that writes some arguments rejects though
     the parameter it leaves out has a default, a parent as any other.
  3. A type position, a parent included, has nothing to infer from and
     supplies them: `value: Box` rejects where `Box(value: 7)` infers
     (`generic.argument_count`).
  4. Where an application supplies none, a generic value parameter that
     nothing says anything of takes its default: for
     `struct Window<const size: i64 = 3>`, `value: Window` is a
     `Window<3>`.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.generic_struct_arguments

  struct Box<T> { value: T }

  struct Window<const size: i64 = 3> { values: list<f64, size> }

  struct Keyed<K, V> {
      key: K
      value: V
  }

  struct Holder {
      # expect-error(type, "generic.argument_count")
      value: Box
  }

  abstract struct Sized<T, const size: i64 = 3> {
      values: list<T, size>
  }

  # expect-error(type, "generic.argument_count")
  struct Short : Sized<i64> {
      name: str
  }

  struct Whole : Sized<i64, 3> {
      name: str
  }

  const fn total(window: Window) -> f64 => window.values[0] + window.values[2]

  const fn partial() -> f64 {
      # expect-error(type, "generic.argument_count")
      return Keyed<str>(key: "a", value: 1.0).value
  }

  test struct_arguments {
      assert Box(value: 7).value == 7
      let three: list<f64, 3> = [1.0, 2.0, 3.0]
      assert total(Window(values: three)) == 4.0
  }
  ```

  `Holder` writes `Box` in a type position, where nothing infers `T`.
  The `window` of `total` is a `Window<3>`. `Short` writes one of
  `Sized`'s two arguments, so the default of `size` is not taken, and
  `partial` writes one of `Keyed`'s two.

  GEN-2b. **A call's generic arguments.** A call looks for each generic
  parameter of its callee in three places, in a fixed order. The first that
  says what the parameter is decides it.

  Accepted illustration, complete module:

  ```hgl
  module examples.generic_call_places

  const fn same<T>(left: T, right: T) -> T => left

  test places {
      let written = same<f64>(1, 2)
      let placed: f64 = same(1, 2)
      let given = same(2.0, 1)
      assert written == 1.0
      assert placed == 1.0
      assert given == 2.0
  }
  ```

  `T` is an `f64` in each call: `written` writes it, the place of `placed`
  expects it, and the first argument of `given` says it. What is left, an
  integer literal, is then taken as an `f64`.

  1. **The order.** A call resolves a generic of its callee from, in this
     order:
     - What it writes after the name (GEN-8)
     - The type its place expects of the result
     - Its arguments in declared parameter order (GEN-12), whatever order they
       are written in
  2. **What follows** the first that says what a parameter is, is checked
     against that.
     - An [integer literal](#terms) is taken as an `f64` so decided (EXPR-5).
     - Another argument of another type rejects where it does not fit.
  3. **What fits** is EXPR-5's (GEN-1c): an ordinary `T?` or `result`
     [read](#terms) for a T, a connection that ERR-15's table admits, a T
     [widened](#terms) to a `T?` or to an abstract struct already decided. Of
     a list:
     - A parameter an argument decided as a list takes no list of another
       size. A `T` decided as a `list<i64>` takes no `list<i64, 1>`, and a `T`
       decided as a `list<i64, 1>` takes no `list<i64>`.
     - A declared `list<V>` parameter, and one the call writes or its place
       expects as a `list<V>`, takes a list of any size (TYPE-10):
       `same<list<i64>>(unsized, short)` is accepted.
  4. **Only a whole type decides.** Only an argument whose type is whole
     decides a parameter.
     - A `([], [1])` is not whole, and parts of two arguments do not combine:
       `same(([], [1]), ([2.5], []))` rejects at each `[]`
       (`sequence.context_type`, EXPR-9), and the writer types one.
     - For a parameter `change: delta<T>`, only a delta that is a
       [type of its own](types-and-values.md#terms) says what T is. A
       `delta<set<i64>>` decides `set<i64>`, and not itself, though it is its
       own delta too (TYPE-16b).
     - An argument of any other type, an `f64`, an `i64?`, a list or a struct,
       leaves that T open, since its type does not show whose delta it is: an
       `f64` is that of an `f64` and of a window of them (TYPE-16a). So for
       `moved<T>(change: delta<T>)` and an `f64` named `price`, `moved(price)`
       rejects at the argument (`type.mismatch`), and `moved<f64>(price)` is
       accepted.
     - Where another argument decides that T, or the type the place expects,
       the delta is checked against that. For
       `since<T>(change: delta<T>, last: T)`, `since(price, 1.0)` is accepted,
       and `since(price, true)` rejects at `price`.
  5. **What does not fit.** An argument that does not fit rejects a function's
     call (`type.mismatch`). At an operator's call, the [candidate](#terms) is
     not [admitted](#terms), and the call rejects where none is left
     (`operator.no_candidate`, GEN-5).
  6. **A later parent widens.** One later argument changes what an earlier
     argument decided: an abstract struct that the type decided inherits from
     widens the parameter to that struct. So the order of two such arguments
     does not matter.
     - This is of the generic parameter, whatever is written around it, and
       each argument is then checked against its parameter with the struct so
       decided.
     - `a: atomic<T>, b: atomic<T>` takes an `atomic<Round>` and an
       `atomic<Shape>` in either order, since an `atomic<Round>` fits
       `atomic<Shape>` (TYPE-3).
     - `a: list<T>, b: list<T>` takes a `list<Round>` and a `list<Shape>` in
       neither, since a `list<Round>` is no `list<Shape>`.
     - A bare `T` that an atomic decided is widened in the same way:
       `a: T, b: T` takes an `atomic<Round>` and an `atomic<Shape>` in either
       order, and `T` is `atomic<Shape>`.
  7. **What is not widened.** What the call writes, or its place expects, is
     not widened: `same<Round>(round, shape)` rejects at `shape`.
  8. **The parts of a key.** A type written without the parts of a key,
     `Option` or `tuple<str, Option>`, from an argument or from the type the
     place expects, leaves them open where the parameter does not stand there
     in a key (TYPE-25, condition 9).
     - That is asked at each position of the type: a set's element and a
       dictionary's key inside it stand in a key, so whether they have parts,
       and which, is decided. A `list<T>` that is expected as a
       `list<dict<Option with key {.id}, Option>>` decides the key of that
       dictionary and leaves the parts of its value open.
     - A set or a dictionary whose type has the parts then decides them, and
       one whose type has none decides that there are none (TYPE-25, condition
       7). So in `let listed: list<Option> = members(held)`, for a
       `members<T>` that takes a `set<T>` and gives a `list<T>`, T is the key
       of `held`.
     - Where nothing decides them, there are none.
     - What the call writes leaves nothing open: `members<Option>(held)`
       rejects.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.generic_call_order

  abstract struct Shape {
      name: str
  }

  struct Round : Shape {
      radius: f64
  }

  const fn same<T>(left: T, right: T) -> T => left

  const fn first_name(round: Round, shape: Shape) -> str => same(round, shape).name

  const fn second_name(round: Round, shape: Shape) -> str => same(shape, round).name

  const fn text_first() -> str {
      # expect-error(type, "type.mismatch")
      return same("a", 1)
  }

  const fn placed(count: i64) -> f64 {
      # expect-error(type, "type.mismatch")
      let real: f64 = same(1, count)
      return real
  }

  const fn narrowed(round: Round, shape: Shape) -> str {
      # expect-error(type, "type.mismatch")
      let exact: Round = same(round, shape)
      return exact.name
  }

  test call_order {
      assert same(right: 1, left: 2.0) == 2.0
      let real: f64 = same(1, 2)
      assert real == 1.0
      let round = Round(name: "a", radius: 1.0)
      assert first_name(round, round) == "a"
      assert second_name(round, round) == "a"
      let held: i64? = 4
      assert same(1, held) == 1
      assert same(held, 1) == 4
  }
  ```

  - In `same(right: 1, left: 2.0)`, `left`, declared first, decides `T` as
    `f64`, and `1` is taken as an `f64`.
  - The place of `real` decides `T` first: both literals are taken as `f64`,
    and in `placed` `count`, no literal, does not fit.
  - `same(round, shape)` and `same(shape, round)` make `T` a `Shape`;
    `narrowed`'s place expects a `Round`.
  - `same(1, held)` reads `held`, and `same(held, 1)` is an `i64?`.

  Accepted declaration fragments, bounded (condition 6):

  ```hgl
  abstract struct Shape {
      name: str
  }

  struct Round : Shape {
      radius: f64
  }

  fn both<T>(a: atomic<T>, b: atomic<T>) -> str {
      when valid(a, b) { return "both" }
  }

  fn child_first(round: atomic<Round>, shape: atomic<Shape>) -> str => both(round, shape)

  fn parent_first(round: atomic<Round>, shape: atomic<Shape>) -> str => both(shape, round)
  ```

  `T` is `Shape` in both graphs: `round` decides it as `Round` in the first,
  and `shape` widens it. With `a: T, b: T` in place of the two atomics, `T` is
  `atomic<Shape>` in both, and `both<atomic<Round>>(round, shape)` rejects at
  `shape` (`type.mismatch`, condition 7). For
  `const fn lists<T>(a: list<T>, b: list<T>) -> i64`, a `list<Round>` and a
  `list<Shape>` reject in either order (`type.mismatch`): `T` is `Shape`, and
  a `list<Round>` does not fit `list<Shape>`. Conformance planned.

  GEN-2c. **A result in a nullable place.** A place of type `U?` takes
  a `U` as well as a `U?`. So where a call's result is a type parameter
  alone, such a place does not decide the parameter: the arguments do,
  or a `requires`, or the call writes it.

  1. A nullable place `U?` does not by itself decide a result that is a
     type parameter and nothing more, and never makes the parameter a
     `result`. What the call writes, its arguments or a `requires`
     resolves it (GEN-11a), and the type so resolved is then checked
     against the place (GEN-2b, ERR-15). So with
     `fn echo<A>(x: A) -> A => x` and `r` a connection of
     `result<i64?, error>`, `echo(r)` makes `A` that result, which fits
     an `i64?` place.
  2. The arguments then decide it, in declared parameter order; where
     they say nothing of it, the call writes it (GEN-8). A `requires`
     that binds it, by an equality or a positive `any` (GEN-3, GEN-10),
     resolves it too; a call that none of these resolves rejects
     (`generic.unresolved`).
  3. What the call writes is taken whole: `same<i64?>(1, 2)` is an
     `i64?`.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.generic_nullable_place

  const fn same<T>(a: T, b: T) -> T => a

  const fn larger<T>(a: T, b: T) -> T
      requires T in {i64, f64} => if a < b { b } else { a }

  const fn required<T>(value: T?) -> T => value

  const fn fixed<T>() -> T requires T == i64 => 7

  const fn kept(a: i64, b: i64) -> i64? => same(a, b)

  const fn best(a: i64, b: i64) -> i64? => larger(a, b)

  const fn undecided() -> i64 {
      # expect-error(type, "generic.unresolved")
      let x: i64? = required(null)
      return 1
  }

  test nullable_place {
      assert kept(1, 2) == 1
      assert best(1, 2) == 2
      let whole = same<i64?>(1, 2)
      assert whole == 1
      let bound: i64? = fixed()
      assert bound == 7
  }
  ```

  In `kept` the arguments decide `T`, an `i64`, and the result fits the
  `i64?` place (TYPE-14). In `best` `T` is `i64` too, so its `requires`
  holds, as it would not of an `i64?`. `whole` is an `i64?`, as
  written. In `undecided` the place does not decide `T`, and `null`
  says nothing of it: `required<i64>(null)` writes it. The
  `requires` of `fixed` binds `T` for `bound`.

  GEN-2d. **Defaults.** A generic value parameter may declare a default, the
  last resort: it is taken only where nothing else resolved the parameter, and
  all defaults are taken together.

  Accepted illustration, complete module:

  ```hgl
  module examples.generic_default_last

  const fn padded<const size: i64 = 2, const pad: i64 = size>(value: i64) -> i64 => size + pad

  test default_last {
      assert padded(0) == 4
      assert padded(0, size: 5) == 10
      assert padded(0, pad: 1) == 3
  }
  ```

  `padded(0)` takes both defaults, `pad` being `size`: 2 and 2. Given
  `size: 5` it takes that of `pad` alone, which is 5, and given `pad: 1` that
  of `size` alone.

  1. **Who may have one.** A generic value parameter may have a default, a
     function's, a candidate's, a struct's, or an operator's.
     - The parameter takes it where a call or an application neither gives the
       parameter nor resolves it (GEN-8).
     - A struct's is taken only by an application that writes no arguments:
       GEN-2a checks the number of them before any default.
  2. **When it is taken.** Defaults are taken together and last of all.
     - Before them come what is written, the place, the arguments and what
       `requires` binds, by an equality or a positive `any` (GEN-3, GEN-10).
       Each parameter that these leave unresolved takes its default.
     - No `requires` binds an [option](#terms) of an operator's candidate that
       has a default: it tests that default (GEN-6f, condition 3).
  3. **A default that names parameters.** One that names another generic
     parameter, earlier or later, is of what that parameter takes.
     - A default that names its own parameter gives no value.
     - Neither do defaults that name one another round a ring, of two or of
       more, where every parameter of the ring is left to its default.
     - A call or an application that leaves them so rejects at the name of the
       callee or of the struct (`generic.unresolved`, GEN-8).
  4. **`requires` after the defaults.** `requires` may then bind another
     parameter from the defaults. Where it does not hold of them:
     - A function's call or a struct's application rejects (`requires.unmet`,
       GEN-3).
     - An operator's candidate is not admitted (GEN-5).
  5. So the order parameters are declared in never changes whether a call is
     admitted or what it resolves.
  6. A type parameter and a pack have none.
  7. **A default that names a generic parameter** may fail for one call and
     not for another. Where its evaluation fails, or gives no compile-time
     constant (LEX-12), and its value is required, the call or the application
     that takes it rejects at the name of the callee or of the struct
     (`generic.argument_constant`, GEN-8c).
     - **A function or a struct.** A call of a function and an application of
       a struct always require it, whatever the answer of a `requires` needs.
       Where the default fails or gives no such constant, that is the one
       report, though the `requires` would not hold either.
     - **An operator.** A call of an operator requires the value of a
       candidate's default where the answer of a `requires` needs it (GEN-15b,
       condition 2), where a type that the call is fitted against reads it,
       and where the candidate is selected. Elsewhere it is not evaluated.
     - An operator's candidate is neither passed over nor selected for it: it
       is ranked as if the default had a value.
  8. **A default that names no generic parameter** has one value, whatever a
     call or an application gives.
     - Where its evaluation fails it rejects at its expression, where it is
       declared, as a parameter's default does (`constant.failure`, UNIT-8),
       whether anything takes it or not.
     - One that is no compile-time constant (LEX-12) rejects there too
       (`generic.argument_constant`).
     - No call and no application reports it again.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.generic_defaults

  const fn keep<const size: i64 = 3>(values: list<f64>) -> i64 => size

  const fn linked<const n: i64 = 3, const m: i64>(value: i64) -> i64 requires m == n + 1 => m

  const fn pinned<const n: i64 = 4>() -> i64 requires n == 3 => n

  const fn both<const n: i64 = 2, const m: i64 = 3>() -> i64 requires n == m => n

  const fn disagreed() -> i64 {
      # expect-error(constraint, "requires.unmet")
      return both()
  }

  const fn back<const a: i64 = 10 // b, const b: i64 = 5>() -> i64 => a

  const fn ring<const a: i64 = b, const b: i64 = a>() -> i64 => a

  const fn unbroken() -> i64 {
      # expect-error(type, "generic.unresolved")
      return ring()
  }

  const fn share<const parts: i64, const each_part: i64 = 100 // parts>() -> i64 => each_part

  const fn nothing_to_share() -> i64 {
      # expect-error(type, "generic.argument_constant")
      return share<0>()
  }

  struct Split<const parts: i64 = 0, const each_part: i64 = 100 // parts> {
      n: i64
  }

  # expect-error(type, "generic.argument_constant")
  const fn first_part(s: Split) -> i64 => s.n

  # expect-error(type, "constant.failure")
  const fn always<const n: i64 = 10 // 0>() -> i64 => n

  const fn sized<T, const size: i64 = 3>(value: T) -> list<T, size> => [for i in 0..<size: value]

  operator window<T, const size: i64 = 3>(value: T) -> list<T, size>

  impl const fn window<T, const size: i64>(value: T) -> list<T, size> => [for i in 0..<size: value]

  operator portion<T>(value: T) -> i64

  impl const fn portion<const parts: i64, const each_part: i64 = 100 // parts>(value: i64) -> i64
      requires !(parts == 0) && !(each_part == 3) => each_part
  impl const fn portion<const parts: i64>(value: i64) -> i64 requires parts == 0 => value

  test defaults {
      let xs: list<f64> = [1.0]
      assert keep(xs) == 3
      assert keep(xs, size: 5) == 5
      assert linked(0) == 4
      assert pinned() == 3
      assert both<4>() == 4
      assert back() == 2
      assert back(b: 2) == 5
      assert ring(a: 1) == 1
      assert share<5>() == 20
      let s = Split<4, 25>(n: 1)
      assert s.n == 1
      let three = sized(1.0)
      assert three[2] == 1.0
      let five: list<f64, 5> = sized(1.0)
      assert five[4] == 1.0
      let wide: list<f64, 5> = window<f64>(1.0)
      assert wide[4] == 1.0
      assert portion(7, parts: 5) == 20
      assert portion(7, parts: 0) == 7
  }
  ```

  - **Taken last.** `keep(xs)` takes the default, and `keep(xs, size: 5)`
    gives `size`. The places of `five` and `wide` say what `size` is before a
    default does, of a function as of an operator.
  - **With a `requires`.** `linked(0)` takes the default of `n`, and its
    `requires` then binds `m` as 4. In `pinned()` the `requires` resolves `n`
    as 3, so its default is not taken. `both<4>()` writes `n`, and the
    `requires` binds `m`. `both()` takes both defaults at once, 2 and 3, and
    its `requires` does not hold.
  - **Naming another parameter.** In `back()` the default of `a` names `b`,
    which is declared after it: `a` is `10 // 5`, and `10 // 2` given `b: 2`.
    The defaults of `ring` name each other, so `ring()` resolves neither, and
    `ring(a: 1)` gives one, which the other takes.
  - **Failing where it is taken.** `share<5>()` takes the default `100 // 5`.
    In `share<0>()` the default divides by zero, and the call that takes it
    rejects. `Split`, named with no arguments in `first_part`, takes both of
    its defaults, and the second divides by zero: the application rejects at
    the struct's name. `Split<4, 25>` writes both and takes no default.
  - **Failing where it is declared.** The default of `always` names no
    parameter, so it rejects once, in its declaration.
  - **Of a candidate.** With `parts: 0` the default of the first candidate of
    `portion` would divide by zero. `!(parts == 0)` does not hold, so the
    answer of its `requires` does not need the default: the candidate is not
    admitted, and the second takes the call.

  Deliberate rejection, bounded fragment of the module
  `examples.generic_defaults` ([GEN-2d](#rules)): with
  `requires !(each_part == 3)` alone on the first candidate of `portion`,
  `portion(7, parts: 0)` rejects (`generic.argument_constant`), and the second
  does not take it.

  Deliberate rejections (`generic.argument_constant`), with the constant
  `hour` of [LEX-12](source-text.md#temporal-literals), which is no
  compile-time constant:

  - The default in `const fn late<const size: i64 = hour>() -> i64 => size`
    rejects where it is declared, and so does `1 // (hour - 9)` in its place,
    which is no `constant.failure`.
  - With
    `const fn shifted<const a: i64, const size: i64 = a + hour>() -> i64 => size`,
    `shifted<1>()` rejects at the callee's name.
  - With `requires !(size == 3)` on `shifted`, it rejects there with the same
    code, and not as a `requires` that does not hold (LEX-12). It does so with
    `requires a == 1 || !(size == 3)` too, whose answer does not need `size`:
    the call of a function always requires it (condition 7).
  - With
    `const fn cut<const parts: i64, const each_part: i64 = 100 // parts>() -> i64 requires !(parts == 0) && !(each_part == 3) => each_part`,
    `cut<0>()` rejects at the callee's name with that code alone, though
    `!(parts == 0)` does not hold.

  GEN-2e. **A constructor that writes no arguments.** A constructor
  that writes none infers them: from the type expected, then from its
  fields.

  1. A constructor that supplies none takes the arguments of the type
     expected when that is the same struct.
  2. Otherwise it matches each field's type, part for part, with the
     type of the value the field is given: `T` is `i64` for
     `values: list<T>` given a `list<i64>`.
  3. The first field that says what a parameter is decides it, and the
     others are checked against that. The first is the first the struct
     declares, whatever order the constructor writes its fields in, as
     a call takes its arguments in declared parameter order (GEN-2b).
     The values are still evaluated in the order written (TYPE-5).
     Every field is checked against what is decided, however it is
     decided: one that does not fit rejects (`type.mismatch`, GEN-1c).
  4. One later field changes what an earlier field decided, as a call's
     later argument does (GEN-2b, condition 6): an abstract struct that
     the type decided inherits from widens the parameter to that
     struct, so the order of two such fields does not matter. What the
     constructor writes, or its place expects, is not widened:
     `Pair<Round>(first: round, second: shape)` rejects at `shape`. The
     parts of a key come from a field as from an argument (GEN-2b,
     condition 8).

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.generic_constructor_arguments

  abstract struct Shape {
      name: str
  }

  struct Round : Shape {
      radius: f64
  }

  struct Box<T> { value: T }

  struct Pair<T> {
      first: T
      second: T
  }

  struct Listed<T> { values: list<T> }

  const fn child_first(round: Round, shape: Shape) -> str => Pair(first: round, second: shape).first.name

  const fn parent_first(round: Round, shape: Shape) -> str => Pair(first: shape, second: round).first.name

  const fn narrowed(round: Round, shape: Shape) -> str {
      # expect-error(type, "type.mismatch")
      return Pair<Round>(first: round, second: shape).first.name
  }

  const fn declared_first() -> i64 {
      # expect-error(type, "type.mismatch")
      return Pair(second: 2.0, first: 1).first
  }

  const fn mixed() -> i64 {
      # expect-error(type, "type.mismatch")
      return Pair(first: 1, second: "a").first
  }

  const fn expected() -> f64 {
      # expect-error(type, "type.mismatch")
      let real: Box<f64> = Box(value: "a")
      return real.value
  }

  const fn written() -> i64 {
      # expect-error(type, "type.mismatch")
      let whole: Box<i64> = Box<f64>(value: 1)
      return whole.value
  }

  test constructor_arguments {
      assert Box(value: 7).value == 7
      let real: Box<f64> = Box(value: 7)
      assert real.value == 7.0
      let xs: list<i64> = [1, 2]
      assert Listed(values: xs).values[0] == 1
      assert Pair(first: 1.0, second: 2).second == 2.0
      assert Pair(second: 1, first: 2.0).second == 1.0
      let round = Round(name: "a", radius: 1.0)
      assert child_first(round, round) == "a"
      assert parent_first(round, round) == "a"
  }
  ```

  `Box(value: 7)` is a `Box<i64>`, from its field, and for `real` a
  `Box<f64>`, the type expected, which `"a"` does not fit. `written`
  makes a `Box<f64>`, which its place does not take. `Pair`'s first
  field decides `T`: as `f64`, which `2` is taken as, and in `mixed` as
  `i64`. `first` is the first declared, so it decides `T` where
  `second` is written before it: `Pair(second: 1, first: 2.0)` is a
  `Pair<f64>`, and in `declared_first` `T` is `i64`, which `2.0` does
  not fit. `child_first` and `parent_first` each make a `Pair<Shape>`
  (condition 4), and `narrowed` writes `Round`, which `shape` does not
  fit.

  Codes, each with its primary location:

  - `generic.argument_count`: a generic type given the wrong number of
    arguments, or arguments given to a type or a generic parameter that takes
    none (GEN-10, GEN-13); the name.

- **GEN-3.** A `requires` says what must hold of a declaration's
  [generic parameters](#terms) for a call or an application of it to be
  taken. It is tested where the program is compiled, on types and
  constants, and reads no value a program computes as it runs.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.requires_terms

  enum Side { bid, ask }

  struct Quote { bid: f64 }

  const fn larger<T>(a: T, b: T) -> T requires T in {i64, f64} => if a < b { b } else { a }

  const fn named<T>(value: T) -> str requires T in struct || T in enum => "named"

  const fn zero<const k: f64>() -> bool requires k == 0.0 => true

  operator pair<A, B>(a: A, b: B) -> i64 requires A == B

  impl const fn pair<T>(a: i64, b: T) -> i64 => 1

  const fn text() -> str {
      # expect-error(constraint, "requires.unmet")
      return larger("a", "b")
  }

  const fn unpaired() -> i64 {
      # expect-error(operator, "operator.no_candidate")
      return pair(1, "a")
  }

  test requires_terms {
      assert larger(1, 2) == 2
      assert named(Quote(bid: 1.0)) == "named"
      assert named(Side.bid) == "named"
      assert zero<0.0>()
      assert pair(1, 2) == 1
  }
  ```

  `larger` takes an `i64` or an `f64` and no other type, so
  `larger("a", "b")` rejects. `named` takes a struct or an enum.
  `zero<0.0>()` holds an equality of two constants. The `requires` of
  the [operator](#terms) `pair` does not hold of an `i64` and a `str`,
  so its [candidate](#terms) is not [admitted](#terms), and
  `pair(1, "a")` has none.

  1. `requires` may use type/category [membership](#terms), equalities
     and inequalities, the relation `T is S` between two types
     (GEN-3e), the relation `R has S` between two (GEN-59), the
     membership of a constant in a set of
     constants, field/pack reflection (GEN-10), and
     [named operator requirements](#terms) (GEN-16).
  2. It cannot inspect temporal values or call arbitrary language
     functions.
  3. A call of a function whose `requires` does not hold with the
     [generic arguments](#terms) the call resolves is rejected, and so
     is an application of a struct or of a native type (NATIVE-8) whose
     `requires` does not hold with its arguments (`requires.unmet`). A candidate whose `requires`, or
     whose operator's, does not hold is not admitted (GEN-5, A6), and a
     call of the operator left with no candidate rejects
     (`operator.no_candidate`). A module's constant, or a size in what a
     module declares, that needs a candidate which only a test declares is
     judged without it (TST-1): a function whose `requires` then does not
     hold is `requires.unmet`, and a call of the operator is as GEN-5,
     condition 3, has it. What a test itself declares is judged with it.
  4. The table names the sub-rules, GEN-59, and the rules that hold what
     is proposed.

  | Case | Rejects with | Where |
  | --- | --- | --- |
  | A category: `struct`, `abstract struct`, `enum` | `requires.unmet`; of an operator, `operator.no_candidate` | GEN-3a |
  | What a membership authorizes in the body | `operator.no_candidate`, `type.mismatch` | GEN-3b |
  | What a `requires` binds, and an equality of constants | `generic.unresolved`, `requires.unmet`; of an operator, `operator.no_candidate` | GEN-3c |
  | `strip_null`, a type without its `?` | `type.not_a_type` | GEN-3d |
  | `T is S`: a struct, or one that inherits from it | `requires.unmet`; of an operator, `operator.no_candidate` | GEN-3e |
  | `R has S`: a struct with the fields of S | `requires.unmet`; of an operator, `operator.no_candidate` | GEN-59 |
  | A membership that gives alternatives for a parameter's type | | Proposed: GEN-34, GEN-35 |
  | What `!=` is | | Proposed: GEN-36 |

  GEN-3a. **A category.** A category names a kind of type, and no one
  type: every concrete struct, every abstract struct, or every enum.

  1. A category is written as `struct`, `abstract struct`, or `enum`,
     after `in` and nowhere else.
  2. `requires T in struct` holds for every concrete struct type (a
     struct that is not abstract) and no other.
  3. `requires T in abstract struct` holds for every abstract struct
     type and no other.
  4. `requires T in enum` holds for every enum type and no other.
  5. The two struct categories are disjoint; a requirement for a struct
     of either kind writes `T in struct || T in abstract struct`.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.requires_categories

  enum Side { bid, ask }

  struct Quote { bid: f64 }

  const fn concrete<T>(value: T) -> str requires T in struct => "struct"

  const fn member<T>(value: T) -> str requires T in enum => "enum"

  const fn number() -> str {
      # expect-error(constraint, "requires.unmet")
      return member(1)
  }

  const fn side() -> str {
      # expect-error(constraint, "requires.unmet")
      return concrete(Side.bid)
  }

  test categories {
      assert concrete(Quote(bid: 1.0)) == "struct"
      assert member(Side.bid) == "enum"
  }
  ```

  A `Quote` is a concrete struct and `Side` an enum; an `i64` is no
  enum, and an enum no struct. Bounded fragment, for
  `abstract struct Shape`, a `Round` that inherits from it, and
  `const fn parent<T>(value: T) -> str requires T in abstract struct`:
  `parent(shape)` holds for a `shape` that is a `Shape`, and
  `concrete(shape)` does not (`requires.unmet`); `parent(round)` does
  not, and `concrete(round)` does.

  GEN-3b. **What a membership authorizes.** A generic body may use an
  operation only where every type its parameter can be has it. A
  membership lists those types, or those values, so the body may use
  what each of them has.

  1. A membership of a type parameter in a set of types,
     `requires T in {i64, f64}`, authorizes in the body (GEN-7, D2) an
     operation that each listed type has a candidate for, `a < b` there,
     and a conversion or a function-type match that every listed type
     admits (GEN-7, D4).
  2. Each [instance](#terms) selects its own candidate (GEN-5; GEN-7,
     I1).
  3. One that a listed type does not admit rejects at the declaration
     (GEN-7, D2, D4): an operation with `operator.no_candidate`, a
     conversion or a match with `type.mismatch`.
  4. A membership of a generic value parameter,
     `requires M in {.fast, .slow}`, authorizes in the body a call that
     gives M as an [option](#terms) (GEN-6) where each listed value has
     a candidate that admits it (GEN-7, D2), and each instance selects
     its own (GEN-7, I1).
  5. A listed type or value here is one that the rest of the `requires`
     does not rule out: under `T in {i64, Tag} && !(T == Tag)` the body
     is judged for an `i64` alone. One is ruled out, alone or in a
     combination across parameters, where the whole `requires` is known
     not to hold with it in place; where that is not known, it is
     judged as listed. Where every listed type or value is ruled out,
     the membership authorizes nothing. A use that needs it rejects as
     it would with no membership: an operation with
     `operator.no_candidate`, a conversion or a match with
     `type.mismatch`, and a call whose callee's `requires` needs it
     with `requires.unmet` (GEN-7, D2 to D4).

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.requires_membership

  enum Mode { fast, slow, exact }

  operator paced(value: i64) -> i64

  impl const fn paced<const mode: Mode>(value: i64) -> i64 requires mode == .fast => value + 1

  impl const fn paced<const mode: Mode>(value: i64) -> i64 requires mode == .slow => value + 2

  const fn larger<T>(a: T, b: T) -> T requires T in {i64, f64} => if a < b { b } else { a }

  const fn stepped<const M: Mode>(value: i64) -> i64 requires M in {.fast, .slow} => paced(value, mode: M)

  const fn halved<T>(a: T) -> T requires T in {f64, str} {
      # expect-error(operator, "operator.no_candidate")
      return a / 2.0
  }

  const fn loose<const M: Mode>(value: i64) -> i64 requires M in {.fast, .exact} {
      # expect-error(operator, "operator.no_candidate")
      return paced(value, mode: M)
  }

  struct Tag { text: str }

  const fn lower<T>(a: T, b: T) -> bool requires T in {i64, Tag} && !(T == Tag) => a < b

  const fn trimmed<const M: Mode>(value: i64) -> i64
      requires M in {.fast, .slow, .exact} && !(M == .exact) => paced(value, mode: M)

  const fn none_left<T>(a: T, b: T) -> bool requires T in {Tag} && !(T == Tag) {
      # expect-error(operator, "operator.no_candidate")
      return a < b
  }

  operator kind<T>(a: T) -> i64

  impl const fn kind<T>(a: T) -> i64 => 1

  const fn counted<T>(a: T) -> i64 requires T in {i64} => 1

  const fn none_kind<T>(a: T) -> i64 requires T in {Tag} && !(T == Tag) => kind(a)

  # expect-error(constraint, "requires.unmet")
  const fn none_counted<T>(a: T) -> i64 requires T in {Tag} && !(T == Tag) => counted(a)

  # expect-error(type, "type.mismatch")
  const fn none_same<T>(a: T) -> i64 requires T in {i64} && !(T == i64) => a

  test membership {
      assert larger(1, 2) == 2
      assert larger(2.5, 1.5) == 2.5
      assert stepped<.fast>(1) == 2
      assert stepped(1, M: .slow) == 3
      assert lower(1, 2)
      assert trimmed<.fast>(1) == 2
  }
  ```

  `a < b` is authorized in `larger`, an `i64` and an `f64` each having a
  candidate of `<`, and each instance selects its own. In `halved` a
  `str` has no candidate of `/`, so the declaration rejects, whatever
  it is called with. `stepped` may give `M` as the option `mode`: each
  listed value has a candidate of `paced`. `loose` lists `.exact`,
  which has none. `lower` lists a `Tag`, which has no candidate of `<`,
  and the rest of its `requires` rules the `Tag` out, so `a < b` is
  judged for an `i64` alone (condition 5). `trimmed` lists `.exact` and
  rules it out likewise. In `none_left` the `requires` rules out the
  one type it lists, so the membership authorizes nothing, and `a < b`
  rejects as it would with none. `none_counted` and `none_same` reject
  likewise, the first for the `requires` of `counted` and the second
  for its result's type. `none_kind` is accepted: `kind` takes every
  type and needs no membership.

  GEN-3c. **What a `requires` binds.** A `requires` tests what is
  already resolved. An equality or an `any` that stands as a plain
  conjunct may also resolve one generic parameter that nothing else
  has. A `requires` is one condition, and the order its conjuncts are
  written in decides nothing: a binding is taken only where every
  conjunct holds with it.

  1. A positive conjunctive equality may bind one unresolved generic
     from known data, and so may a positive conjunctive `any` (GEN-10).
     Each offers what would make it hold: an equality one binding, and
     an `any` one for each element and alternative that can hold, in
     its own order (GEN-10b). Known data is what is resolved for the
     call. A type that names a generic parameter of the declaration the
     call stands in is known there (GEN-7a). An [option](#terms) that
     takes its candidate's default is bound by neither (GEN-6f,
     condition 3).
  2. Under negation/disjunction it only tests already-resolved data: a
     generic that nothing else resolves stays unresolved
     (`generic.unresolved`, GEN-2).
  3. The call takes the bindings with which every conjunct of the
     `requires` holds, solved to a fixed point. Where the `requires`
     binds more than one generic, a binding gives one type or value
     for each of them, taken together. A binding that one conjunct offers and with
     which another does not hold is not taken, and the next that
     conjunct offers is tried. So exchanging the
     operands of an `&&` changes neither whether a call is accepted nor
     what it resolves.
     - Where no binding that is offered lets every conjunct hold, the
       `requires` does not hold, with the outcomes of GEN-3,
       condition 3.
     - Where every conjunct holds with more than one binding, the call
       takes the unique binding that is first for every `any`, each
       by its own order (GEN-10b, condition 5). Where no binding is first for
       every `any`, the generics the `any`s bind are left unresolved,
       no order of conjuncts deciding between them, and a call that
       writes the generic settles it. If distinct bindings (GEN-13c)
       still tie, including where only equalities offer them, each
       parameter on which they differ stays unresolved.
     - A generic the call needs that is still unresolved at the fixed
       point, nothing having bound it, rejects (`generic.unresolved`,
       GEN-2).
  4. An equality of two constants there is the `==` a program evaluates,
     and not their sameness (UNIT-13): with `const k: f64`,
     `requires k == 0.0` holds where `k` is `-0.0`.
  5. What `!=` is there is proposed (GEN-36). That a membership which
     gives alternatives for a parameter's type supplies candidate types
     for it is proposed too (GEN-34, GEN-35); an `any` that binds
     through alternatives is agreed (GEN-10).

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.requires_bindings

  const fn fixed<T>() -> T requires T == i64 => 7

  const fn nested<A, B>() -> list<A> requires A == list<B> && B == i64 => []

  const fn other<T>() -> i64 requires !(T == i64) => 7

  const fn split<T>() -> i64 requires T == i64 || T == f64 => 7

  const fn clash<T>() -> i64 requires T == i64 && T == f64 => 7

  const fn same<A, B>() -> i64 requires A == B => 7

  const fn zero<const k: f64>() -> bool requires k == 0.0 => true

  const fn reciprocal<const k: f64>() -> f64
      requires k == 0.0 && k == -0.0 => 1.0 / k

  # expect-error(type, "generic.unresolved")
  const fn f() -> f64 => reciprocal()

  const fn whole_key<K, ...Ts>(items: ...Ts) -> list<K>
      requires any T in types(Ts) { T == list<K> } && K == i64 => []

  const fn key_whole<K, ...Ts>(items: ...Ts) -> list<K>
      requires K == i64 && any T in types(Ts) { T == list<K> } => []

  const fn real_key<K, ...Ts>(items: ...Ts) -> i64
      requires any T in types(Ts) { T == list<K> } && K == f64 => 1

  const fn elements<S, U>(x: S) -> list<U> requires S == list<U> => []

  const fn inner<V>(x: list<V>) -> i64 {
      let found = elements(x)
      return 7
  }

  const fn negated() -> i64 {
      # expect-error(type, "generic.unresolved")
      return other()
  }

  const fn either() -> i64 {
      # expect-error(type, "generic.unresolved")
      return split()
  }

  const fn both() -> i64 {
      # expect-error(constraint, "requires.unmet")
      return clash()
  }

  const fn unbound() -> i64 {
      # expect-error(type, "generic.unresolved")
      return same()
  }

  test bindings {
      let seven = fixed()
      assert seven == 7
      let lists = nested()
      let checked: list<list<i64>> = lists
      assert checked == []
      assert other<f64>() == 7
      assert split<f64>() == 7
      assert zero<0.0>()
      assert zero<-0.0>()
      let xs: list<i64> = [1]
      assert inner(xs) == 7
  }

  test either_order {
      let names: list<str> = ["a"]
      let sizes: list<i64> = [7]
      let first = whole_key(names, sizes)
      let second = key_whole(names, sizes)
      let wholes: list<i64> = first
      let same: list<i64> = second
      assert wholes == same
  }

  test no_binding_fits {
      let names: list<str> = ["a"]
      let sizes: list<i64> = [7]
      # expect-error(constraint, "requires.unmet")
      assert real_key(names, sizes) == 1
  }
  ```

  `fixed()` binds `T` as `i64`. `nested()`, in a `let` that expects no
  type, binds `B`, and then `A` as `list<i64>`, whichever conjunct is
  written first: `lists` is a `list<list<i64>>`. `other` and `split`
  bind nothing: written, `other<f64>()` and `split<f64>()` hold, and
  left to the `requires` neither is resolved. In `same()` neither `A`
  nor `B` is known, so the equality binds neither. In `clash` one
  equality offers `i64` and the other `f64`, and with neither do both
  hold. `zero<-0.0>()` holds: `-0.0 == 0.0`. Both zeros satisfy both
  equalities in `reciprocal` but give distinct instances. In either
  order the call in `f` rejects at type checking. Conformance planned.

  In `whole_key` the `any`
  offers `K` as `str`, from the `list<str>`, and then as `i64`:
  `K == i64` does not hold with the first, so the second is taken, and
  `key_whole`, the same conjuncts exchanged, resolves the same
  (condition 3). `real_key` asks an `f64`, which the `any` does not
  offer. In `inner`, `x` is a `list<V>`, and `V` is known in that body:
  `elements(x)` binds `U` as `V` (condition 1).

  GEN-3d. **`strip_null`.** `strip_null(T)` lets a `requires` speak of a
  type without its `?`: of the `i64` in an `i64?`.

  1. `strip_null(T)` is a type a `requires` reads: written where a type
     is written there, as `Ps[arg]` is (GEN-17), and nowhere else, it
     reads a type that is resolved and binds nothing.
  2. It is T without its outer `?`: `strip_null(i64?)` is `i64`,
     `strip_null(str)` is `str`, and `strip_null(list<i64?>)` is
     `list<i64?>`, a `?` within a part untouched.
  3. Where T is not yet resolved the form supplies no type.
  4. Written elsewhere it is no type (`type.not_a_type`).

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.requires_strip_null

  const fn numeric<T>(value: T) -> str requires strip_null(T) in {i64, f64} => "number"

  const fn text() -> str {
      # expect-error(constraint, "requires.unmet")
      return numeric("a")
  }

  const fn local(value: i64) -> i64 {
      # expect-error(type, "type.not_a_type")
      let plain: strip_null(i64?) = value
      return plain
  }

  test strip_null {
      let held: i64? = 4
      assert numeric(held) == "number"
      assert numeric(1.5) == "number"
  }
  ```

  `numeric(held)` holds: `strip_null(i64?)` is `i64`. `numeric(1.5)`
  holds, an `f64` having no `?` to lose. A `str` is neither listed
  type. In `local` the form stands outside a `requires`.

  GEN-3e. **A struct, or one that inherits from it.** `T is S` holds
  where the type T is S, or is a struct that inherits from S. In an
  expression it is a test (EXPR-34).

  1. T inherits from S through any number of parents, each with the
     arguments the struct below gives it (TYPE-3): with
     `struct Whole : Base<i64>`, `Whole is Base<i64>` holds and
     `Whole is Base<str>` does not. `Shape is Shape` holds, S being
     abstract or not.
  2. Each side is a type, taken as written: a `Round?`, a
     `result<Round, error>`, a `list<Round>` and an `atomic<Round>` are
     no structs, and none of them is a `Shape`.
     `strip_null(T) is Shape` holds for the `Round?` (GEN-3d). A node
     or a graph that takes a connection of `atomic<Round>` as its
     `x: T` has `atomic<Round>` as T; one that asks `T is Shape` of it
     writes `x: atomic<T>`. A value function lifted over that
     connection has `Round` as T, the type of the value it is passed
     (GEN-5d).
  3. S may be any type. Where it is no abstract struct the relation
     holds for that type alone, as only an abstract struct is a parent.
  4. It tests types that are resolved, and binds nothing (GEN-3c):
     `T is Base<A>` finds no A, which the call, an argument or another
     conjunct gives.
  5. Where the whole `requires` cannot hold unless the relation does, as
     where it is a positive conjunct of it, it states in the body that a
     T is an S. A field of S is read of a T (GEN-7a), a T is given where
     an S is expected (GEN-7d), and it states as much of each struct that
     S inherits from (GEN-7c). Within an `each` whose view may be empty
     it states nothing of a type parameter of the declaration, as the
     `each` then holds without it (GEN-10a). Of what the `each` ranges
     over, the U of `each U in field_types(S) { U is Shape }`, the U of
     `each U in types(Ts) { U is Shape }` or the `Ps[k]` of one over the
     keys of a pack, it states as much in a loop over the same fields or
     keys (GEN-10h, GEN-17b).

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.requires_parent

  abstract struct Shape { name: str }

  abstract struct Flat : Shape { sides: i64 }

  struct Round : Shape { radius: f64 }

  struct Square : Flat { side: f64 }

  struct Other { size: i64 }

  const fn name_of(shape: Shape) -> str => shape.name

  const fn kept<T>(x: T) -> T requires T is Shape => x

  const fn named<T>(x: T) -> str requires T is Shape => name_of(x)

  const fn label<T>(x: T) -> str requires T is Shape => x.name

  const fn title<T>(x: T) -> str requires T is Flat => named(x)

  const fn child<T>(x: T) -> str requires T is Shape && !(T == Shape) => x.name

  const fn relay<T>(x: T) -> str requires T is Shape && !(T == Shape) => child(x)

  const fn itself(shape: Shape) -> str => named(shape)

  operator kind<T>(value: T) -> str

  impl const fn kind<T>(value: T) -> str requires T is Shape => "shape"

  impl const fn kind<T>(value: T) -> str requires !(T is Shape) => "other"

  operator open_kind<T>(value: T) -> str

  impl const fn open_kind<T>(value: T) -> str requires T in abstract struct => "abstract"

  const fn unrelated() -> i64 {
      # expect-error(constraint, "requires.unmet")
      return kept(Other(size: 2)).size
  }

  const fn nullable(round: Round?) -> str {
      # expect-error(constraint, "requires.unmet")
      return named(round)
  }

  # expect-error(type, "type.mismatch")
  const fn bare<T>(x: T) -> str => name_of(x)

  # expect-error(type, "type.mismatch")
  const fn beside<T, ...Ts>(x: T, rest: ...Ts) -> str requires each U in types(Ts) { T is Shape } => name_of(x)

  # expect-error(operator, "operator.no_candidate")
  const fn parent_only<T>(x: T) -> str requires T is Shape => open_kind(x)

  test parent {
      let round = Round(name: "a", radius: 1.5)
      let square = Square(name: "b", sides: 4, side: 2.0)
      assert kept(round).radius == 1.5
      assert kept(square).side == 2.0
      assert named(round) == "a"
      assert label(square) == "b"
      assert title(square) == "b"
      assert relay(round) == "a"
      assert itself(round) == "a"
      assert kind(round) == "shape"
      assert kind(1) == "other"
  }
  ```

  `kept` takes a `Round`, and a `Square`, whose parent `Flat` inherits
  from `Shape`, and gives back the type it is given: with `x: Shape` and
  the result `Shape` in its place, `radius` could not be read. In
  `named` the T is given to a parameter of `Shape`, and in `label` its
  `name` is read (condition 5). `title` states that a T is a `Flat`,
  which is a `Shape`, and so enough for `named`. `relay` states enough
  for `child`: the rest of its `requires` rules `Shape` itself out
  (GEN-7c). In `itself` the type is `Shape`. An `Other` is no `Shape`,
  nor is a `Round?` (condition 2). `bare` states nothing, and rejects
  where it is declared. So does `beside`: with an empty `rest` its `each`
  holds, whatever T is (condition 5). So does `parent_only`: the
  candidate of `open_kind` takes a `Shape` and no `Round`, and a T may be
  either (GEN-7b). Conformance planned.

  Codes, each with its primary location:

  - `requires.unmet`: a call, or an application of a struct or of a native type
    (NATIVE-8), whose `requires` does not hold with its generic arguments; the
    call or the application. In a generic body GEN-7 says where, and for an
    `instantiate` GEN-8a.
  - `type.not_a_type`: the name `strip_null`.

- **GEN-4.** An [operator](#terms) is a name with a signature and no
  body. Its [candidates](#terms), each declared with `impl`, are the
  implementations a call of it selects among. This rule says what an
  operator is and owns, and what makes a declaration a candidate of it.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.operator_identity

  operator doubled<T>(value: T) -> T

  impl const fn doubled(count: i64) -> i64 => count * 2

  impl fn doubled(price: f64) -> f64 => price * 2.0

  const fn twice(value: i64) -> i64 => doubled(value: value)

  fn priced(price: f64) -> f64 => doubled(price)

  const fn real() -> f64 {
      # expect-error(operator, "operator.no_candidate")
      return doubled(1.5)
  }

  test identity {
      assert twice(21) == 42
      assert eval priced(price: [1.5]) == [3.0]
  }

  test first {
      operator tagged<T>(value: T) -> str
      impl const fn tagged(value: i64) -> str => "first"
      assert tagged(1) == "first"
  }

  test second {
      operator tagged<T>(value: T) -> str
      impl const fn tagged(value: i64) -> str => "second"
      assert tagged(1) == "second"
  }
  ```

  `doubled` is one operator, `(examples.operator_identity, doubled)`,
  with a [value candidate](#terms) for an `i64` and a
  [temporal candidate](#terms) for an `f64`. `twice` selects the first
  and `priced` the second: the call is of a value or of a temporal
  candidate, and the operator is neither. In
  `real` no value candidate takes an `f64` (GEN-5). `twice` names
  `value`, the operator's name, though the candidate writes `count`.
  The tests `first` and `second` each declare a `tagged`: two operators
  with nothing in common.

  1. An operator has nominal identity `(module, name)`, or
     `(module, test, name)` where a named test declares it (TST-1).
  2. It owns public names/order, roles, generic relationships, and
     requirements, and the defaults it declares: those of its own
     generic value parameters (GEN-8), and those of its parameters,
     which a candidate that writes none takes (GEN-6). GEN-4c says what
     each means for a call.
  3. An `impl fn` is a temporal candidate of the operator it names and
     an `impl const fn` a value candidate.
  4. An operator is neither temporal nor value: the candidate a call
     selects is.
  5. The table names the sub-rules.

  | Case | Rejects with | Sub-rule |
  | --- | --- | --- |
  | The operator a candidate names | `impl.unknown_operator` | GEN-4a |
  | Who sees an operator and its candidates | `import.private`, `impl.unknown_operator` | GEN-4b |
  | What an operator owns: names and order, roles, defaults | | GEN-4c |
  | Who may declare a candidate | Proposed codes, GEN-50 and UNIT-16 | GEN-4d |
  | What a `final` candidate admits beside it | Proposed code, GEN-56 | GEN-52 |

  GEN-4a. **The operator a candidate names.** A candidate names its
  operator, and that name must be an operator where the candidate
  stands: one its enclosing test or its module declares, one its file
  selectively imports, or one of the prelude.

  1. Each binds that operator through local declaration, selective
     import, or the prelude. A named test's operator is local to that
     test alone (TST-1). A selective import binds in its own file, and
     an alias import binds no operator's name (UNIT-2).
  2. No matching operator is a declaration error
     (`impl.unknown_operator`).
  3. A plain fn is not a candidate.
  4. A `dispatch` or a `mesh` is named in the same way, by an `impl fn` that
     is then a candidate of it (GEN-39b, GEN-40).

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.operator_candidates

  struct Money { amount: f64 }

  operator doubled<T>(value: T) -> T

  impl const fn doubled(value: i64) -> i64 => value * 2

  impl const fn add_(lhs: Money, rhs: Money) -> Money => Money(amount: lhs.amount + rhs.amount)

  const fn halved(value: f64) -> f64 => value / 2.0

  # expect-error(operator, "impl.unknown_operator")
  impl const fn tripled(value: i64) -> i64 => value * 3

  # expect-error(operator, "impl.unknown_operator")
  impl const fn halved(value: i64) -> i64 => value

  # expect-error(operator, "impl.unknown_operator")
  impl const fn tagged(value: str) -> str => "module"

  test candidates {
      assert doubled(2) == 4
      assert (Money(amount: 1.0) + Money(amount: 2.0)).amount == 3.0
  }

  test local {
      operator tagged<T>(value: T) -> str
      impl const fn tagged(value: i64) -> str => "local"
      assert tagged(1) == "local"
  }
  ```

  The candidate of `doubled` binds the operator its module declares.
  `add_` is an operator of the prelude, the call that `+` is (EXPR-19),
  so its candidate for `Money` makes `+` add two of them. Nothing
  declares an operator `tripled`. `halved` is a plain function and no
  operator: it takes no candidate, and is none. `tagged` is the test
  `local`'s: its candidate there binds it, and one at the module's
  level does not.

  GEN-4b. **Who sees an operator.** An operator is private to its
  module unless it is exported. A candidate takes no `export`: it goes
  where its operator goes.

  1. An operator is private unless exported (UNIT-3).
  2. One that is not is called, and given candidates, in its own module
     alone.
  3. A candidate of an exported operator may stand in any module that
     imports it, in a file whose selective import binds it (GEN-4a),
     where GEN-4d lets that module declare it.
  4. An application declares none (UNIT-14). One that a test declares is
     for tests alone, and changes no constant of a module (TST-1).

  Accepted illustration and deliberate rejections, two complete modules:

  ```hgl
  module examples.shapes

  operator scaled_by<T>(value: T, factor: f64) -> T
  impl const fn scaled_by(value: f64, factor: f64) -> f64 => value * factor
  impl const fn scaled_by(value: i64, factor: f64) -> i64 => value

  export operator area<S>(shape: S) -> f64
  impl const fn area(side: f64) -> f64 => scaled_by(side, side)
  ```

  ```hgl
  module examples.rooms

  use examples.shapes::{area}
  # expect-error(module, "import.private")
  use examples.shapes::{scaled_by}

  struct Room {
      width: f64
      depth: f64
  }

  impl const fn area(room: Room) -> f64 => room.width * room.depth

  # expect-error(operator, "impl.unknown_operator")
  impl const fn scaled_by(value: Room, factor: f64) -> Room => value

  test rooms {
      assert area(Room(width: 2.0, depth: 3.0)) == 6.0
      assert area(shape: 2.0) == 4.0
  }
  ```

  `scaled_by` is a helper: its two candidates are selected by type, which
  no plain function offers, and nothing outside `examples.shapes` sees
  it. So the import of it rejects, and the candidate written for it in
  `examples.rooms` names no operator that module binds. `area` is
  exported: `examples.rooms` imports it and adds a candidate for its own
  `Room` (GEN-4d), and a call there selects among both modules' candidates.

  GEN-4c. **What an operator owns.** A call is written against the
  operator, whichever candidate it selects: by the operator's parameter
  names and order, and with the operator's defaults where a candidate
  writes none.

  1. Names and order: a call gives the operator's parameters in its
     order or by its names, whatever names a candidate writes for them.
  2. Roles: each parameter's form and marks, a [pack](#terms), a
     [configuration parameter](#terms), `const`, `var`, which every
     candidate keeps (GEN-6). The temporal or value role is no part of
     them: it is the candidate's (GEN-4, condition 4).
  3. A generic value parameter's default is taken where a call neither
     gives the parameter nor resolves it (GEN-8).
  4. A parameter's default that a candidate writes is the candidate's.
     A candidate that writes none takes the operator's, where its own
     parameter admits that default (GEN-6).

  Accepted illustration, complete module:

  ```hgl
  module examples.operator_owns

  operator scaled<T>(value: T, by: f64 = 2.0) -> f64

  impl const fn scaled(amount: f64, factor: f64) -> f64 => amount * factor

  impl const fn scaled(amount: i64, factor: f64 = 3.0) -> f64 => factor

  test names {
      assert scaled(value: 1.0, by: 4.0) == 4.0
      assert scaled(by: 4.0, value: 1.0) == 4.0
  }

  test defaults {
      assert scaled(1.0) == 2.0
      assert scaled(1) == 3.0
  }
  ```

  A call names `value` and `by`, the operator's names, though the
  candidates write `amount` and `factor`. `scaled(1.0)` is 2.0: its
  candidate writes no default and takes the operator's. `scaled(1)` is
  3.0, its candidate's own.

  GEN-4d. **Who may declare a candidate.** A candidate is declared only in
  the library or the project that declares its operator, or one of the
  types that its signature names. So no other project changes what
  `a > b` means for two `f64`.

  1. A candidate declared anywhere else rejects where it is declared.
     GEN-49 proposes which types of a signature count, and GEN-50 the code.
  2. What counts is the library or the project, and not the module: one
     module may declare the operator, a second the type and a third the
     candidate. In a project that holds libraries, a module of a library
     counts with that library alone: neither another library there nor the
     project declares for it. Every other module counts with the whole
     project, its libraries included. Which modules a library or a project
     holds is build metadata, and no source states it.
  3. An application's file declares no candidate (UNIT-14). A module's file
     given alone counts as it does in its project, and is a project of its
     own where it belongs to none.
  4. The language's own types are core's: the scalars, the collections,
     the tuples, the windows, `any`, `atomic`, `delta`, `result`, `error`
     and the like. So are the operators and the types of the prelude
     (UNIT-11).
  5. This holds of every candidate: of an operator, a `dispatch` and a
     `mesh`, value and temporal, a native one, and one that a test declares
     (TST-1). What a test declares counts with its module.
  6. One that may be declared so can still reject beside a `final` candidate
     of another library or project (GEN-52).

  Accepted illustration, three complete modules of one project. Conformance
  planned:

  ```hgl
  module examples.price_rule

  export operator price<T>(what: T) -> f64
  ```

  ```hgl
  module examples.price_bond

  export struct Bond { face: f64 }
  ```

  ```hgl
  module examples.price_of_bond

  use examples.price_rule::{price}
  use examples.price_bond::{Bond}

  impl const fn price(what: Bond) -> f64 => what.face

  test one_project {
      assert price(Bond(face: 100.0)) == 100.0
  }
  ```

  The third module declares neither `price` nor `Bond`, and its project
  declares both. In a project that declares neither, it rejects at its
  candidate.

  Accepted illustration, two complete modules, each of a library of its
  own, and neither of that of `examples.price_rule` ([GEN-4d](#rules)).
  Conformance planned:

  ```hgl
  module examples.loans

  export struct Loan { due: f64 }
  ```

  ```hgl
  module examples.loan_prices

  use examples.price_rule::{price}
  use examples.loans::{Loan}

  struct HeldLoan { loan: Loan }

  impl const fn price(what: HeldLoan) -> f64 => what.loan.due

  test wrapped {
      assert price(HeldLoan(loan: Loan(due: 7.0))) == 7.0
  }
  ```

  The operator is of one library and the `Loan` of a second. The third
  puts a type of its own around the `Loan`, and may price that. The same
  holds where one project has all three libraries.

  Accepted illustration, complete module, of no library, in a project that
  holds the libraries of `examples.price_rule` and `examples.loans`
  ([GEN-4d](#rules)). Conformance planned:

  ```hgl
  module examples.desk_prices

  use examples.price_rule::{price}
  use examples.loans::{Loan}

  impl const fn price(what: Loan) -> f64 => what.due

  test whole_project {
      assert price(Loan(due: 7.0)) == 7.0
  }
  ```

  The module counts with the whole project, which declares both `price` and
  `Loan` in its libraries. An application of that project may not declare
  the same candidate (UNIT-14).

  Deliberate rejections, bounded fragment, in the module
  `examples.loan_prices` ([GEN-4d](#rules)), each where it is declared;
  core's
  [OPS-3](https://github.com/hhenson/hgl_core/blob/main/spec/scalar-operators.md#contract)
  declares `CmpResult` and its members. Conformance planned:

  ```hgl
  impl const fn compare_(lhs: f64, rhs: f64) -> CmpResult => .less
  impl const fn and_{flip: bool}(lhs: bool, rhs: bool) -> bool => (lhs && rhs) != flip
  impl const fn price(what: Loan) -> f64 => what.due
  ```

  The first two are of core's operators for core's types, and an option
  changes nothing of that. The third joins the operator of one library and
  the type of another, and `HeldLoan` is the way to do it.

  Codes, each with its primary location:

  - `impl.unknown_operator`: a candidate that names no operator, no `dispatch`
    and no `mesh`; the name.

- **GEN-5.** A call of an [operator](#terms) selects exactly one of its
  [candidates](#terms). The steps below drop each candidate the call
  cannot use and rank the rest; the call selects the one that is left
  when every step has been applied. A candidate that A6 alone drops
  still takes part in one rank step (GEN-5i).

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.candidate_selection

  operator pick<T>(value: T) -> str

  impl const fn pick(value: i64) -> str => "i64"
  impl const fn pick(value: i64?) -> str => "i64?"
  impl const fn pick(value: str) -> str => "str"

  test selected {
      assert pick(1) == "i64"
      assert pick("a") == "str"
  }

  test none_admits {
      # expect-error(operator, "operator.no_candidate")
      assert pick(true) == "bool"
  }
  ```

  For `pick(1)`, A5 drops the `str` candidate, and R5 ranks the `i64`
  candidate above the `i64?` one, which would [widen](#terms) the
  argument. For `pick(true)` A5 drops all three, and the call rejects
  where it is compiled.

  The steps apply in their order:

  1. A1 to A6 say which candidates the call [admits](#terms), each
     judged on its own. A candidate that fails one is none for the call,
     and takes no part in a later step, but as GEN-5i says of one that
     A6 alone excludes.
  2. R1 to R8 rank those admitted. Each is applied to the candidates the
     steps before it left, and discards each one that another
     [outranks](#terms) (GEN-5e), but at R6 where they do so in a circle
     (GEN-41).
  3. Exactly one candidate is selected. Where the steps leave none the
     call rejects (`operator.no_candidate`), but where the order test
     gives it another code (GEN-44b), or else A2 does (GEN-5b), or else
     ERR-5 does. That is where exactly one candidate would be admitted, by
     one choice of the operands to take the T of (ERR-15), if ERR-5 let the
     failure of each `result` operand be raised, and R3 would leave it: the
     code is `result.propagation_type`, the narrower condition (ERR-1), at
     each operand read against ERR-5. Where R3 would discard it for a
     candidate that its conditions alone exclude (GEN-5i), the failure type
     is not the reason that the call has none, and the code stays
     `operator.no_candidate`. Where more than one candidate or choice
     would be, GEN-58 proposes the code and its place. Where the steps
     leave more than one candidate the call is ambiguous
     (`operator.ambiguous`).
  4. Library membership and registration order grant no priority. No
     other rule orders candidates: each cites a step here.
  5. Where the operator's own declaration has a named pack that shares a
     function's type pack, the names the call gives that pack are
     checked before A1. They are the names left once those that the
     operator takes itself, its candidates' options among them, are
     taken out (FN-8e, condition 6). A call that fails there
     drops no candidate: it rejects with the code of
     [FN-8e](functions-and-phases.md#rules). GEN-57 proposes a
     step before this one where a candidate is `final`. Where a candidate's
     declaration shares the type pack and the operator's does not, the
     same check is part of A3 for that candidate, which is dropped only
     where the names fail it.

  | Step | A candidate is admitted where | Detail |
  | --- | --- | --- |
  | A1 | The candidate is one the call's setting takes | GEN-5a |
  | A2 | It is no [value candidate](#terms) that marks a parameter `var`, where an argument is a [connection](#terms), and no temporal one that marks it for a place that holds an ordinary value | GEN-5b |
  | A3 | The call's arguments, [options](#terms) and omissions bind its parameters | GEN-6; FN-17 for a parameter of function type |
  | A4 | It gives the [requested output](#terms) | GEN-5c |
  | A5 | Each argument fits its parameter | GEN-5d |
  | A6 | Its [conditions](#terms) hold: the operator's `requires` and the candidate's own. One of `lt_`, `le_`, `gt_` or `ge_` passes the order test too | GEN-3, GEN-6, GEN-16; GEN-44a for the order test |

  | Step | A candidate outranks another where | Detail |
  | --- | --- | --- |
  | R1 | It takes the T of fewer `result` operands (ERR-15) | GEN-5f |
  | R2 | It reads an [inline sequence](#terms) as the list its entries make where the other re-reads it as the fixed-size list a type parameter another argument decided gives it | GEN-5g |
  | R3 | It takes every [integer literal](#terms) as an `i64` where the other takes one as an `f64` | GEN-5h, GEN-5i, GEN-5j |
  | R4 | It takes every `T?` operand [whole](#terms) where the other [reads](#terms) the T of one (ERR-12) | GEN-5k |
  | R5 | It takes an argument as the type it is where the other widens it, makes it a success or wires it into an `atomic`, or widens a connection of T to a `T?` where the other makes it a success, or widens an ordinary value where the other wires it into an `atomic` | GEN-5l, GEN-5m |
  | R6 | Its parameter types are structurally more specific (GEN-12) | GEN-5n |
  | R7 | Among candidates that differ only in which integer literals they take as an `f64`, it takes as an `f64` every literal they differ in | GEN-5h |
  | R8 | It matches the call directly where the other is [lifted](#terms), or the reverse in [value code](#terms) | GEN-5o |

  GEN-5a. **The call's setting (A1).** Where a call is written decides
  whether it selects among the value candidates alone or
  among the [temporal candidates](#terms) too.

  | The call is written in | It selects among | And |
  | --- | --- | --- |
  | A value function or a runtime body | The value candidates | |
  | A test's or an application's value code (TST-3, UNIT-14) | All of them | A temporal candidate it selects rejects |
  | [Composition](#terms) | All of them | A value candidate it selects for temporal arguments is lifted (FN-6) |

  A candidate that a test declares is among them only for a call that a test
  makes or reaches, and for none that works out a module's constant (TST-1).

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.selection_setting

  operator doubled<T>(value: T) -> T

  impl const fn doubled(value: i64) -> i64 => value * 2
  impl fn doubled(value: f64) -> f64 => value * 2.0

  const fn twice(n: i64) -> i64 => doubled(n)

  fn wired_count(count: i64) -> i64 => doubled(count)

  fn wired_price(price: f64) -> f64 => doubled(price)

  test value_and_composition {
      assert twice(21) == 42
      assert eval wired_count(count: [1, 2]) == [2, 4]
      assert eval wired_price(price: [1.5]) == [3.0]
  }

  const fn half_twice(x: f64) -> f64 {
      # expect-error(operator, "operator.no_candidate")
      return doubled(x)
  }

  test temporal_in_value_code {
      # expect-error(function-kind, "call.role")
      assert doubled(1.5) == 3.0
  }
  ```

  `twice` is a value function, so `doubled(n)` selects among the value
  candidates, and `doubled(x)` in `half_twice` finds none for an `f64`.
  In composition, `doubled(count)` selects the value candidate and lifts
  it, and `doubled(price)` selects the temporal one. In the test's value
  code `doubled(1.5)` selects the temporal candidate, and rejects.

  GEN-5b. **`var` marks (A2).** A candidate that marks a parameter `var`
  assigns the place it is given (FN-15). This step drops such a
  candidate in the two cases below, and in no other.

  1. A value candidate that marks a parameter `var` is not lifted
     (FN-15): where any argument of the call is a connection
     it is no candidate, and the call selects among the others.
  2. A temporal candidate that marks one, of `setitem_` or `setattr_`
     (GEN-21), is none where the place given it holds an ordinary value,
     in composition and in value code alike.
  3. Where that leaves none, an assignment into a connection, or one
     with no connection argument, rejects with `operator.no_candidate`
     (GEN-21), and any other call as FN-15 has it
     (`connection.as_constant`).
  4. The mark excludes no candidate otherwise. One given what is no
     place or what is read-only, a literal or a `let`, is admitted and
     ranked as any other, and the call rejects where it is the one
     selected (FN-15; `argument.place`, `binding.immutable`).

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.selection_var_mark

  operator bump<T>(value: T) -> i64

  impl const fn bump(var value: i64) -> i64 {
      value += 1
      return 1
  }
  impl const fn bump<T>(value: T) -> i64 => 2

  test place {
      var n = 5
      bump(n)
      assert n == 6
  }

  test literal_is_no_place {
      # expect-error(type, "argument.place")
      assert bump(5) == 1
  }

  test let_is_read_only {
      let n = 5
      # expect-error(name, "binding.immutable")
      assert bump(n) == 1
  }
  ```

  `bump(n)` selects the first candidate, the concrete one (R6), and
  assigns `n`. `bump(5)` and `bump(n)` for a `let` select it too, by
  condition 4, and reject: neither falls back to the second candidate.
  Bounded fragment, in composition: with
  `fn through(count: i64) -> i64 => bump(count)` in that module, `count`
  is a connection, condition 1 drops the first candidate, and
  `eval through(count: [5])` gives `[2]`.

  GEN-5c. **The requested output (A4).** Where a call asks for a type of its
  result, a candidate is admitted only where its result meets it.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.selection_by_output

  operator parsed<T>(text: str) -> T

  impl const fn parsed(text: str) -> i64 => 7
  impl const fn parsed(text: str) -> str => text

  test by_output {
      let n: i64 = parsed("a")
      let s: str = parsed("a")
      let written = parsed<i64>("a")
      assert n == 7
      assert s == "a"
      assert written == 7
  }

  test no_output {
      # expect-error(operator, "operator.no_candidate")
      let b: bool = parsed("a")
  }
  ```

  Both candidates take a `str`. The place of `n` asks for an `i64` and that of
  `s` for a `str`, and `parsed<i64>` asks by what it writes: each admits one
  of the two. None gives a `bool`.

  The call asks by the generic arguments it writes (GEN-8), then by what its
  place expects (GEN-2); an operator given as a function is asked for the
  function type's result (FN-17).

  1. Candidates are matched against the requested output before their inputs,
     but for what only the inputs decide of a struct without a name in the
     result: its known fields are matched, and bind, before the inputs, and
     the whole list of its fields after them (TYPE-26d, condition 5).
  2. **An ordinary value.** Where the candidate's call gives an ordinary
     value:
     - One that gives `result<T, error>` meets a requested T or `T?` as one
       that gives T does, and its call takes the form the place expects
       (ERR-15): the place does not choose between them.
     - One that gives `T?` meets a requested T the same way, and its result is
       read there (ERR-12).
  3. **A connection.** Where the candidate's call gives a connection, the
     candidate being temporal or lifted, its result meets the request as
     ERR-15's table has a connection taken. With T not nullable:
     - One that gives `T?`, `result<T, error>` or `result<T?, error>` meets no
       request for a T.
     - One that gives either `result` meets a request for `T?`, so a
       `result<i64?, error>` meets an `i64?`.
     - One that gives a T meets a request for `T?` or `result<T, error>`.
     - One that gives `T?` also meets a request for `result<T?, error>`.

     The request changes no option (EXPR-12).
  4. **A guaranteed T.** Where the operator declares `result<T, error>` and
     the candidate guarantees its T (GEN-6), the candidate meets a request for
     the complete result: the call gives a success containing the candidate's
     value.
  5. **A result that a `requires` lists.** Where the operator's result is a
     type parameter that the call does not write, and a `requires` lists what
     it can be by types that the call writes, as `O in {T, result<T, error>}`
     does, the call asks for one of the types so listed (GEN-1a).
     - A candidate's result that is not a type parameter alone is matched with
       them in the order written, and the first that it can be, that type
       itself, binds its generic parameters. `rolling_window<V, Max, Min>`
       asked for a `rolling_window<f64, 3>` has 3 for Max and for Min
       (TYPE-11), and `result<X, error>` asked for an `i64?` or a
       `result<i64?, error>` has `i64?` for X. One that can be none of them is
       not admitted.
     - A type parameter alone is what the arguments make it, and where they
       say nothing of it, the first type listed with which the candidate's
       `requires` holds.
     - The call's result is the one the candidate gives: to ask for a T reads
       no `result<T, error>`.
  6. **A call given to a value function.** Where the call is given for a
     parameter of a value function or of a value candidate, and the
     candidate's call gives a connection:
     - What the place expects is asked, as condition 3 has it, of the value
       that lifting passes (FN-12): of an `atomic<S>` as its S and of a window
       as its `list<V>`, each at any depth but inside the argument of a
       `delta`.
     - What the call writes is asked of the connection itself.
     - A type parameter that the place binds (GEN-2b, GEN-11a) is the type so
       bound, and a candidate that gives an `atomic` or a window for it does
       not meet the request.
     - One that the place does not bind is what the call, its arguments or the
       candidate's result makes it.

  Accepted illustration, complete module:

  ```hgl
  module examples.selection_output

  operator checked(value: i64) -> result<i64, error>

  impl const fn checked(value: i64) -> result<i64, error> {
      if value < 0 { return err(error(message: "negative")) }
      return ok(value)
  }

  operator half(value: i64) -> i64?

  impl const fn half(value: i64) -> i64? => if value % 2 == 0 { value // 2 } else { null }

  operator scaled(value: i64) -> result<i64, error>

  impl const fn scaled(value: i64) -> i64 => value * 2

  test output {
      let v: i64 = checked(3)
      let m: i64? = checked(-3)
      let r: result<i64, error> = checked(-3)
      assert v == 3
      assert m == null
      assert is_err(r)
      let h: i64 = half(4)
      assert h == 2
      let whole: result<i64, error> = scaled(2)
      assert is_ok(whole)
  }
  ```

  - The one candidate of `checked` meets an `i64`, an `i64?` and the result
    itself (condition 2). `half(4)` meets an `i64`, and is read (condition 2).
  - `scaled` gives an `i64` and meets a request for the result (condition 4).

  Accepted illustration and deliberate rejection, complete module, a nullable
  output (condition 3):

  ```hgl
  module examples.selection_nullable_output

  operator half(value: i64) -> i64?

  impl const fn half(value: i64) -> i64? => if value % 2 == 0 { value // 2 } else { null }

  fn outcome(count: i64) -> result<i64?, error> => half(count)

  fn required(count: i64) -> result<i64, error> {
      # expect-error(operator, "operator.no_candidate")
      return half(count)
  }

  test output {
      assert eval outcome(count: [4, 3]) == [ok(2), ok(null)]
  }
  ```

  In composition `half(count)` gives a connection of `i64?`. It meets the
  request for a `result<i64?, error>`: 4 gives a success holding 2, and 3 one
  holding null. It meets none for a `result<i64, error>`, whose payload cannot
  be null. Conformance planned.

  Accepted illustration and deliberate rejection, complete module, a result
  that a `requires` lists and one that is lifted (conditions 5 and 6):

  ```hgl
  module examples.selection_lifted_output

  operator recent<V>(value: V) -> rolling_window<V, 3>

  impl fn recent<V>(value: V) -> rolling_window<V, 3> {
      when { return value }
  }

  operator turned<T, V, O>(value: V) -> O
      requires O in {T, result<T, error>}

  impl fn turned<V, Max, Min>(value: V) -> rolling_window<V, Max, Min> {
      when { return value }
  }

  operator kept<T, V, O>(value: V) -> O
      requires O in {T, result<T, error>}

  impl fn kept<V>(value: V) -> V => value

  operator same<T>(value: T) -> T

  impl fn same<T>(value: T) -> T => value

  const fn total(prices: list<f64>) -> f64 => prices[0] + prices[1] + prices[2]

  const fn size(prices: list<f64>?) -> i64 => if prices == null { 0 } else { len(prices) }

  const fn entries(book: dict<str, list<f64>>) -> i64 => len(book)

  fn declared(price: f64) -> f64 => total(recent(price))

  fn written(price: f64) -> f64 => total(turned<rolling_window<f64, 3>>(price))

  fn bound(price: f64) -> f64 {
      let window = turned<rolling_window<f64, 3>>(price)
      return total(window)
  }

  fn outcome(count: result<i64, error>) -> result<i64, error> {
      let whole = kept<i64>(count)
      return whole
  }

  fn stated(window: rolling_window<f64, 3>) -> f64 => total(same<rolling_window<f64, 3>>(window))

  fn inside(book: dict<str, atomic<list<f64>>>) -> i64 =>
      entries(kept<dict<str, atomic<list<f64>>>>(book))

  fn nullable(window: rolling_window<f64, 3>) -> i64 => size(same(window))

  fn unsaid(window: rolling_window<f64, 3>) -> f64 {
      # expect-error(operator, "operator.no_candidate")
      return total(same(window))
  }

  test lifted_output {
      assert eval declared(price: [1.0, 2.0, 3.0, 7.0]) == [_, _, 6.0, 12.0]
      assert eval written(price: [1.0, 2.0, 3.0, 7.0]) == [_, _, 6.0, 12.0]
      assert eval bound(price: [1.0, 2.0, 3.0, 7.0]) == [_, _, 6.0, 12.0]
      assert eval outcome(count: [ok(1), ok(2)]) == [ok(1), ok(2)]
  }
  ```

  `total` takes a `list<f64>`.

  - The signature of `recent` writes the window, and in `written` the call
    does: each gives a connection whose value is that list (condition 6).
  - In `bound` the place of `window` expects no type, and what the call writes
    says the candidate's V, Max and Min (condition 5).
  - In `outcome` the candidate gives its V, which the argument decides:
    `whole` is a `result<i64, error>`, the second type listed.
  - In `stated` the call writes the T of `same`, and in `inside` that of
    `kept`, whose value `entries` takes (condition 6).
  - In `nullable` the argument decides it, since a nullable place does not
    (GEN-11a), and T is the window.
  - In `unsaid` the place makes T a `list<f64>`, which `window` does not fit.

  Conformance planned.

  GEN-5d. **How an argument fits (A5).** A candidate is admitted only where
  each argument of the call fits its parameter. An argument fits as the rule
  that owns its form says; this step adds no form.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.selection_fits

  abstract struct Shape {
      name: str
  }

  struct Round : Shape {
      radius: f64
  }

  operator label<T>(value: T) -> str

  impl const fn label(value: i64?) -> str => "nullable"
  impl const fn label(value: Shape) -> str => "shape"
  impl const fn label(value: f64) -> str => "f64"
  impl const fn label<T, const N: i64>(value: list<T, N>) -> str => "sized list"

  test fits {
      let n: i64 = 3
      assert label(n) == "nullable"
      assert label(Round(name: "r", radius: 1.0)) == "shape"
      assert label(1.5) == "f64"
      assert label([1, 2]) == "sized list"
  }

  test no_fit {
      # expect-error(operator, "operator.no_candidate")
      assert label("a") == "str"
  }
  ```

  An `i64` fits `i64?` and a `Round` fits `Shape`, each widened. `1.5` fits as
  the `f64` it is, and `[1, 2]`, written out, from its parameter's type. A
  `str` fits no parameter here.

  1. The forms a later step names are these:

  | Form | What fits | By |
  | --- | --- | --- |
  | As the type it is | An argument, to a parameter of its type. Condition 4 has the lists | TYPE-10, GEN-2b |
  | [Widened](#terms) | One of five: an argument, to a `T?`; a delta, to the delta of the nullable; a `tuple<delta<A>?, delta<B>?>`, to the `delta<tuple<A, B>>`; an argument, to a struct its type inherits from; an argument, to `any` | TYPE-14, TYPE-16, TYPE-3, TYPE-8 |
  | [Read](#terms) | An ordinary `T?`, as its T; an ordinary `result<T, error>`, as its `T?`; an ordinary `result<T, E>`, as its T, where E is the function's own in a value function that gives a `result<U, E>`, and `error` elsewhere; a read that is checked when it runs, in the form the parameter expects | ERR-12, ERR-15, ERR-5, ERR-14 |
  | Taken as a nullable | A connection of `result<T, error>` or of `result<T?, error>`, to a `T?`, T not nullable | ERR-15 |
  | Made a success | A connection of T, to a `result<T, error>`, or of `T?`, to a `result<T?, error>`, T not nullable | ERR-15 |
  | Wired into an `atomic` | In composition, an ordinary V, to an `atomic<V>`, as the constant it is | FN-3, TYPE-5 |
  | From its parameter's type | What the expected type contextualizes: a literal, a constructor, an enum member written `.member`, or a tuple or a collection written out. An integer literal so fits an `f64` (R3) | EXPR-5, EXPR-8, EXPR-9, TYPE-5, TYPE-7 |
  | As lifting passes it | In composition, a connection given to a value candidate: its value, as condition 7 has it | FN-6, FN-11, FN-12, TYPE-9, TYPE-11, GEN-2b |

  2. **A connection.** Between the types of ERR-15's table a connection fits a
     parameter, temporal or lifted, only as that table has it.
  3. **An ordinary value.** It fits as a value does. One evaluated where the
     graph is built is among them.
  4. **A list of a fixed size**, an ordinary value or a connection, fits a
     declared sized list pattern, `list<T, N>`, and a declared unsized one,
     `list<T>`, alike. A parameter an argument decided takes that type alone
     (GEN-2b). For a `var` parameter of type `list<T>` it fits here too, and
     the call rejects where that candidate is selected (FN-15a; GEN-5b,
     condition 4).
  5. **What R5 compares.** The five of the second row are the widenings R5
     compares. To make a success, in either of its two conversions, is none of
     the five, and neither is to wire into an `atomic`.
  6. **What R1 counts.** Where a connection is taken as a nullable no payload
     is read; R1 counts it with the reads.
  7. **As lifting passes it.** A value candidate is given the connection's
     value:
     - An `atomic<S>` as its S, and a window as the list it reads as.
     - Each of the two at any depth of its type but inside the argument of a
       `delta`, so that a `dict<str, atomic<Order>>` fits a
       `dict<str, Order>`.
     - A type parameter the argument decides is decided from the value passed:
       T of a `dict<str, T>` is `Order` there.
  8. **An unsized list in a `?`.** A declared unsized list keeps what it takes
     where the parameter's type puts it in a `?` (TYPE-15). This is of an
     argument, an ordinary value or a connection, and of a parameter's
     default.
     - A `list<i64, 2>` is widened to a declared `list<i64>?` and to a
       `list<T>?`, T being `i64`.
     - A `list<i64, 2>?` fits each of them as the type it is: it is that list
       or null (TYPE-14), and each fits.
     - An ordinary `list<i64, 2>?` given to a declared `list<i64>` is read
       (ERR-12), and what is read fits.
  9. **A sized list read as an unsized one.** A node or a graph given a
     connection of a `list<f64, 2>` for its `list<f64>` reads it as the
     `list<f64>` it declares.
     - A read of it whole requires its `valid` and no more, and a position
       with no value reads as TIME-1's table has it.
     - A lifted function waits by the connection it is given, and so is
       invoked only while that list is all valid (FN-12).
  10. **A struct read as its parent.** So it is with a connection of a `Round`
      given for a `Shape`: a node has the fields of `Shape` alone, and a graph
      and a lifted function have the `Round` (TIME-9a).
  11. **A delta converted to `str`.** For a conversion to `str`, a candidate
      whose operand parameter resolves to `delta<V?>` or `delta<atomic<W?>>`
      is eligible only if the operand already has that delta type after
      TYPE-16 resolution.
      - Determine the operand's type before applying any context from that
        candidate.
      - Widening under TYPE-14 or
        [TYPE-16g](types-and-values.md#agreed-temporal-shapes) must not create
        the delta for admission, even for a sole candidate.
  12. **Beside a `final` candidate.** GEN-57 proposes that no candidate
      outside it takes part in a call that it holds.

  Accepted illustration and deliberate rejections, complete module, the
  failure type of an operand (GEN-5, condition 3; ERR-5). Conformance
  planned:

  ```hgl
  module examples.selection_failure_type

  operator twice<T>(value: T) -> i64

  impl const fn twice(value: i64) -> i64 => value * 2

  const fn same_failure(r: result<i64, str>) -> result<i64, str> => ok(twice(r))

  const fn other_failure(r: result<i64, error>) -> result<i64, str> {
      # expect-error(type, "result.propagation_type")
      return ok(twice(r))
  }

  const fn other_value(r: result<str, str>) -> result<i64, str> {
      # expect-error(operator, "operator.no_candidate")
      return ok(twice(r))
  }

  operator nth<R, N>(r: R, n: N) -> i64

  impl const fn nth<const fast: bool = false>(r: i64, n: i64) -> i64 requires fast == true => n
  impl const fn nth(r: i64, n: f64) -> i64 => r

  const fn real_given(r: result<i64, str>) -> i64 {
      # expect-error(type, "result.propagation_type")
      return nth(r, 1.0)
  }

  const fn literal_given(r: result<i64, str>) -> i64 {
      # expect-error(operator, "operator.no_candidate")
      return nth(r, 1)
  }
  ```

  In `other_failure` the candidate would take the `i64` of `r`, but for
  its failure, an `error` where the function's is a `str`: the error is at
  `r`. In `other_value` no candidate takes a `str`, whatever the failure:
  the error is at `twice`. In `real_given` the failure of `r` alone keeps
  the second candidate of `nth` out. In `literal_given` the first would
  discard it at R3 though the failure were raised (GEN-5i), so the error is
  at `nth`.

  Accepted illustration and deliberate rejection, complete module, a
  connection of a nullable made a success:

  ```hgl
  module examples.selection_nullable_fits

  operator told<T>(value: T) -> str

  impl const fn told(value: result<i64?, error>) -> str {
      return if is_ok(value) { "a success" } else { "a failure" }
  }

  operator strict<T>(value: T) -> str

  impl const fn strict(value: result<i64, error>) -> str => "a success"

  operator either<T>(value: T) -> str

  impl const fn either(value: i64?) -> str => "as it is"
  impl const fn either(value: result<i64?, error>) -> str => "a success"

  fn wrapped(price: i64?) -> str => told(price)

  fn refused(price: i64?) -> str {
      # expect-error(operator, "operator.no_candidate")
      return strict(price)
  }

  fn exact(price: i64?) -> str => either(price)

  test fits {
      assert eval wrapped(price: [5, null]) == ["a success", "a success"]
      assert eval exact(price: [5, null]) == ["as it is", "as it is"]
  }
  ```

  `price` fits the parameter of `told`, made a success, and a null is a
  success too. It does not fit that of `strict`, whose payload is an `i64`.
  Both candidates of `either` are admitted, and the one that takes `price` as
  the type it is wins (R5; GEN-5l, condition 1). Conformance planned.

  Accepted declaration fragments, bounded, a sized list in a `?`:

  ```hgl
  const fn maybe(xs: list<i64>?) -> i64 => if xs == null { 0 } else { 1 }

  const fn open<T>(xs: list<T>?) -> i64 => if xs == null { 0 } else { 1 }

  const fn head(xs: list<i64>) -> i64 => xs[0]

  const fn given(xs: list<i64, 2>?) -> i64 => maybe(xs) + open(xs)

  const fn read(xs: list<i64, 2>?) -> i64 => head(xs)
  ```

  For a `two` that is a `list<i64, 2>` holding `[5, 6]`, `given(two)`
  is 2 and `given(null)` is 0: `xs` fits `list<i64>?` and `list<T>?` as
  the type it is. `read(two)` is 5, and `read(null)` fails as it runs
  (`value.null`): the argument is read. Conformance planned.

  Accepted declaration fragments, bounded, an ordinary value wired into
  an `atomic` (GEN-5l, condition 1):

  ```hgl
  struct Quote { bid: f64 }

  abstract struct Base { id: i64 }

  struct Leaf : Base { size: i64 }

  const Q: Quote = Quote(bid: 1.0)

  const L: Leaf = Leaf(id: 1, size: 2)

  operator either<T>(value: T) -> i64

  impl fn either(value: Quote) -> i64 {
      when valid(value.bid) { return 1 }
  }

  impl fn either(value: atomic<Quote>) -> i64 {
      when { return 2 }
  }

  operator beside<T>(value: T) -> i64

  impl fn beside(value: Base) -> i64 {
      when valid(value.id) { return 1 }
  }

  impl fn beside(value: atomic<Leaf>) -> i64 {
      when { return 2 }
  }

  operator within<T>(value: T) -> i64

  impl fn within(value: atomic<Base>) -> i64 {
      when { return 1 }
  }

  impl fn within(value: atomic<Leaf>) -> i64 {
      when { return 2 }
  }

  fn as_it_is() -> i64 => either(Q)

  fn widened() -> i64 => beside(L)

  fn wired() -> i64 => within(L)
  ```

  `either(Q)` selects the candidate that takes `Q` as the `Quote` it
  is, and publishes 1. `beside(L)` selects the one that widens `L` to a
  `Base`, before the one that would wire it into an `atomic<Leaf>`, and
  publishes 1. Both candidates of `within` wire `L` into an `atomic`,
  and the `atomic<Leaf>` one holds it as the type it is: `within(L)`
  publishes 2. Conformance planned.

  Accepted illustrations and deliberate source rejections, bounded value
  fragments (GEN-5d, GEN-16). Assume the ordinary Core text candidates and
  the two nullable-delta candidates from the [Core contract](#core-boundary),
  which require member text for `delta<V>` and `W`, respectively.

  ```hgl
  const fn needs<D>(x: D) -> str requires convert(D) -> str => convert<str>(x)

  const fn as_change(s: str) -> delta<str?> => s

  const fn atomic_text(change: delta<atomic<list<i64>?>>) -> tuple<str, str> =>
      (convert<str>(change), needs(change))
  ```

  | Operand `x` | Text from both `convert<str>(x)` and `needs(x)` |
  | --- | --- |
  | `delta<str?>(value: "a")` | `delta<str?>(value: "a")` |
  | `delta<str?>()` | `delta<str?>()` |
  | `delta<date?>()` | `delta<date?>()` |
  | `delta<atomic<list<i64>?>>(value: [1, 2])` | `delta<atomic<list<i64>?>>(value: [1, 2])` |
  | `delta<atomic<list<i64>?>>()` | `delta<atomic<list<i64>?>>()` |
  | `as_change("a")` | `delta<str?>(value: "a")` |
  | An `i64?` holding `7` | `7` |
  | A `list<i64>?` holding `[1, 2]`, or `[1, 2]` written bare | `[1, 2]` |

  The declared result of `as_change` widens `s`, and the declared
  parameter of `atomic_text([1, 2])` widens the list. Both tuple positions
  returned by `atomic_text([1, 2])` contain
  `delta<atomic<list<i64>?>>(value: [1, 2])` as text. Both the `lines` field
  of `delta<Page>` in TYPE-16g and the `updated` entry in
  `delta<list<atomic<list<i64>?>>>(updated: {0: [1, 2]})` widen the list
  to the same delta. The numeric and list text rows use their ordinary
  candidates.

  For each operand below, compilation rejects `convert<str>(x)` with
  `operator.no_candidate` and `needs(x)` with `requires.unmet`.

  | Operand `x` |
  | --- |
  | The literal `"a"`, a `str` parameter, or a `str?` parameter |
  | A parameter declared `delta<str>` (resolves to `str`, TYPE-16a) |
  | A `date?`, `time?`, `datetime?`, or `duration?` parameter, or a `null` bound to a variable of any of those types |

  Both calls on `"a"` also reject with either nullable-delta candidate alone.
  Conformance planned.

  GEN-5e. **How a rank step compares.** R5 and R6 compare two candidates
  one argument or one parameter at a time, and every other rank step
  compares the call whole.

  1. R5 compares one by one the arguments the call gives. R6 compares
     one by one the parameters the operator declares, one the call
     leaves to its default and a pack it gives nothing included
     (GEN-12).
  2. There one candidate outranks another where it is better at one of
     them and worse at none.
  3. Where each is better at one, neither outranks. At R6 both go on.
     At R5 the call is ambiguous there (`operator.ambiguous`), whatever
     a later step would make of them: R6 to R8 are not applied.
  4. A candidate that outranks both ends it.
  5. Where two candidates that R5 leaves widen the same arguments, or
     make the same ones a success, R6 decides between them. One that
     widens a connection of T to a `T?` and one that makes it a success
     are ranked at R5 (GEN-5l).
  6. Every other rank step compares the call whole, as it says. Where R2
     leaves two candidates that cross, the call is ambiguous there in
     the same way (GEN-5g).

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.selection_crossed

  operator both<A, B>(a: A, b: B) -> str

  impl const fn both<T>(a: T, b: any) -> str => "first"
  impl const fn both(a: any, b: i64) -> str => "second"

  operator settled<A, B>(a: A, b: B) -> str

  impl const fn settled<T>(a: T, b: any) -> str => "first"
  impl const fn settled(a: any, b: i64) -> str => "second"
  impl const fn settled(a: i64, b: i64) -> str => "third"

  test third_outranks_both {
      let n: i64 = 1
      assert settled(n, n) == "third"
  }

  test crossed {
      let n: i64 = 1
      # expect-error(operator, "operator.ambiguous")
      assert both(n, n) == "second"
  }
  ```

  In `both(n, n)` the first candidate widens `b` and the second widens
  `a`: each is better at one argument, and the call is ambiguous at R5,
  though R6 would rank the second, the concrete one, above the first.
  The third candidate of `settled` widens neither and outranks both.

  GEN-5f. **Fewer `result` reads (R1).** A candidate that reads fewer
  `result` operands is preferred: an operand it takes whole is not
  read.

  1. Between two candidates that both admit the call, the one that takes
     the T of fewer `result` operands outranks the other (ERR-15).
  2. An operand whose read is checked when it runs takes its form as a
     `result` does (ERR-14), and is counted as one.
  3. The count is of the whole call.
  4. A connection of `result<T, error>` or `result<T?, error>` given as a
     `T?` (GEN-5d) is counted as one, though its payload is not read where
     the graph is built (ERR-15). One given whole is not, to its own
     type or to the nullable of that.

  Accepted illustration, complete module:

  ```hgl
  module examples.selection_result_reads

  operator sum3<A, B, C>(a: A, b: B, c: C) -> str

  impl const fn sum3(a: i64, b: i64, c: result<i64, error>) -> str => "reads two"
  impl const fn sum3(a: result<i64, error>, b: result<i64, error>, c: i64) -> str => "reads one"

  const fn checked(value: i64) -> result<i64, error> => ok(value)

  test fewer_reads {
      let r: result<i64, error> = checked(1)
      assert sum3(r, r, r) == "reads one"
  }
  ```

  Given three `result<i64, error>`, the second candidate takes the T of
  the third alone and outranks the first, which takes the T of the first
  two.

  Accepted illustration, complete module, with the same call in
  composition and in a handler.

  ```hgl
  module examples.connection_selection

  operator cost<A, B>(r: A, p: B) -> i64
  impl const fn cost(r: result<i64, error>, p: i64) -> i64 => 1
  impl const fn cost(r: i64?, p: i64?) -> i64 => 2

  fn wired(x: i64, p: i64?) -> i64 {
      let r: result<i64, error> = ok(x)
      return cost(r, p)
  }

  fn read(x: i64, p: i64?) -> i64 {
      when {
          let r: result<i64, error> = ok(x)
          return cost(r, p)
      }
  }

  test choices {
      assert eval wired([5, 7], [5, null]) == [2, 2]
      assert eval read([5], [5]) == [1]
      assert raises("value.null") { eval read([5], [null]) }
  }
  ```

  In `wired` the first candidate takes an `i64` where `p` is a
  connection of `i64?`, so A5 drops it. The second takes the result as
  its `i64?` and `p` as it is. In `read` both arguments are ordinary
  values and both candidates fit: R1 selects the first, which takes the
  result whole, and its read of `p` fails for a null. Conformance
  planned.

  GEN-5g. **A list as its entries make it (R2).** Brackets written in a
  call are an inline sequence literal. It is a list whatever the
  candidates are (EXPR-9), so a set or a dictionary parameter takes
  none (A5). A type variable alone that nothing has resolved, `value: T`,
  or an `any` takes the list its entries make. What R2 compares is
  whether another argument gives that list its size.

  1. A candidate re-reads a literal when a type parameter that another
     argument decided gives it that argument's fixed-size list
     (GEN-2b): `rhs: T` with `T` a `list<i64, 1>`.
  2. Among the candidates that A1 to A6 admit and R1 left, each taking
     the call's integer literals as its own parameters do, one outranks
     another if it takes a literal as the list its entries make (EXPR-9)
     where the other re-reads it, and re-reads no literal where the
     other takes it as the list its entries make. All such literals of
     the call are compared together.
  3. Candidates that take every literal alike outrank neither, and R3 to
     R8 rank them. Two that cross are both left, and the call is
     ambiguous (`operator.ambiguous`).
  4. A literal that a declared pattern types, `list<T, N>`,
     `list<i64, 2>` or `list<T>`, is no re-reading: it is R6's
     (GEN-5n), and a declared sized and a declared unsized list are
     one reading for conditions 2 and 3.

  Accepted illustration and deliberate rejections of what a literal is,
  complete module:

  ```hgl
  module examples.selection_sequence_reading

  operator choose<T>(items: T) -> str

  impl const fn choose(items: list<i64, 2>) -> str => "list"
  impl const fn choose(items: set<i64>) -> str => "set"

  operator cross<A, B>(a: A, b: B) -> str

  impl const fn cross<T>(a: list<T>, b: set<i64>) -> str => "list, set"
  impl const fn cross(a: set<i64>, b: list<i64>) -> str => "set, list"

  operator keyed<T>(items: T) -> str

  impl const fn keyed(items: list<tuple<str, i64>>) -> str => "list"
  impl const fn keyed(items: dict<str, i64>) -> str => "dictionary"

  operator size<C>(items: C) -> str

  impl const fn size<T>(items: list<T>) -> str => "list"
  impl const fn size<T>(items: set<T>) -> str => "set"
  impl const fn size<K, V>(items: dict<K, V>) -> str => "dictionary"

  operator empty<A, C>(a: A, items: C) -> str

  impl const fn empty(a: i64, items: set<i64>) -> str => "set"
  impl const fn empty(a: f64, items: dict<str, i64>) -> str => "dictionary"

  operator held<T>(items: T) -> str

  impl const fn held(items: any) -> str => "any"
  impl const fn held(items: set<i64>) -> str => "set"

  test brackets {
      assert choose([8, 13]) == "list"
      assert keyed(["a": 1]) == "list"
      assert size([8, 13]) == "list"
      assert size(["a": 1]) == "list"
      assert held([8, 13]) == "any"
  }

  test braces {
      assert choose({8, 13}) == "set"
      assert choose({8, 13, 21}) == "set"
      assert cross([1], {2,}) == "list, set"
      assert cross({1,}, [2]) == "set, list"
      assert keyed({"a": 1}) == "dictionary"
      assert size({8, 13}) == "set"
      assert size({"a": 1}) == "dictionary"
      assert empty(1, {,}) == "set"
      assert empty(1.0, {:}) == "dictionary"
      assert held({8, 13}) == "set"
  }

  test three_values_are_no_list_of_two {
      # expect-error(operator, "operator.no_candidate")
      assert choose([8, 13, 21]) == "set"
  }

  test two_lists {
      # expect-error(operator, "operator.no_candidate")
      assert cross([1], [2]) == "list, set"
  }

  test an_empty_list {
      # expect-error(operator, "operator.no_candidate")
      assert empty(1, []) == "set"
  }
  ```

  No call of `brackets` or `braces` has more than one reading. The three
  rejections each give a list where every candidate that would fit
  otherwise takes a set or a dictionary. Conformance of the rejections
  planned.

  Accepted illustration of conditions 1 to 4, a fragment. Conformance
  planned:

  ```hgl
  operator same<L, R>(lhs: L, rhs: R) -> i64
  impl const fn same<T>(lhs: T, rhs: T) -> i64 => 1
  impl const fn same<L, R>(lhs: L, rhs: R) -> i64 requires !(L == R) => 2

  const fn literals(unsized: list<i64>, short: list<i64, 1>) -> i64 {
      return same(short, [9]) + same([9], short) + same(unsized, short)   # 2 + 2 + 2
  }

  operator shaped<T>(items: T) -> str
  impl const fn shaped(items: list<i64>) -> str => "unsized"
  impl const fn shaped(items: list<i64, 2>) -> str => "sized"

  const fn declared() -> str => shaped([1, 2])   # "sized", by R6 (condition 4)
  ```

  In `same(short, [9])` the first candidate reads `[9]` as the
  `list<i64, 1>` that `short` made `T`, and the second as the
  `list<i64>` its entries make: the second outranks it. In
  `same([9], short)` and `same(unsized, short)` the first argument
  decides `T` and `short` is another type (GEN-2b), so only the second
  is admitted. `same(short, unsized)` gives 2 as well. So does
  `same(members, [9])` for a `members` that is a `set<i64>`: `[9]` is a
  list, which the first candidate does not take. `shaped([1, 2])`
  takes the literal from a declared type in each candidate, so
  R2 does not rank them: R6 selects the sized one.

  GEN-5h. **Integer literals (R3, R7).** The integer literals of a call
  stay the `i64` they are where a candidate takes every one of them so,
  and one is taken as an `f64` (EXPR-5) only where no candidate does.

  1. R3. A candidate that takes each integer literal as the `i64` it is
     outranks one that takes a literal as an `f64`.
  2. A literal's place is the parameter it is given to, or its entry
     or field, at any depth, in a tuple, a collection or a constructor
     written out. A constructor counts where it writes no generic
     arguments and takes them from the type expected (GEN-2e), and so
     does the argument of a call that takes its generic arguments from
     the type its place expects (GEN-2b). A field whose type the
     struct's declaration fixes is no such place: the literal there is
     what the field makes it in every candidate, and R3 does not count
     it. A tuple's entry is a place whatever the candidates make of
     it, since each candidate's parameter gives it its type. The
     literal is taken as an `f64` where its place expects an `f64`, or
     a type
     that GEN-5d widens an `f64` and no `i64` to, an `f64?` among them
     (EXPR-5). Elsewhere it is the `i64` it is, and fits as any `i64`
     does (GEN-5d): as the type it is, or widened, to an `i64?` or an
     `any` among them. R5 compares a widening, and R3 does not.
  3. Whether a literal is taken as an `f64` is settled by the
     candidates' result and parameter types, by A1 to A5 and not by A6:
     where a candidate that gives the requested output takes every
     integer literal as an `i64`, none is taken as an `f64`, and the
     conditions select among the candidates that take every one as an
     `i64`. GEN-5i and GEN-5j say what follows.
  4. R7. Among candidates that tie and differ only in which integer
     literals they take as an `f64`, the one that takes every one of
     them as an `f64` is selected. The literals meant are those the
     tied candidates differ in: a literal that all of them take as an
     `i64`, or all as an `f64`, is not counted.

  Accepted illustration, complete module:

  ```hgl
  module examples.selection_integer_literals

  operator doubled<T>(value: T) -> str

  impl const fn doubled(value: i64) -> str => "i64"
  impl const fn doubled(value: f64) -> str => "f64"

  operator halved<T>(value: T) -> str

  impl const fn halved(value: f64) -> str => "f64"

  operator kept<T>(value: T) -> str

  impl const fn kept(value: i64?) -> str => "i64?"
  impl const fn kept(value: f64) -> str => "f64"

  operator added<A, B>(a: A, b: B) -> str

  impl const fn added(a: i64, b: f64) -> str => "i64, f64"
  impl const fn added(a: f64, b: i64) -> str => "f64, i64"
  impl const fn added(a: f64, b: f64) -> str => "f64, f64"

  operator spread<A, B, C>(a: A, b: B, c: C) -> str

  impl const fn spread(a: i64, b: f64, c: i64) -> str => "i64, f64, i64"
  impl const fn spread(a: f64, b: i64, c: i64) -> str => "f64, i64, i64"
  impl const fn spread(a: f64, b: f64, c: i64) -> str => "f64, f64, i64"

  struct Box<T> { value: T }

  struct Sized<T> {
      scale: f64
      value: T
  }

  const fn boxed<T>(value: T) -> Box<T> => Box(value: value)

  operator label<T>(value: T) -> str

  impl const fn label(value: Box<i64>) -> str => "whole"
  impl const fn label(value: Box<f64>) -> str => "real"
  impl const fn label(value: Sized<i64>) -> str => "whole"
  impl const fn label(value: Sized<f64>) -> str => "real"
  impl const fn label(value: tuple<f64, i64>) -> str => "mixed"
  impl const fn label(value: tuple<f64, f64>) -> str => "both real"

  operator real_box<T>(value: T) -> str

  impl const fn real_box(value: Box<f64>) -> str => "real"

  test literals {
      assert doubled(1) == "i64"
      assert halved(1) == "f64"
      assert kept(1) == "i64?"
      assert added(1, 2) == "f64, f64"
      assert spread(1, 2, 3) == "f64, f64, i64"
      assert label(Box(value: 1)) == "whole"
      assert real_box(Box(value: 1)) == "real"
      assert label(boxed(1)) == "whole"
      assert label(Sized(scale: 1, value: 1)) == "whole"
      assert label((1, 1)) == "both real"
      assert label((1.0, 1)) == "mixed"
  }
  ```

  `doubled(1)` selects `doubled(value: i64)`, and `halved(1)`, where
  there is none, `halved(value: f64)`. `kept(1)` selects
  `kept(value: i64?)`, which takes `1` as an `i64` and outranks the
  `f64` one (condition 2). No candidate of `added` takes
  both literals as an `i64`, so R3 discards none, and R7 selects the one
  that takes both as an `f64`. Every candidate of `spread` takes `3` as
  an `i64`, so they differ in the first two literals alone, and R7
  selects the one that takes both of those as an `f64`.

  `label(Box(value: 1))` selects the `Box<i64>` candidate at R3: the
  literal's place is the field `value`, and that candidate takes it as
  an `i64`. `label(boxed(1))` selects it too. `real_box` has the
  `Box<f64>` candidate alone, and `1` is an `f64` there. The declaration
  of `Sized` fixes `scale` as an `f64`, so only the literal given to
  `value` counts, and R3 selects `Sized<i64>`. In `label((1, 1))` both
  literals count, though the two tuple candidates agree on the first:
  neither takes both as an `i64`, R3 discards none, and R7 selects
  `tuple<f64, f64>`. In `label((1.0, 1))` only the second entry is an
  integer literal, and R3 selects `tuple<f64, i64>`.

  GEN-5i. **A candidate its conditions alone exclude (R3).** A candidate
  that fails A6 and no other step is never selected, but it still
  settles at R3 whether an integer literal is taken as an `f64`. An
  option so does not change what a literal is.

  1. A candidate that A6 alone excludes is still compared at R3, but
     only where it stands with the candidates R1 and R2 left: it takes
     the T of no more `result` operands than they do (R1), and it takes
     each inline sequence literal of the call as they do (R2), as the
     list its entries make or re-read, whether R2 discarded any candidate
     or not.
  2. Where such a candidate takes every integer literal as an `i64` it
     outranks each candidate that takes one as an `f64`, and no other
     (GEN-5h, condition 2). Where the conditions then select none the
     call has no candidate (`operator.no_candidate`).
  3. It outranks nothing at any other step.
  4. A condition that fails does not bring back what R1 or R2 discards.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.selection_option_condition

  operator opt<T>(v: T) -> str

  impl const fn opt<const fast: bool = false>(v: i64) -> str requires fast == true => "i64"
  impl const fn opt(v: f64) -> str => "f64"

  operator cap<T>(v: T) -> str

  impl const fn cap<const strict: bool = false>(v: i64) -> str requires strict == true => "i64"
  impl const fn cap(v: i64?) -> str => "i64?"

  test option_given {
      assert opt{fast: true}(1) == "i64"
  }

  test nullable_is_no_f64 {
      assert cap(1) == "i64?"
  }

  test option_left_out {
      # expect-error(operator, "operator.no_candidate")
      assert opt(1) == "f64"
  }
  ```

  In `opt(1)` the first candidate fails its condition alone. It takes
  `1` as an `i64`, so it outranks the second, which takes it as an
  `f64`, and the call has no candidate (condition 2). In `cap(1)` the
  first candidate fails its condition alone too, but the second takes
  `1` as an `i64`, widened to an `i64?`: R3 discards nothing, and the
  call selects the second. Bounded fragment for condition 4, with `res`
  a `result<i64, error>`:

  ```hgl
  operator k<R, N>(r: R, n: N) -> i64

  impl const fn k<const mode: i64 = 0>(r: i64, n: i64) -> i64 requires mode == 1 => n
  impl const fn k<const mode: i64 = 0>(r: result<i64, error>, n: f64) -> i64 => 0
  ```

  `k{mode: 1}(res, 1)` selects the second at R1, which takes `res`
  whole. `k(res, 1)` selects it too, with `1` an `f64`: the first, which
  A6 excludes there, takes the T of one `result` operand more and is not
  compared.

  GEN-5j. **Which conditions count with the types (R3).** A condition
  on a type is not left to A6 at R3: it is counted with the candidate's
  types, so a candidate it excludes does not take the literal at all.
  GEN-5i is for the other conditions.

  | A condition | At R3 |
  | --- | --- |
  | On a type: a relation between types (`T == U`, `T != U`, `T is S`, `T has S`), a membership, a named operator requirement (GEN-3, GEN-16) or the order test (GEN-44a) | Is counted with the types: a candidate whose condition on a type forbids the `i64` does not take the literal as one, and is not compared |
  | On a generic value parameter that a parameter's type writes or that the result type writes where the call states the result type. A list's size (`N == 2` for `xs: list<i64, N>` or `-> list<f64, N>`) or a struct's value argument (`K == 2` for `x: Grid<K>`) is part of the type (TYPE-10, GEN-13c). The argument's type or the requested result type fixes it (GEN-5c.1) | Is counted with the types too: a candidate whose condition forbids the size, or the value argument, of the type given does not take the call's literals at all, and is not compared |
  | On an option (GEN-6), or quantified over a pack or over a struct's fields (GEN-10) | Is not counted with them: GEN-5i applies |

  Where the call asks for no result type, the request fixes no size
  (GEN-5c). GEN-2 says how the size is resolved.

  Accepted illustration, complete module:

  ```hgl
  module examples.selection_type_condition

  operator dbl<T>(v: T) -> T

  impl const fn dbl<T>(v: T) -> T requires T in {str} => v
  impl const fn dbl(v: f64) -> f64 => v * 2.0

  operator sized<T>(xs: T) -> str

  impl const fn sized<const N: i64>(xs: list<i64, N>) -> str requires N == 2 => "pair"
  impl const fn sized(xs: list<f64>) -> str => "reals"

  struct Grid<const K: i64> { cell: i64 }

  operator grid<T, U>(x: T, n: U) -> str

  impl const fn grid<const K: i64>(x: Grid<K>, n: i64) -> str requires K == 2 => "two"
  impl const fn grid<const K: i64>(x: Grid<K>, n: f64) -> str => "real"

  operator fill<T, R>(x: T) -> R

  impl const fn fill<const N: i64>(x: i64) -> list<f64, N>
      requires N == 2 => [0.0, 0.0]
  impl const fn fill(x: f64) -> list<f64, 3> => [x, x, x]

  const fn filled() -> list<f64, 3> => fill(1)

  test type_condition {
      assert dbl(1) == 2.0
      assert dbl("a") == "a"
      assert sized([1, 2]) == "pair"
      assert sized([1, 2, 3]) == "reals"
      assert grid(Grid<2>(cell: 0), 1) == "two"
      assert grid(Grid<3>(cell: 0), 1) == "real"
      assert filled() == [1.0, 1.0, 1.0]
  }
  ```

  The first candidate's membership forbids an `i64`, so it is not
  compared at R3, and `dbl(1)` selects the second: `1` is an `f64`.
  Compare `opt(1)` in GEN-5i, where the condition is on an option.
  `N == 2` is on the size of `xs`'s type: for `[1, 2, 3]` the first
  candidate of `sized` is not compared at R3, and the literals are each
  an `f64`, as they are beside a candidate that writes
  `xs: list<i64, 2>`. `K == 2` is on the value argument of `x`'s type:
  for a `Grid<3>` the first candidate of `grid` is not compared, and
  `1` is an `f64`.

  In `filled`, `fill(1)` asks for `list<f64, 3>`. That fixes N at 3
  before the inputs are matched (GEN-5c.1). `N == 2` excludes the
  first candidate, so `1` is an `f64` and `filled()` gives `[1.0, 1.0, 1.0]`.
  Conformance planned.

  GEN-5k. **A `T?` taken whole (R4).** A candidate that takes every
  nullable operand of the call as it is is preferred to one that reads
  any of them; a read fails on a null (ERR-12). Between two that each
  read one, this step prefers neither.

  1. A candidate that takes every `T?` operand whole, as the
     type it is or widened, outranks one that reads the T of one.

  Accepted illustration, complete module:

  ```hgl
  module examples.selection_nullable_whole

  operator same<A, B>(a: A, b: B) -> str

  impl const fn same<T>(a: T, b: T) -> str => "whole"
  impl const fn same(a: i64, b: i64) -> str => "read"

  const fn maybe(value: i64) -> i64? => value

  test whole {
      let x: i64? = maybe(1)
      let y: i64? = null
      assert same(x, y) == "whole"
      assert same(1, 2) == "read"
  }
  ```

  `same(x, y)` for two `i64?` selects the first candidate, with T an
  `i64?`, and reads neither, though the second is concrete (R6).

  GEN-5l. **An exact match (R5).** An exact match is the best match: a
  candidate that takes an argument as its own type is preferred to one
  that widens it.

  1. A candidate that takes an argument as the type it is outranks one
     for which the argument is widened, by one of the five widenings of
     GEN-5d, or made a success. One that widens a connection of T to a
     `T?` outranks one that makes it a success. In composition, one
     that takes an ordinary value as the type it is, or widens it,
     outranks one that wires it into an `atomic` (GEN-5d), and two that
     wire it are compared by what each `atomic` holds, the value as the
     type it is or widened.
  2. A tuple, a collection or a constructor that writes no generic
     arguments (EXPR-8, EXPR-9, GEN-2e), written out in the call, is
     compared so too, whatever type it has with none expected: a
     candidate whose parameter takes it with no widening outranks one
     whose parameter takes it only by one. Its entries, at any depth,
     are compared one by one as arguments are (GEN-5e), a constructor's
     entries being the values its fields are given: it is taken with no
     widening only where no entry is widened.
  3. Nothing else is a widening here: not a sized list an unsized
     pattern takes (R6), an integer literal taken as an `f64` (R3, R7),
     an operand that is read (R1, R4), or a connection of
     `result<T, error>` or `result<T?, error>` given as a `T?` (R1). A
     result given whole to its own nullable is widened, as any value is.
  4. This stands before R6, whatever in either candidate is concrete.
  5. GEN-5e says how the arguments are compared, and when the call is
     ambiguous here.
  6. An argument that takes its type from its parameter is compared so
     too (GEN-5d): an integer literal, an enum member written `.member`,
     and an `if` or a block with one in it. A parameter of its type
     takes it as the type it is. A parameter that is that type's `T?`
     widens it, and so does `any` where it admits the argument, which
     it does not for a `.member` (TYPE-7): `.red` selects a `Color`
     candidate before a `Color?` one, as `1` selects an `i64` one
     before an `i64?` one.

  Accepted illustration, complete module:

  ```hgl
  module examples.selection_exact_match

  operator plain<T>(value: T) -> str

  impl const fn plain(value: i64) -> str => "as it is"
  impl const fn plain(value: i64?) -> str => "widened"

  operator wide<T>(value: T) -> str

  impl const fn wide(value: i64?) -> str => "widened"

  operator pick<T>(value: T) -> str

  impl const fn pick<T>(value: T) -> str => "as it is"
  impl const fn pick(value: i64?) -> str => "widened"

  operator held<T>(value: T) -> str

  impl const fn held<T>(value: list<T>) -> str => "list"
  impl const fn held<T>(value: delta<atomic<T?>>) -> str => "delta"

  enum Color { red, green }

  operator shade<T>(value: T) -> str

  impl const fn shade(value: Color) -> str => "as it is"
  impl const fn shade(value: Color?) -> str => "widened"

  struct Box<T> { value: T }

  operator label<T>(value: T) -> str

  impl const fn label(value: Box<i64>) -> str => "whole"
  impl const fn label(value: Box<i64?>) -> str => "nullable"
  impl const fn label(value: tuple<i64, any>) -> str => "second"
  impl const fn label(value: tuple<any, any>) -> str => "both"

  operator crossed<T>(value: T) -> str

  impl const fn crossed(value: tuple<i64, any>) -> str => "second"
  impl const fn crossed(value: tuple<any, i64>) -> str => "first"

  test exact {
      let v: i64 = 1
      assert plain(v) == "as it is"
      assert wide(v) == "widened"
      assert pick(v) == "as it is"
      assert held([1, 2]) == "list"
      assert plain(1) == "as it is"
      assert plain(if v > 0 { v } else { 0 }) == "as it is"
      assert shade(.red) == "as it is"
      assert label(Box(value: v)) == "whole"
      assert label((1, 2)) == "second"
  }

  test crossed_entries {
      # expect-error(operator, "operator.ambiguous")
      assert crossed((1, 2)) == "first"
  }
  ```

  For an `i64`, `plain(v)` selects `plain(value: i64)`, and `wide(v)`,
  where no candidate takes an `i64` as it is, `wide(value: i64?)`.
  `pick(v)` selects the generic candidate, which takes it as an `i64`,
  though the other is concrete (condition 4). `held([1, 2])` selects the
  first candidate, which takes the brackets with no widening
  (condition 2). `plain(1)`, the `if` and `shade(.red)` each select the
  candidate whose parameter is the type the argument has there
  (condition 6). `label(Box(value: v))` selects the `Box<i64>`
  candidate, which takes the field's value as it is. Both tuple
  candidates of `label` widen the second entry of `(1, 2)`, and only
  the last widens the first, so the `tuple<i64, any>` one is selected.
  Each candidate of `crossed` widens an entry that the other takes as
  it is, and the call is ambiguous at R5 (GEN-5e, condition 3).

  Accepted illustration, complete module, a connection that a candidate
  would make a success:

  ```hgl
  module examples.selection_made_success

  operator fee<A>(p: A) -> i64

  impl const fn fee(p: i64?) -> i64 => 3
  impl const fn fee(p: result<i64, error>) -> i64 => 4

  operator toll<A>(p: A) -> i64

  impl const fn toll<T>(p: T) -> i64 => 1
  impl const fn toll(p: result<i64, error>) -> i64 => 4

  fn bill(x: i64) -> i64 => fee(x)

  fn passed(x: i64) -> i64 => toll(x)

  test made_success {
      assert eval bill([5]) == [3]
      assert eval passed([5]) == [1]
  }
  ```

  Both candidates of `fee` fit the connection `x`, and the one that
  widens it to an `i64?` is selected (condition 1). `toll(x)` selects
  the generic candidate, which takes `x` as it is. Conformance planned.

  GEN-5m. **A function given as an argument (R5).** A function the call
  gives is compared at R5 as one of the arguments, by the result and the
  parameter types each candidate's function type gives it.

  1. An anonymous function that writes no result (FN-17): where its
     body gives a value, a candidate whose function type has a result
     outranks one whose function type has none, which would drop that
     value.
  2. A function that takes its parameter types from the call (FN-17),
     an anonymous function that writes none, a generic function or an
     operator given bare: a candidate whose function type gives it a
     type as the other arguments give it, `R`, outranks one that gives
     it widened, `R?`.

  Accepted illustration, complete module:

  ```hgl
  module examples.selection_function_arguments

  fn record(value: i64) {
  }

  const fn note(value: i64) {
  }

  operator visit<R>(f: fn(i64) -> R, a: i64) -> R

  impl fn visit<R>(f: fn(i64) -> R, a: i64) -> R => f(a)
  impl fn visit(f: fn(i64), a: i64) {
      f(a)
  }

  operator each<T, R>(f: fn(T), items: list<R>) -> str

  impl const fn each<R>(f: const fn(R), items: list<R>) -> str => "as given"
  impl const fn each<R>(f: const fn(R?), items: list<R>) -> str => "widened"

  fn counted(count: i64) -> i64 => visit(fn(x) => x + 1, count)

  fn recorded(count: i64) {
      visit(fn(x) => record(x), count)
  }

  test function_arguments {
      assert eval counted(count: [1, 2]) == [2, 3]
      let items: list<i64> = [1, 2]
      assert each(fn(x) => note(x), items) == "as given"
      assert each(fn(x: i64?) => note(x), items) == "widened"
  }
  ```

  `visit(fn(x) => x + 1, count)` selects the first candidate, and R is
  `i64`. `visit(fn(x) => record(x), count)`, for a `record` that gives
  none, selects the second (GEN-6). With
  `visit<T, R>(f: fn(T) -> R, a: T) -> R` in the first's place,
  `visit(fn(x) => x + 1, count)` still selects it, though the second is
  concrete. Over a `list<i64>`, `each(fn(x) => note(x), items)` selects
  the first candidate of `each`, whose function type gives `x` the `i64`
  the list gives, and `each(fn(x: i64?) => note(x), items)` the second
  (condition 2).

  GEN-5n. **Structural specificity (R6).** Among candidates that take
  the arguments equally well, the one whose parameter types say more
  about them is preferred. GEN-12 says how two types are compared.

  1. Concrete types outrank variables.
  2. Structurally constrained variables outrank unconstrained ones.
  3. Given a list of a fixed size, a sized list pattern, `list<T, N>`,
     outranks an unsized one, `list<T>` (TYPE-10).
  4. A fixed-length tuple pattern outranks a tuple pattern with a pack
     that admits the same tuple (GEN-10).
  5. A value written in a parameter's type outranks a generic value
     parameter in the same place: `Sc<1>` outranks `Sc<k>`, and
     `list<i64, 2>` outranks `list<i64, n>`.

  Accepted illustration, complete module:

  ```hgl
  module examples.selection_specificity

  operator sized<T>(value: T) -> str

  impl const fn sized<T>(value: T) -> str => "variable"
  impl const fn sized<T>(value: list<T>) -> str => "list"
  impl const fn sized<T, const N: i64>(value: list<T, N>) -> str => "sized list"
  impl const fn sized(value: list<i64, 2>) -> str => "two i64"
  impl const fn sized<...Ts>(value: tuple<...Ts>) -> str => "tuple"
  impl const fn sized<A, B>(value: tuple<A, B>) -> str => "pair"

  test specific {
      assert sized("a") == "variable"
      assert sized([1, 2]) == "two i64"
      assert sized(["a", "b", "c"]) == "sized list"
      assert sized((1, "a")) == "pair"
      assert sized((1, "a", true)) == "tuple"
  }
  ```

  `[1, 2]` selects the concrete candidate (condition 1), and a list of
  three `str` the sized pattern, over the unsized one (condition 3) and
  the bare variable (condition 2). A pair selects the fixed-length
  pattern (condition 4). Deliberate rejection, bounded fragment: with
  candidates `amb<B>(a: i64, b: B)` and `amb<A>(a: A, b: i64)` of one
  operator, each is more specific at one parameter of `amb(1, 1)`.
  Neither outranks, both go on (GEN-5e), no later step parts them, and
  the call is ambiguous (`operator.ambiguous`).

  Accepted illustration, complete module, a value written beside a
  generic value parameter (condition 5):

  ```hgl
  module examples.selection_written_value

  struct Sc<const k: i64> {
      v: f64
  }

  operator label<T>(x: T) -> str

  impl const fn label(x: Sc<1>) -> str => "one"
  impl const fn label<const k: i64>(x: Sc<k>) -> str => "any"

  operator shape<T>(xs: T) -> str

  impl const fn shape(xs: list<i64, 2>) -> str => "pair"
  impl const fn shape<const n: i64>(xs: list<i64, n>) -> str => "sized"

  test written_value {
      assert label(Sc<1>(v: 0.5)) == "one"
      assert label(Sc<2>(v: 0.5)) == "any"
      assert shape([1, 2]) == "pair"
      assert shape([1, 2, 3]) == "sized"
  }
  ```

  Both candidates of `label` take an `Sc<1>`, and the call selects the
  one that writes the 1. An `Sc<2>` has the other alone. Both
  candidates of `shape` take a list of two `i64`, and the call selects
  the one that writes the size. A list of three has the other alone.
  Neither pair ties (GEN-6h), so neither warns where it is declared.

  GEN-5o. **Direct or lifted (R8).** Where a value candidate and a
  temporal candidate take the same parameter types, the call selects the
  one it matches directly, before one it matches only by lifting, as for
  the two definitions of a pair (FN-4).

  1. In composition a temporal candidate outranks a value candidate
     where the call has a temporal argument, and an all-scalar call
     (FN-6) selects the value candidate.
  2. In a test's or an application's value code a value candidate
     outranks a temporal one.
  3. Two candidates are of the same parameter types where, bound for the
     call, each parameter the operator declares has the same type in
     both: a parameter the call omits and a pack the call leaves empty
     included, a pack with its element types and cardinality. A
     temporal candidate's parameter is compared as the value lifting
     passes for it (FN-12): `Order` beside `atomic<Order>`, `list<f64>`
     beside `rolling_window<f64, 5>`, and `dict<str, Order>` beside
     `dict<str, atomic<Order>>` are the same parameter type.
  4. An option only one of them declares (GEN-6) is no parameter of the
     operator and does not make them differ where the call does not
     give it. A call that gives it admits only the candidates that
     declare it (A3; GEN-6): this step compares only candidates that
     bound every option the call gives.
  5. Nor does the kind of a function a parameter takes, `const fn(...)`
     in a value candidate where the operator and a temporal candidate
     have `fn(...)`, which is a modifier and no part of the type
     (GEN-6): where both take the function given, this step selects
     between them.

  Accepted illustration, complete module:

  ```hgl
  module examples.selection_direct_or_lifted

  operator joined<T>(a: T, b: T) -> str

  impl const fn joined(a: i64, b: i64) -> str => "value"
  impl fn joined(a: i64, b: i64) -> str => "graph"

  operator marked<T>(a: T) -> str

  impl const fn marked{upper: bool = false}(a: i64) -> str => "value"
  impl fn marked(a: i64) -> str => "graph"

  fn wired(count: i64) -> str => joined(count, 1)

  fn scalar() -> str => joined(1, 2)

  fn plain_mark(count: i64) -> str => marked(count)

  fn upper_mark(count: i64) -> str => marked{upper: true}(count)

  test direct {
      assert joined(1, 2) == "value"
      assert eval wired(count: [1]) == ["graph"]
      assert eval scalar() == ["value"]
  }

  test option {
      assert eval plain_mark(count: [1]) == ["graph"]
      assert eval upper_mark(count: [1]) == ["value"]
  }
  ```

  `joined(count, 1)` has a temporal argument and selects the temporal
  candidate. `joined(1, 2)` selects the value candidate, as an
  all-scalar call in `scalar` (condition 1) and as value code in the
  test (condition 2). `marked(count)` gives no option: the candidates
  are of the same parameter types, and the temporal one is selected.
  `marked{upper: true}(count)` gives an option the value candidate alone
  declares: A3 admits it alone, and it is lifted (condition 4).
  Accepted fragment, bounded (condition 3): with the candidates
  `impl const fn held(o: Order) -> i64` and
  `impl fn held(o: atomic<Order>) -> i64` of an
  `operator held<T>(o: T) -> i64`, the two are of the same parameter
  type, and `held(o)` for a connection `o: atomic<Order>` selects the
  temporal candidate, which it matches directly. Conformance planned.

  Codes, each with its primary location:

  - `operator.no_candidate`: the operator's symbol or name, where it is called
    or given, one given where a function type is expected among them (FN-17).
    Where condition 3 gives `result.propagation_type` instead, it is at each
    operand read against ERR-5. Where more than one candidate or choice would
    be admitted, GEN-58 proposes the code and its place.
  - `operator.ambiguous`: the operator. Of two candidates of a `dispatch` or a
    `mesh` that take one struct equally (GEN-39c, GEN-40), and of two of a
    `mesh` that are for one set of generic arguments (GEN-40), it is the name
    that `impl.missing` has (GEN-42).

- **GEN-6.** An [operator](#terms) is a contract: it declares the
  parameters and the result that every [candidate](#terms) takes and
  gives. This rule says how closely a candidate must match its operator,
  what it may add of its own, and how a call is matched against each
  candidate.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.operator_contract

  operator area<T>(shape: T, scale: f64 = 1.0) -> f64

  impl const fn area(shape: f64, scale: f64 = 1.0) -> f64 => shape * shape * scale
  impl const fn area(shape: tuple<f64, f64>, scale: f64 = 1.0, exact: bool = false) -> f64 => shape[0] * shape[1] * scale

  # expect-error(operator, "impl.result")
  impl const fn area(shape: i64, scale: f64 = 1.0) -> i64 => shape

  test contract {
      assert area(2.0) == 4.0
      assert area((2.0, 3.0), 2.0) == 12.0
      assert area((2.0, 3.0), exact: true) == 6.0
  }

  test option_of_one {
      # expect-error(operator, "operator.no_candidate")
      assert area(2.0, exact: true) == 4.0
  }
  ```

  The first two candidates take `shape` as the types they are for and
  give the `f64` the operator declares. The third gives an `i64`, and
  rejects where it is declared. `exact` is an [option](#terms) of the
  second candidate alone, so a call that gives it [admits](#terms) that
  candidate only: `area(2.0, exact: true)` has none.

  1. An operator declares the parameters every candidate takes.
  2. A candidate that does not match its operator rejects where it is
     declared, in the six ways of the first table.
  3. The second table names the sub-rules for what a candidate may add
     and how a call is matched against it.

  | A candidate must | Rejects where it is declared | Detail |
  | --- | --- | --- |
  | Declare a [pack](#terms) where its operator declares one, and each [configuration parameter](#terms) of its operator | Proposed code, GEN-22. `impl.configuration` | GEN-6a |
  | Take each parameter as the type its operator gives it, and be for types its operator's `requires` admits | Proposed code, GEN-23. `impl.requires` | GEN-6b |
  | State each `const` and `var` its operator states | Proposed code, GEN-23 | GEN-6c |
  | Give the result its operator's declaration gives for its parameters | `impl.result` | GEN-6d |
  | Not declare as a parameter an option that another candidate of its operator declares as a generic value parameter | `impl.option_kind` | GEN-6e |
  | Declare, by its name, each parameter of its operator that GEN-6k has it take by name | Proposed code, GEN-23 | GEN-6k |

  | Of a candidate | Detail |
  | --- | --- |
  | Its options, their two kinds, and the values it is for | GEN-6e |
  | How a call is matched against it | GEN-6f |
  | Its defaults | GEN-6g |
  | Two that tie for some call, a warning (`operator.candidates_tie`) | GEN-6h |
  | A [value candidate](#terms) and a [temporal candidate](#terms) of one operator, and when a value one is [lifted](#terms) | GEN-6i, GEN-6j |

  GEN-6a. **Packs and configuration.** A candidate has the shape of its
  operator: a pack where the operator has a pack, and every
  configuration parameter the operator declares.

  1. Where the operator declares a pack, a candidate declares a pack
     there too: one that declares a fixed parameter in a pack's place
     rejects where it is declared. GEN-22 proposes the diagnostic code.
  2. A candidate for one argument alone writes the pack with that
     cardinality, `values: ...i64{1}`.
  3. The operator's configuration parameters (FN-18) are among those
     every candidate takes: a candidate that does not declare one of
     them in its own configuration rejects where it is declared
     (`impl.configuration`).
  4. A candidate's shape honors them and the operator's generic
     relationships, and it may declare further options of its own, each
     with a default or without.

  Accepted illustration, complete module:

  ```hgl
  module examples.candidate_shape

  operator joined(sep: str, values: ...i64) -> str

  impl const fn joined(sep: str, values: ...i64) -> str => sep

  operator single(values: ...i64) -> i64

  impl const fn single(values: ...i64{1}) -> i64 => values[0]

  operator rounded{places: i64 = 2}(value: f64) -> f64

  impl const fn rounded{places: i64 = 2}(value: f64) -> f64 => value

  test shape {
      assert joined("-", 1, 2) == "-"
      assert single(7) == 7
      assert rounded{places: 3}(1.5) == 1.5
  }
  ```

  The candidate of `single` is for one argument, and writes its pack so
  (condition 2). Deliberate rejections, bounded fragment, each where it
  is declared: `impl const fn rounded(value: f64) -> f64`, which leaves
  out `places` (`impl.configuration`); and
  `impl const fn joined(sep: str, values: i64) -> str`, a fixed
  parameter where the operator declares a pack (GEN-22, proposed:
  `impl.pack`).

  GEN-6b. **Parameter types.** A candidate takes each parameter of its
  operator as the type the operator gives it. Where candidates are to
  differ in a parameter's type, the operator declares a
  [generic parameter](#terms) for it.

  1. A candidate takes each parameter the operator declares as the type
     the operator gives it, the operator's generic parameters bound to
     what the candidate is for: one that writes another type there does
     not match its operator and rejects where it is declared. GEN-23
     proposes the diagnostic code.
  2. `any` is a type of its own (TYPE-8) and no generic parameter, and a
     candidate does not narrow it.
  3. An operator whose candidates take a parameter as different types
     declares a generic parameter for it, which a candidate may bind to
     `any`.
  4. Two differences are no other type: a parameter the operator
     declares nullable a candidate may take as required, and a
     parameter it declares as another type a candidate may take as
     `any`.
  5. A candidate for types its operator's `requires` does not admit
     rejects where it is declared (`impl.requires`).

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.candidate_parameter_type

  operator pick<T, R>(value: T) -> R

  impl const fn pick(value: any) -> i64 => 1
  impl const fn pick(value: str) -> str => value

  operator fixed(value: i64) -> i64

  impl const fn fixed(value: any) -> i64 => 2

  operator choose<T>(value: T, zero: T? = null) -> T

  impl const fn choose<T>(value: T, zero: T? = null) -> T => value
  impl const fn choose(value: i64, zero: i64) -> i64 => zero

  operator bounded<T>(value: T) -> T requires T in {i64, f64}

  impl const fn bounded(value: i64) -> i64 => value

  # expect-error(operator, "impl.requires")
  impl const fn bounded(value: str) -> str => value

  test types {
      assert pick("a") == "a"
      assert choose(1, 5) == 5
      assert bounded(3) == 3
  }
  ```

  `pick` declares `T` for its parameter, so one candidate binds it to
  `any` and one to `str` (condition 3). `fixed` declares an `i64`, which
  its candidate takes as `any`, and the second candidate of `choose`
  takes the nullable `zero` as required (condition 4). A candidate of
  `bounded` for a `str` rejects where it is declared. Deliberate
  rejection, bounded fragment: with `operator held<R>(value: any) -> R`,
  `impl fn held(value: i64) -> i64` rejects where it is declared, though
  an `i64` is a value an `any` holds (GEN-23, proposed:
  `impl.parameter`).

  GEN-6c. **`const` and `var`.** The two modifiers are no part of a
  parameter's type. A candidate keeps each one its operator states, and
  may state one its operator does not.

  1. `const` and `var` are modifiers, and no part of the type that is
     matched: one the operator states a candidate states too, and one it
     does not state a candidate may state. A candidate that leaves one
     out rejects where it is declared. GEN-23 proposes the diagnostic
     code.
  2. So a function the operator declares `fn(...)` a value candidate
     may take as `const fn(...)`, and a
     parameter it declares plain a candidate may take as `const`, or a
     value candidate as `var` (FN-15).
  3. A value candidate may mark a parameter `var` (FN-15), and so may
     the operator's declaration: every candidate then marks it.
  4. The mark ranks no candidate for a call; GEN-5b says which
     candidates it excludes. A [requirement](#terms) may ask for it
     (GEN-16).
  5. A native candidate may take a parameter its operator declares `var`
     of a type L as a `var` `endpoint<L>`, under the operator's name for
     it: the output of that type (FN-15). L is then the payload's type,
     and no generic parameter is bound to an endpoint.

  Accepted illustration, complete module:

  ```hgl
  module examples.candidate_modifiers

  operator at(value: i64, const n: i64) -> i64

  impl const fn at(value: i64, const n: i64) -> i64 => value + n

  operator bump<T>(value: T) -> i64

  impl const fn bump(var value: i64) -> i64 {
      value += 1
      return 1
  }

  operator applied<V>(f: fn(V) -> V, x: V) -> V

  impl const fn applied(f: const fn(i64) -> i64, x: i64) -> i64 => f(x)

  const fn inc(x: i64) -> i64 => x + 1

  test modifiers {
      assert at(1, 2) == 3
      var n = 5
      bump(n)
      assert n == 6
      assert applied(inc, 1) == 2
  }
  ```

  The candidate of `at` keeps the `const` of `n`. That of `bump` marks
  `var` a parameter its operator declares plain, and that of `applied`
  takes as `const fn(...)` a function its operator declares `fn(...)`
  (condition 2). Deliberate rejections, bounded fragment (GEN-23,
  proposed: `impl.parameter`): `impl fn at(value: i64, n: i64) -> i64`
  leaves out the `const`; and with `operator wiped<T>(var value: T)`,
  `impl const fn wiped(value: str)` leaves out the `var`.

  GEN-6d. **The result.** A candidate gives the result its operator
  declares for the types the candidate is for, and none where the
  operator declares none. Three things it may do beside: write no result
  where the operator's, or a function type's, is a type parameter that
  admits none; give a plain T for a declared `T?` or `result<T, error>`;
  and give any result to a type parameter its inputs do not decide.

  1. A candidate whose result is not the type its operator's declaration
     gives for the candidate's parameters, one that gives a result where
     the declaration gives none among them, rejects where it is declared
     (`impl.result`).
  2. Where the operator's result, or the result of a function type it
     declares, is a type parameter that admits none (GEN-1), a candidate
     may write none there, and the call that selects it gives no result.
  3. When the operator and the candidate's inputs determine a result T,
     a candidate giving `T?` or `result<T, error>` in its place rejects
     with `impl.result`.
  4. A candidate giving T may implement a declared `T?` or
     `result<T, error>`.
  5. A result type parameter independent of the inputs can instead bind
     to the candidate's whole result.
  6. The result at the call is governed by GEN-5, ERR-12 and ERR-15.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.candidate_result

  operator fixed<T>(value: T) -> T

  impl const fn fixed(value: i64) -> i64 => value

  # expect-error(operator, "impl.result")
  impl const fn fixed(value: f64) -> i64 => 1

  # expect-error(operator, "impl.result")
  impl const fn fixed(value: str) -> str? => value

  operator parsed(text: str) -> result<i64, error>

  impl const fn parsed(text: str) -> i64 => 7

  operator made<T, R>(value: T) -> R

  impl const fn made(value: i64) -> result<i64, error> => ok(value)

  fn record(value: i64) {
  }

  operator visit<R>(f: fn(i64) -> R, a: i64) -> R

  impl fn visit(f: fn(i64), a: i64) {
      f(a)
  }

  fn recorded(count: i64) {
      visit(record, count)
  }

  test results {
      assert fixed(3) == 3
      let p: i64 = parsed("a")
      assert p == 7
      let m: result<i64, error> = made(1)
      assert is_ok(m)
  }
  ```

  For an `f64`, `fixed` gives an `f64`, so a candidate that gives an
  `i64` rejects, and so does one that gives a `str?` for a `str`
  (condition 3). The candidate of `parsed` gives an `i64` where the
  operator declares a `result<i64, error>` (condition 4). `R` of `made`
  is independent of its input, and binds to the whole result
  (condition 5). The candidate of `visit` writes no result, and
  `visit(record, count)` gives none (condition 2).

  GEN-6e. **Options.** A candidate may declare options its operator does
  not. An option is one kind in every candidate that declares it: a
  generic value parameter, which can select among candidates, or a
  parameter, which does not. A candidate says in its `requires` which
  values of a selecting option it is for.

  1. An option that selects among candidates is a generic value
     parameter, `<const zero: Zero = .ieee>` (GEN-13): its value is
     known when the call is checked, which is what lets it select.
  2. An option that does not select is a parameter.
  3. Across the candidates of one operator an option's name is one kind:
     a generic value parameter in every candidate that declares it, or a
     parameter in every one, so that what `{zero: .error}` names is
     known before a candidate is selected. A candidate that declares as
     a parameter an option another candidate of its operator declares as
     a generic value parameter rejects where it is declared
     (`impl.option_kind`).
  4. A candidate states in `requires` the values of a generic value
     parameter it is for, by comparing it with constants:
     `requires zero == .error`, `requires zero in {.ieee, .nan}`. One of
     type `bool` is also named alone, as a term of the `requires` that
     holds where it is true: `requires associative && !ordered`.
  5. A call admits the candidate only where that holds for the
     parameter's value at the call: what the call gives, or what its place
     or its arguments resolve (GEN-2b). Where the call omits the parameter,
     it is the default or what the `requires` binds (GEN-6f, condition 3).
  6. Candidates for different values may differ in result type
     (EXPR-12).

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.candidate_options

  enum Zero { ieee, nan, error }

  operator ratio<L, R, O>(lhs: L, rhs: R) -> O

  impl const fn ratio<const zero: Zero = .ieee>(lhs: f64, rhs: f64) -> f64
      requires zero in {.ieee, .nan} => lhs / rhs

  impl const fn ratio<const zero: Zero = .ieee>(lhs: f64, rhs: f64) -> result<f64, error>
      requires zero == .error => ok(lhs / rhs)

  operator sorted<T>(values: list<T>) -> str

  impl const fn sorted<const stable: bool = false>(values: list<i64>) -> str requires stable => "stable"
  impl const fn sorted<const stable: bool = false>(values: list<i64>) -> str requires !stable => "fast"

  operator weighed<L, R, O>(lhs: L, rhs: R) -> O

  # expect-error(operator, "impl.option_kind")
  impl const fn weighed(lhs: f64, rhs: f64, exact: bool = false) -> f64 => lhs * rhs

  impl const fn weighed<const exact: bool = false>(lhs: i64, rhs: i64) -> i64 => lhs * rhs

  test options {
      assert ratio(1.0, 2.0) == 0.5
      assert ratio(1.0, 2.0, zero: .nan) == 0.5
      let r: result<f64, error> = ratio(1.0, 2.0, zero: .error)
      assert is_ok(r)
      let xs: list<i64> = [2, 1]
      assert sorted(xs) == "fast"
      assert sorted(xs, stable: true) == "stable"
  }
  ```

  `ratio(1.0, 2.0)` takes the default `.ieee` in both candidates, and the
  first alone is for it (condition 5). `zero: .error` selects the second,
  which gives a `result<f64, error>` (condition 6). `stable` is a `bool` named alone
  (condition 4). `exact` is a parameter in the first candidate of
  `weighed` and a generic value parameter in the second: the first
  rejects (condition 3).

  Deliberate source rejection, bounded fragment of the module
  `examples.candidate_options` ([GEN-6e](#rules)): with
  `<const zero: Zero>`, and so no default, on the second candidate of
  `ratio`, its `requires` binds `zero` as `.error` where the call omits it
  (GEN-6f, condition 3). The call in `assert ratio(1.0, 2.0) == 0.5` of the
  test `options`, which is value code, then admits both candidates. No step
  of GEN-5 discards either, and it rejects where the program is compiled
  (`operator.ambiguous`). Conformance planned.

  GEN-6f. **A call against each candidate's own signature.** Candidates
  of one operator may differ in their options and defaults, so a call is
  matched against each candidate as that candidate is written.

  1. A call is matched against each candidate's own signature.
  2. One that names an option admits only the candidates that declare
     it, but for a compound assignment into `out`, whose options are
     those of the payload's candidate (EXPR-18). GEN-57 proposes whose
     options are none beside a `final` candidate.
  3. An option the call omits takes its candidate's default. Where an
     omitted option has none, the candidate is admitted only when its
     `requires` binds the option (GEN-3c); otherwise the call has to give
     it. A call omits a generic value parameter that it does not give and
     that neither its place nor its arguments resolve (GEN-2b).
     - The candidate's `requires` gives an omitted option that takes its
       default no value: an equality or an `any` there tests the default
       and binds no other value for that option. From the default it may
       bind another parameter, as the next item says. A candidate whose
       `requires` does not hold of the default is not admitted.
     - A default that names other generic parameters is of what those
       take (GEN-2d, condition 3), a binding that the `requires` gives
       one of them included. It is known data (GEN-3c, condition 1) once
       each of them is resolved, and the `requires` may then bind
       another parameter from it. Where the default of `n` is `m`, and
       the `requires` may bind `m`, `m == 1 && n == 1` binds `m` as 1
       and tests `n` as 1, in either order of the conjuncts.
     - It is evaluated only where GEN-2d, condition 7, requires its
       value.
     - Neither a default nor a binding ranks a candidate. A call that omits
       an option may admit one candidate by its default and another by what
       its `requires` binds. GEN-5 ranks them with the others admitted, and
       the call is ambiguous only where its steps leave more than one
       (`operator.ambiguous`).
  4. The same holds of a parameter the call leaves out: a candidate for
     which it has no default is not admitted, and the call selects among
     the others.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.candidate_signature

  operator scaled<L, R, O>(lhs: L, rhs: R) -> O

  impl const fn scaled(lhs: f64, rhs: f64, exact: bool = false) -> f64 => lhs * rhs
  impl const fn scaled(lhs: str, rhs: i64) -> str => lhs

  operator padded<T>(value: T) -> str

  impl const fn padded(value: i64, width: i64) -> str => "wide"
  impl const fn padded(value: i64) -> str => "plain"

  test signatures {
      assert scaled(2.0, 3.0) == 6.0
      assert scaled(2.0, 3.0, exact: true) == 6.0
      assert padded(1) == "plain"
      assert padded(1, width: 4) == "wide"
  }

  test option_not_declared {
      # expect-error(operator, "operator.no_candidate")
      assert scaled("a", 3, exact: true) == "a"
  }
  ```

  `exact` is declared by the first candidate of `scaled` alone: the call
  for a `str` that names it admits no candidate (condition 2). `width`
  has no default, so `padded(1)` does not admit the first candidate of
  `padded`, and selects the second (condition 3).

  Accepted illustration and deliberate rejections of condition 3, an
  equality and an `any` on an option with a default and an equality on one
  without, complete module; core's
  [OPS-3](https://github.com/hhenson/hgl_core/blob/main/spec/scalar-operators.md#contract)
  declares `CmpResult` and its members. Conformance planned:

  ```hgl
  module examples.candidate_option_default

  struct Mark { id: i64 }

  impl const fn compare_<T, const flag: bool = false>(lhs: T, rhs: Mark) -> CmpResult
      requires flag == true => CmpResult.equivalent

  operator step(value: i64) -> i64

  impl const fn step<const mode: i64 = 0>(value: i64) -> i64 requires mode == 0 => value + 1
  impl const fn step<const mode: i64 = 0>(value: i64) -> i64 requires mode == 1 => value + 2

  operator held<...Ts>(items: ...Ts) -> str

  impl const fn held<const n: i64 = 3, ...Ts>(items: ...Ts) -> str
      requires any T in types(Ts) { T == list<i64, n> } => "held"

  operator paired(value: i64) -> i64

  impl const fn paired<const m: i64 = 0, const n: i64 = m>(value: i64) -> i64 requires n == 1 => value + m

  operator op(x: i64) -> i64

  impl const fn op<const a: i64, const b: i64 = 3>(x: i64) -> i64
      requires a == b => a

  operator unbound(x: i64) -> i64

  impl const fn unbound<const a: i64, const b: i64 = 3>(x: i64) -> i64
      requires b == 3 => a

  test option_omitted {
      let a = Mark(id: 1)
      let b = Mark(id: 2)
      assert a != b
      assert !(a == b)
      assert step(1) == 2
  }

  test option_given {
      let a = Mark(id: 1)
      let b = Mark(id: 2)
      assert compare_(a, b, flag: true) == CmpResult.equivalent
      assert step(1, mode: 1) == 3
      let two: list<i64, 2> = [1, 2]
      assert held{n: 2}(two) == "held"
      assert paired(1, m: 1) == 2
      assert unbound(1, a: 4) == 4
  }

  test option_bound {
      assert op(1) == 3
  }

  test option_unbound {
      # expect-error(operator, "operator.no_candidate")
      assert unbound(1) == 3
  }

  test any_binds_no_option {
      let two: list<i64, 2> = [1, 2]
      # expect-error(operator, "operator.no_candidate")
      assert held(two) == "held"
  }

  test default_of_another {
      # expect-error(operator, "operator.no_candidate")
      assert paired(1) == 1
  }
  ```

  `a == b` gives no `flag`, so the candidate takes `false`, its
  `requires` does not hold, and it is not admitted. Core's comparison of
  a struct by its fields
  ([OPS-14](https://github.com/hhenson/hgl_core/blob/main/spec/scalar-operators.md#contract))
  answers, and the ids differ. `flag: true` admits the candidate.
  `step(1)` takes `mode` as 0 in both candidates and admits the first
  alone. In `held(two)` the `any` would hold with `n` as 2, but it tests
  the default 3 and does not hold. In `paired` the default of `n` is what
  `m` takes: 1 where the call gives `m: 1`, and 0 where it gives neither.
  In `op(1)` the option `b` takes its default 3, and the equality binds
  `a`, which has none, as 3. In `unbound(1)` nothing binds `a`, so the
  candidate is not admitted; `a: 4` admits it.

  GEN-6g. **Defaults.** A candidate may give any of its inputs a
  default. For a parameter its operator declares, it takes the
  operator's default where it writes none of its own and its own
  parameter admits that default.

  1. A candidate may give any of its inputs a default.
  2. Of a parameter the operator declares, a default the candidate
     writes is the candidate's.
  3. A candidate that writes none takes the operator's, where its own
     parameter admits that default (UNIT-8): one it marks `var` admits
     none (FN-15), and an `i64` no `null` (TYPE-14).
  4. Where it takes none from the operator it has only the `null` that a
     parameter written `T?` has of itself (UNIT-8).

  Accepted illustration, complete module:

  ```hgl
  module examples.candidate_defaults

  operator scale(value: f64, by: f64 = 2.0) -> f64

  impl const fn scale(value: f64, by: f64 = 3.0) -> f64 => value * by

  operator grow(value: f64, by: f64 = 2.0) -> f64

  impl const fn grow(value: f64, by: f64) -> f64 => value * by

  operator choose<T>(value: T, zero: T? = null) -> T

  impl const fn choose<T>(value: T, zero: T? = null) -> T => value
  impl const fn choose(value: i64, zero: i64) -> i64 => zero

  test own_default {
      assert scale(1.0) == 3.0
      assert choose(1) == 1
  }

  test operator_default {
      assert grow(1.0) == 2.0
  }
  ```

  `scale(1.0)` is given 3.0, the candidate's default (condition 2), and
  `grow(1.0)` 2.0, the operator's (condition 3). `null` is no default
  for the `i64` of the second candidate of `choose`, so it has none, and
  `choose(1)` selects the first (condition 4; GEN-6f, condition 4).

  GEN-6h. **Candidates that tie.** Two candidates that some call would
  match equally, with no other candidate the more specific for it, are
  warned of where they are declared, before any call is written. The
  call itself rejects.

  1. The candidates of an operator are meant to stay resolvable
     together: once defaults fill what a call omits, no call matches two
     of them equally.
  2. Two that some call would match equally, with no other candidate the
     more specific for it, are a warning, reported at each of the two
     (`operator.candidates_tie`), and the call that does match them
     equally rejects (`operator.ambiguous`, GEN-5).
  3. A candidate that takes exactly what ties is the more specific and
     ends it.
  4. Neither of two that tie is ever taken for its place in the source
     (GEN-5).

  Accepted illustration, complete module:

  ```hgl
  module examples.candidates_resolvable

  operator amb<A, B>(a: A, b: B) -> i64

  impl const fn amb<B>(a: i64, b: B) -> i64 => 1
  impl const fn amb<A>(a: A, b: i64) -> i64 => 2
  impl const fn amb(a: i64, b: i64) -> i64 => 3

  test resolvable {
      assert amb(1, "a") == 1
      assert amb("a", 1) == 2
      assert amb(1, 1) == 3
  }
  ```

  The third candidate takes exactly what the first two tie on, two
  `i64`, and no candidate warns (condition 3). Deliberate rejections,
  bounded fragment: without the third candidate each of the first two
  warns, and `amb(1, 1)` rejects (`operator.ambiguous`). With candidates
  `add(lhs: i64 = 1, rhs: i64 = 1)` and
  `add(lhs: f64 = 1.0, rhs: f64 = 2.0)`, each warns, and `add()` is such
  a call. Accepted illustration, bounded fragment: candidates
  `shape(xs: list<i64, 2>)` and `shape<const n: i64>(xs: list<i64, n>)`
  of one operator do not tie, and neither warns. A list of two `i64` is
  the one argument both take, and for it the first is the more specific
  by the size it writes (GEN-5n, condition 5).

  GEN-6i. **Value and temporal candidates.** An operator may have
  candidates of both kinds. Two with the same parameter types do not
  tie: GEN-5 selects between them by where the call is written and by
  what it is given. A value candidate that alone admits temporal
  arguments is lifted, and a temporal candidate of `setitem_` or
  `setattr_` takes no place that holds an ordinary value.

  1. A value candidate and a temporal candidate with the same parameter
     types stay resolvable: GEN-5 selects between them, by A1 where the
     call's setting takes value candidates alone and by R8 elsewhere.
  2. Where the arguments are temporal and the value candidate alone
     admits the call (GEN-5), it is lifted (FN-6). GEN-5b excepts one
     that marks a parameter `var`.
  3. A temporal candidate of `setitem_` or `setattr_` takes no place
     that holds an ordinary value, whatever its other arguments are
     (GEN-5, A2; GEN-21).
  4. Scalar specialization may accept a constant where the contract
     admits temporal lifting; it cannot require temporal data for a
     declared const argument.

  Accepted illustration, complete module:

  ```hgl
  module examples.candidate_roles

  operator doubled<T>(value: T) -> T

  impl const fn doubled(value: i64) -> i64 => value * 2
  impl fn doubled(value: i64) -> i64 => value * 3

  operator tripled<T>(value: T) -> T

  impl const fn tripled(value: i64) -> i64 => value * 3

  fn wired(count: i64) -> i64 => doubled(count)

  fn lifted(count: i64) -> i64 => tripled(count)

  test roles {
      assert doubled(2) == 4
      assert eval wired(count: [2]) == [6]
      assert eval lifted(count: [2]) == [6]
  }
  ```

  `doubled(2)` in the test selects the value candidate, and
  `doubled(count)` in `wired` the temporal one (condition 1).
  `tripled(count)` has the value candidate alone, and lifts it
  (condition 2).

  GEN-6j. **Alike but for the kind of a function.** A value candidate
  may take as `const fn(...)` the function its operator declares
  `fn(...)` (GEN-6c). Beside a temporal candidate that takes it as
  `fn(...)`, the function the call gives decides which admit it.

  1. A value candidate and a temporal candidate alike but for a
     parameter that takes a function (FN-17), `const fn(...)` in the
     value one and `fn(...)` in the temporal one, are of the same
     parameter types (GEN-5, R8), and stay resolvable.
  2. A temporal function is taken by the `fn(...)` alone (FN-17), so the
     temporal candidate alone admits it (GEN-5, A3): [value code](#terms) selects
     it and then rejects (`call.role`), and in a value function or a
     runtime body, which select among the value candidates (GEN-5, A1),
     no candidate admits the call (`operator.no_candidate`).
  3. Where both take the function given, a value function, which the
     `fn(...)` lifts (FN-17), or an anonymous function, which takes the
     kind of either, R8 selects as between any two of the same parameter
     types.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.candidate_function_kind

  operator applied<V>(f: fn(V) -> V, x: V) -> V

  impl const fn applied(f: const fn(i64) -> i64, x: i64) -> i64 => f(x)
  impl fn applied(f: fn(i64) -> i64, x: i64) -> i64 => f(x) + 100

  const fn inc(x: i64) -> i64 => x + 1

  fn step(x: i64) -> i64 => x + 2

  fn stepped(count: i64) -> i64 => applied(step, count)

  const fn in_value(n: i64) -> i64 => applied(inc, n)

  test kinds {
      assert eval stepped(count: [1]) == [103]
      assert in_value(1) == 2
  }

  test temporal_function_in_value_code {
      # expect-error(function-kind, "call.role")
      assert applied(step, 1) == 3
  }
  ```

  `step` is temporal, so the temporal candidate alone admits it:
  `applied(step, count)` selects it, and `applied(step, 1)` in the test
  selects it and rejects (condition 2). Bounded fragment of that module:
  `applied(step, n)` in a value function has no candidate
  (`operator.no_candidate`). Both candidates take `inc`, so R8 selects
  (condition 3): `applied(inc, 1)` in a test the value candidate, and
  `applied(inc, count)` in [composition](#terms) the temporal one, which
  lifts `inc`.

  GEN-6k. **A type parameter that nothing else determines.** An
  operator's type parameter may stand in neither its parameters nor its
  result, with no condition that ties it to one of them. No match
  determines it, so a candidate takes it by its name, as it takes a
  generic value parameter of the operator (GEN-8d).

  1. What the operator's type parameter is for the call, written there or
     bound by the operator's `requires` (GEN-3c), the candidate's of that
     name is too. That is settled before the candidate's `requires` is
     tested, which tests it and does not bind it anew. It is known data
     there, from which that `requires` may bind another generic parameter
     (GEN-3c).
  2. A candidate that declares no type parameter of that name rejects
     where it is declared. GEN-23 proposes the diagnostic code.
  3. A type parameter that stands in a parameter or in the result is
     bound by the match, and its name in a candidate is free.
  4. So is the name of one that a conjunct of the operator's `requires`
     ties to a parameter or to the result, and a candidate need not
     declare it. A conjunct ties it where it determines it, in one of
     three ways:
     - An equality binds it from type parameters of condition 3 (GEN-3c,
       condition 1), as `U == list<T>` does for a parameter of type T.
       `U == i64` ties it to none.
     - An `any` binds it from them (GEN-10b), and for every call that the
       candidate takes, the `requires` holds with one type for it alone.
       `any F in field_types(S) { U == F }`, for a parameter of type S, so
       ties U for a candidate that takes a struct whose one field is an
       `i64`. It does not for one that takes a struct with an `i64` and a
       `str`, where U can be either: that one takes U by its name.
     - A membership lists what the result can be (GEN-5c, condition 5),
       and each type listed that the candidate's own result can be is
       written with it. `O in {T, result<T, error>}` so ties T for every
       candidate. `O in {T, i64}` ties it for one that gives a `str`, and
       not for one that gives an `i64`, which fits whatever T is: that one
       takes T by its name.
  5. What a call writes for a type parameter so tied is not lost: the
     operator's `requires` is tested with it (GEN-5, A6), also where the
     call writes the result's type.
  6. A parameter written with neither `const` nor `...`, whose kind the
     operator's declaration does not determine, is a type or a value as each
     call supplies it (GEN-13a, condition 4), as the `U` of
     `operator pick<U>(x: i64) -> i64` is. It is taken by its name as a type
     parameter is, but a candidate may declare it as a type or as a value.
     One that declares neither of that name rejects as condition 2 has it.
     Where the candidate's own
     declaration determines the kind, as `requires U == F<true>` makes U a
     type, a call that supplies the other kind does not admit that candidate
     (GEN-5, A3).

  Accepted illustration and deliberate rejection, complete module.
  Conformance planned:

  ```hgl
  module examples.candidate_type_by_name

  struct F<const on: bool> { z: i64 = 0 }

  operator pick<U>(x: i64) -> i64

  impl const fn pick<U>(x: i64) -> i64 requires U == F<true> => 1

  operator shown<T>(x: T) -> i64

  impl const fn shown<W>(x: W) -> i64 => 3

  operator bound<U>(x: i64) -> i64 requires U == i64

  impl const fn bound<U>(x: i64) -> i64 requires U in {i64} => 4

  operator turned_into<T, V, O>(value: V) -> O requires O in {T, result<T, error>}

  impl const fn turned_into(value: i64) -> str => "n"

  test by_name {
      assert pick<F<true>>(1) == 1
      assert shown<str>("a") == 3
      assert bound(1) == 4
      assert turned_into<str>(1) == "n"
  }

  test no_candidate {
      # expect-error(operator, "operator.no_candidate")
      assert pick<F<false>>(1) == 1
  }

  test other_kind {
      # expect-error(operator, "operator.no_candidate")
      assert pick<3>(1) == 1
  }
  ```

  In `pick<F<false>>(1)` the candidate's `U` is `F<false>`, so its
  `requires` does not hold and the call has no candidate (condition 1).
  `pick<3>(1)` supplies a value, and the candidate's `U` is a type
  (condition 6).
  In `bound(1)` the operator's `requires` binds `U` as `i64`, and the
  candidate's `U` is that, which its own membership tests and would not
  bind (condition 1). The `T` of `shown` stands in a
  parameter, and the candidate names it `W` (condition 3). The `T` of
  `turned_into` is tied to the result, and the candidate, which gives a
  `str`, declares none (condition 4).

  Deliberate rejection (GEN-23, proposed: `impl.parameter`), bounded
  fragment with `pick` and `F` of `examples.candidate_type_by_name`
  ([GEN-6k](#rules)):
  `impl const fn pick<V>(x: i64) -> i64 requires V == F<true> => 2`
  declares no `U`, and rejects where it is declared (condition 6). With
  `operator fixed<U>(x: i64) -> i64 requires U in {i64, str}`, whose `U` is a
  type, `impl const fn fixed<const U: i64>(x: i64) -> i64 => 1` declares no
  type parameter `U`, and rejects likewise (condition 2).

  Codes, each with its primary location:

  - `impl.result`: the result type.
  - `impl.requires`: the candidate's name.
  - `impl.option_kind`: the parameter's name.
  - `impl.configuration`: the candidate's name.

- **GEN-7.** The body of a generic declaration is checked in two places:
  once where it is declared, for what holds whatever
  [generic arguments](#terms) it is given, and once in each
  [instance](#terms), for what that instance's generic arguments decide.
  This rule says which check is made in which place; none is made in
  both.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.generic_body

  const fn less<T>(a: T, b: T) -> bool requires T in {i64, f64} => a < b

  # expect-error(type, "type.mismatch")
  const fn keep<T>(a: T) -> i64 => a

  operator shown<T, R>(value: T) -> R

  impl const fn shown<T>(value: T) -> str => "value"
  impl const fn shown(value: i64) -> i64 => value

  const fn label<T>(value: T) -> str {
      let text = shown(value)
      return text
  }

  test instances {
      assert less(1, 2)
      assert less(1.5, 2.0)
      assert label(true) == "value"
  }

  test one_instance_rejects {
      # expect-error(type, "type.mismatch")
      assert label(7) == "value"
  }
  ```

  `keep` rejects where it is declared, with no call: a `T` is no `i64`,
  though a call might give one (D1). `less` is accepted there, since `<`
  has a [candidate](#terms) for each listed type (D2). `label` is
  accepted too. In the instance `label(7)` makes, `shown(value)` selects
  the second candidate and `text` is an `i64`, which `return text` does
  not fit: that instance rejects, at the call that makes it (I3).

  The two places:

  1. Where it is declared, the body is judged by what the declaration's
     `requires` states, for all that holds whatever generic arguments it
     is given: the entries D1 to D4.
  2. Each instance, the declaration with the generic arguments a call
     gives (GEN-13), is judged for what those arguments decide, and for
     that alone: the entries I1 to I15.
  3. Both lists are closed for a body: each thing judged of it is judged
     in one of the two places.
  4. What is no body is judged by its own rule and is no entry here: a
     signature and the kind of each parameter (GEN-1, GEN-13; GEN-7r,
     condition 3, for what a type applied in a signature asks of an
     operator), a default (UNIT-7, UNIT-8), a generic struct's, native
     type's or [operator](#terms)'s declaration (GEN-7r, condition 3,
     for its fields, properties or parents), and a candidate against its
     operator (GEN-6).
  5. What D rejects is rejected where the declaration is written,
     whatever its calls give: no call excuses it, and it needs none to
     be reported.
  6. What D admits is judged again for the generic arguments a call
     gives only as an entry of I says. GEN-7p says where an instance
     rejects.
  7. Choosing a specialization does not authorize unrelated operations
     or reify a type/size parameter as an ordinary numeric runtime
     value.

  Where it is declared:

  | Entry | What is judged | Rejects with | Detail |
  | --- | --- | --- | --- |
  | D1 | The body under every rule of the language, each [generic parameter](#terms) standing for what the `requires` says of it | The code the rule gives | GEN-7a |
  | D2 | A use of an operator whose candidate a call of the declaration decides (GEN-5) | `operator.no_candidate` | GEN-7b |
  | D3 | A call of a function, or an application of a struct or of a native type (NATIVE-8), that has a `requires` of its own, but for what that `requires` asks of an operator | `requires.unmet` | GEN-7c |
  | D4 | A conversion or a function-type match under a [membership](#terms): every listed type admits it (GEN-3). A conversion of a T to S under `T is S` (GEN-3e) | `type.mismatch` | GEN-7d |

  In each instance:

  | Entry | What is judged | Rejects with | Detail |
  | --- | --- | --- | --- |
  | I1 | The candidate of each use of an operator that D2 admitted, and the conversion or the function of D4 (GEN-5) | The code the use written out would have | GEN-7e |
  | I2 | What the selected candidate asks of the call (FN-15, FN-20) | The code the call written out would have | GEN-7f |
  | I3 | The type the selected candidate gives, and each use the body makes of it | The code the body written out would have | GEN-7g |
  | I4 | A body that gives no result, a type parameter being bound to none (GEN-1) | `type.mismatch` | GEN-7h |
  | I5 | A constant index of a fixed-size list, where a generic value parameter decides the size or the index (EXPR-7) | The code GEN-33 proposes: `list.index` | GEN-7i |
  | I6 | What a generic argument unrolls or selects, the elements of a slice among them (CTRL-15, CTRL-16, EXPR-35) | The code the [pass](#terms), the branch, the call or the slice written out would have | GEN-7j |
  | I7 | The instances a call makes, within the implementation's bound (GEN-13) | `generic.instance_limit` | GEN-7k |
  | I8 | Every other rule that rejects for the value of a constant, where a generic argument decides it (UNIT-13) | The code the rule gives | GEN-7l |
  | I9 | The delta of a type that names a type parameter (TYPE-16), and each use the body makes of it | `delta.unsupported_shape`; for the window's read, `payload.unguarded`; for a use, the code the body written out would have | GEN-7m |
  | I10 | An application of a generic struct or of a generic native type (NATIVE-8) in which an argument is an [expansion](#terms) of a type pack (GEN-10) | `generic.argument_count` | GEN-7n |
  | I11 | A type parameter, or an element of a type pack, that the instance binds to `signal`, with `?` or without (TYPE-12, TYPE-14) | `signal.position` | GEN-7o |
  | I12 | The admission of a value required of an input that the declaration cannot ask `all_valid` of (TIME-1, TIME-9, ERR-14), that there is one (TIME-9a, TYPE-12), and each use the body makes of that read value's type in the instance (TYPE-9, TYPE-11g, TYPE-12) | `payload.unguarded`; `type.mismatch` where there is no value of an abstract struct; `type.not_ordinary` where a connection holds no ordinary value; for a use, the code the body written out would have | GEN-7q |
  | I13 | What the `requires` of a function the body calls, or of a struct or a native type it applies (NATIVE-8), asks of an operator (GEN-16) | `requires.unmet` | GEN-7r |
  | I14 | A type that a type parameter or a type pack decides, in a set's element or a dictionary's key, before `with key`, or as the row of a `frame` (TYPE-1, TYPE-14, TYPE-25, FRAME-2) | `key.unstable`, `nullable.key`, `key.form`, `member.unknown`; for a row, the code FRAME-13 proposes: `frame.row_type` | GEN-7s |
  | I15 | The fields that a generic argument gives a struct type or a struct's value, by `...S`, a loop or a computed name, and the type `S[name]` (TYPE-26, TYPE-28) | The code the type or the value written out would have | GEN-7t |

  GEN-7a. **The body where it is declared (D1).** Where it is declared a
  body is checked as any body is, with each generic parameter an
  unknown: a type of which only the `requires` is known, or a constant
  whose value is not known.

  1. The body is judged under every rule of the language, a type
     parameter standing for a type of which the `requires` says all that
     is known, and a value parameter, a list's size among them (GEN-13),
     read as the constant it is, of a value not known: in
     `fn f<T, N>(items: list<T, N>)`, `N` may be a range's bound,
     `0..<N`, or an index. A parameter whose kind nothing determines
     (GEN-13a, condition 4) stands for either. A read of it where a
     value is required is of no known type.
  2. No rule rejects here for the value such a constant has, D2 and D3
     aside: I5, I6 and I8 judge that.
  3. A generic struct or a generic native type (NATIVE-8) applied to an
     expansion of a type pack is admitted here where, for some number of
     types the pack's cardinality admits, the whole list of arguments,
     those written beside the expansion with the pack's types, is one
     the type takes (GEN-10): I10 judges the list an instance has.
  4. What names no generic parameter is judged as in a declaration that
     has none: a loop unrolled over what is known where the program is
     compiled and names none has its passes here, and a constant `if` in
     a pass, on a test of a type (EXPR-34, GEN-59) or on
     `name in field_names(S)` (TYPE-29), where its condition names
     none, composes the branch it selects (CTRL-16). A loop whose number
     of passes is known only when the graph is built (EXPR-17) has no
     pass to judge, here or in an instance: its names are ordinary
     values (CTRL-15, CTRL-16), and its body is judged once, as that of
     a loop that is not unrolled. One over a range with a bound that is
     no compile-time constant is such a loop, though its other bound
     names a generic value parameter.
  5. Any other `if` checks both its branches, whatever its condition,
     but where I6 selects one.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.generic_declared

  const fn total<N>(items: list<i64, N>) -> i64 {
      var sum = 0
      for i in 0..<N { sum += items[i] }
      return sum
  }

  # expect-error(type, "type.mismatch")
  const fn keep<T>(a: T) -> i64 => a

  const fn either<T>(a: T, flag: bool) -> i64 {
      if flag { return 1 }
      # expect-error(type, "type.mismatch")
      return a
  }

  # expect-error(type, "type.mismatch")
  const fn given<X>() -> i64 => X

  fn between<const N: i64>(x: i64, const n: i64) -> i64 {
      var sum = x
      for i in n..<N { sum = sum + i }
      return sum
  }

  fn from_one(x: i64) -> i64 => between<3>(x, 1)

  test declared {
      let xs: list<i64, 3> = [1, 2, 3]
      assert total(xs) == 6
      assert eval from_one(x: [1]) == [4]
  }
  ```

  `total` reads `N` as a range's bound, its value not known
  (condition 1). `keep` rejects where it is declared. So does `either`:
  both branches of its `if` are checked, whatever `flag` is
  (condition 5). `given` rejects there too: nothing says what `X` is,
  so the read of it is no `i64`, though a call might write one.
  `const X: i64` in its place states it (condition 1). In `between`, `n`
  is no compile-time constant, so the passes are known only when the
  graph is built: `i` is an ordinary value, and the body is judged once
  (condition 4).

  GEN-7b. **An operator the body uses (D2).** Where a call of the declaration
  decides which candidate a use of an operator selects, the body may make that
  use only where a candidate is known to take it. The declaration's `requires`
  can make it known.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.generic_operator_use

  const fn less<T>(a: T, b: T) -> bool requires T in {i64, f64} => a < b

  operator kind_of<V>(value: V) -> i64

  impl const fn kind_of(value: i64) -> i64 => 1
  impl const fn kind_of<T>(value: T) -> i64 requires !(T == i64) => 2

  const fn wrap<U>(value: U) -> i64 requires kind_of(U) -> i64 => kind_of(value)

  const fn combine<T>(f: const fn(T, T) -> T, a: T, b: T) -> T => f(a, b)

  const fn summed<T>(a: T, b: T) -> T requires add_(T, T) -> T => combine(add_, a, b)

  # expect-error(operator, "operator.no_candidate")
  const fn bare_less<T>(a: T, b: T) -> bool => a < b

  # expect-error(operator, "operator.no_candidate")
  const fn bare_wrap<U>(value: U) -> i64 => kind_of(value)

  test known_candidate {
      assert less(1, 2)
      assert wrap(7) == 1
      assert wrap(true) == 2
      assert summed(1, 2) == 3
  }
  ```

  - `<` has a candidate for two `i64` and one for two `f64`, so `less`
    compares under its membership.
  - The requirement of `wrap` states its call, and that of `summed` the `add_`
    it gives to `combine` (condition 4).
  - `bare_less` rejects where it is declared, as no candidate of `<` takes
    every `T`. So does `bare_wrap`, as the two candidates of `kind_of` between
    them take every `U` and neither takes every one.

  1. **What is judged.** D2 judges a use of an operator whose candidate a call
     of the declaration decides (GEN-5). The uses:
     - A call of the operator, by name or by symbol, that names a generic
       parameter in the type of an argument, in an [option](#terms) or a
       generic argument it gives (GEN-6, GEN-8), or in the output it requests
     - An operator given where a function type is expected (FN-17), where that
       type or a generic argument written with the operator names one
     - A call given a function the body's own parameter holds, where a
       candidate requires a law of it (GEN-18)
  2. **When a candidate is known.** The use is admitted where the requirements
     make a candidate known to take it, in one of five ways, or where it is the
     read of a struct's field named last.
     - **It takes all.** A candidate takes every generic argument, and every
       function, that the requirements admit.
     - **It is stated.** A [named operator requirement](#terms) states the
       call (GEN-16).
     - **Each listed has one.** Under a membership of a type parameter (or an
       equality with one type, GEN-7d) each listed type has one. Under a
       membership of a value parameter given as an option each listed value
       has one that [admits](#terms) it (GEN-3, GEN-6). A type or a value that
       the rest of the `requires` rules out is not asked (GEN-3b).
     - **It takes the parent.** Under `T is S` a candidate takes an S and
       every struct that may inherit from it, each that the rest of the
       `requires` does not rule out (GEN-3b). One whose parameter is an S does
       so, the T being [widened](#terms) to it (GEN-3e).
     - **An `each` makes it known.** In a loop over the fields of a struct or
       the keys of a pack, an `each` makes it known of the field's or the
       entry's type, as a requirement on a type parameter does (GEN-10h).
     - **A field that is shown.** A read of a struct's field, `x.price` or
       `getattr_(x, name)`, is taken by core's candidate where the struct is
       known to have the field: by what the `requires` proves of a type
       parameter, `R["price"] == f64`, `R has struct{price: f64}` (GEN-59)
       or `"price" in field_names(R)` (TYPE-26e, condition 2), or by a loop
       over the names or a test of the name (TYPE-26e, condition 4). So is
       each read that a `...x` makes (TYPE-28, condition 2).

     Where the `requires` joins terms with `||`:
     - The use is admitted where each side, with what the rest of the
       `requires` states beside it, makes a candidate known to take it, each
       side in any of these ways.
     - Within an `each` this is asked of each element: one element may meet
       one side and the next element the other. So
       `each T in types(Ts) { A || B }` is not
       `each T in types(Ts) { A } || each T in types(Ts) { B }`.
     - An `||` binds nothing (GEN-3c, GEN-15a).
  3. **In a loop or a branch.** An operator called in a pass of I6 is still
     one the requirements make known. In a branch that a test of a type
     selects in an instance, D2 judges none (GEN-7j, condition 2).
  4. **What a requirement states.** A requirement states a use of the operator
     it names where both hold:
     - The use gives arguments of the types it gives, as GEN-16c takes them,
       or gives the operator for a function type whose parameters have those
       types.
     - The use asks for no other result than the one it writes.

     The type of the use, or of a call of the function given, is then:
     - Where the body is declared, that of the result the requirement writes:
       under `requires add_(T, T) -> T`, the `x` of `let x = a + b` is a T. A
       requirement that writes no result says nothing of the type.
     - In each instance, the type that the selected candidate gives (GEN-7g).
  5. **Options the requirement leaves out.** A requirement states the use
     whatever options either of them names.
     - So a use may give an option that the requirement leaves out, if some
       candidate of the operator, temporal or value, declares that option
       (`argument.unknown` where none does).
     - The compiler warns of such a use (GEN-16i).
     - Each instance selects its candidate with the options given (GEN-7e): a
       type that has none rejects.
  6. **What a candidate's `requires` asks.** Condition 5 is of a use in the
     body.
     - What a candidate's own `requires` asks of an operator is known to hold
       only from a requirement that names the same options, each with the same
       type or constant.
     - One that a graph states makes it known of a candidate that is a node or
       a value function too, though that one asks for a value candidate
       (GEN-16b): each instance judges it (GEN-7e).
  7. **Several requirements that state one use.**
     - Those that name the same options as the use, each with the same type or
       constant, give its type, and the others say nothing of it.
     - Where none names the same options, all of them give it.
     - Where those that give it write more than one result, they say nothing
       of the type.
     - The order they are written in decides nothing.

  Accepted illustration and deliberate rejection of `||` in condition 2,
  complete module:

  ```hgl
  module examples.generic_operator_or

  struct Tag { text: str }

  const fn less<T>(a: T, b: T) -> bool requires T in {i64} || lt_(T, T) -> bool => a < b

  # expect-error(operator, "operator.no_candidate")
  const fn half_less<T>(a: T, b: T) -> bool requires T in {i64} || T in {Tag} => a < b

  test known_under_or {
      assert less(1, 2)
      assert less(1.5, 2.5)
  }
  ```

  In `less`, the left side of `||` admits `a < b` by the membership and the
  right side by the named requirement; whichever side holds in an instance, a
  candidate takes it. In `half_less`, a `Tag` has no `<`, so evidence on the
  left side alone proves nothing and `half_less` rejects where it is declared
  (`operator.no_candidate`). Conformance planned.

  Accepted illustration and deliberate rejections of conditions 5 and 7,
  complete module:

  ```hgl
  module examples.generic_operator_option

  const fn near<T>(a: T, b: T) -> bool requires eq_{abs: f64}(T, T) -> bool => a =={abs: 0.1} b

  # accepted, with the warning `requires.incomplete` at the `==`
  const fn loose<T>(a: T, b: T) -> bool requires eq_(T, T) -> bool => a =={abs: 0.1} b

  const fn misspelt<T>(a: T, b: T) -> bool requires eq_(T, T) -> bool {
      # expect-error(name, "argument.unknown")
      return a =={abz: 0.1} b
  }

  enum Mode { fast, slow }

  operator paced<T, R>(value: T) -> R

  impl const fn paced<const mode: Mode>(value: i64) -> i64 requires mode == .fast => value + 1

  impl const fn paced<const mode: Mode>(value: i64) -> str requires mode == .slow => "slow"

  const fn label<T>(value: T) -> str
      requires paced{mode: .fast}(T) -> i64 && paced{mode: .slow}(T) -> str {
      let count = paced{mode: .fast}(value)
      let text = paced{mode: .slow}(value)
      if count > 1 { return text }
      return "none"
  }

  const fn near_text() -> bool {
      # expect-error(constraint, "requires.unmet")
      return near("a", "b")
  }

  const fn loose_text() -> bool {
      # expect-error(operator, "operator.no_candidate")
      return loose("a", "b")
  }

  test option {
      assert near(1.0, 1.05)
      assert loose(1.0, 1.05)
      assert label(1) == "slow"
      assert label(0) == "none"
  }
  ```

  - `near` states the `==` that its body uses, `abs` included.
  - `loose` leaves `abs` out: it is accepted, with a warning.
  - A `str` has an `==` and none that takes `abs`. So `near("a", "b")` rejects
    for the `requires` of `near`, and `loose("a", "b")` for the `==` in the
    body of `loose`.
  - No candidate of `==` declares an `abz`.
  - In `label` both requirements state each use of `paced`. The one that names
    the option given decides, so `count` is an `i64` and `text` a `str`
    (condition 7).

  Conformance planned.

  GEN-7c. **A `requires` of what the body calls (D3).** Where the body
  calls a function, or applies a struct or a native type (NATIVE-8),
  that has a `requires` of its own, the caller states enough to satisfy
  the callee, but for the operators that the callee asks for.

  1. D3 judges a call of a function, or an application of a struct or of
     a native type, that has a `requires` of its own: the body's stated
     requirements make
     that `requires` known to hold, but for the conjuncts of
     condition 6, for what the call gives, a type, the
     type of a value parameter (GEN-13), the value of one or a constant
     worked out from it, a law of a function the body's own parameter
     holds (GEN-18), and the entries of a pack that the call gives on
     (FN-19b) alike.
  2. They make it known where it holds for everything they admit: under
     a membership, for each listed type or value, under `T is S`, for
     S and for every struct that may inherit from it (GEN-3e), under
     `R has S`, for every struct with the fields of S (GEN-59), each that
     the rest of the `requires` does not rule out (GEN-3b), and under
     `||`, where it holds on each side (as GEN-7b, condition 2, has it
     for an operator). The type
     that a signature declares for a value parameter, `const N: i64`
     (GEN-13a), is stated as a `requires` states one: a callee's
     `requires type(N) in {i64, str}` is known to hold for that `N`
     with no `requires` written, and for a `const N: f64` it is not.
  3. A [condition](#terms) on what names no generic parameter and no
     such function holds or does not, as in a declaration that has none.
  4. In a branch that a test of a type selects in an instance, D3
     judges nothing (GEN-7j, condition 2).
  5. In a loop that has its passes in an instance (GEN-7j,
     condition 1), D3 leaves some conditions of that `requires` to the
     passes, where GEN-7j, condition 4, judges them: each that names a
     generic parameter whose argument the loop's name decides. D3 judges
     every other one, but for those of condition 6.

     - The name is one that is a constant in each pass (CTRL-16). It
       decides an argument that is the name itself, a constant worked
       out from it, `k + 1` or `i + N`, or a type that has such a
       constant, at any depth, as a size or a generic argument,
       `list<f64, i>` or `Row<i>`
     - It does not decide `Ps[k]` or the type of a field: an `each` over
       the fields, or over the keys or the types of the pack, states
       what is asked of those (GEN-10h, GEN-17b)
     - The conditions are those that `&&` joins at the top of the
       `requires`, each taken whole: `K == "a" || T == i64` is one
  6. A conjunct is one of the terms that `&&` joins, or the whole
     `requires` where none does. D3 leaves a conjunct of the callee's to
     I13 (GEN-7r) where it holds a
     [named operator requirement](#terms), alone, in an `each` or an
     `any`, under a `!` or beside an `||`, and names what the caller's
     generic parameters decide. One that condition 5 leaves to the passes
     is judged there. The operator is the callee's to use, and the
     callee may come to use another. Where the body is declared, such a
     conjunct chooses no binding: where it would decide between two that
     the callee's `requires` offers (GEN-3c, condition 3), the generic
     is left unresolved (`generic.unresolved`), and the call writes it.
  7. A call of an operator is none of D3's. It is a use of the body's
     own, and D2 judges it (GEN-7b).

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.generic_requires_of_callee

  const fn bounded<T>(a: T) -> T requires T in {i64, f64} => a

  const fn relay<U>(a: U) -> U requires U in {i64, f64} => bounded(a)

  const fn narrow<U>(a: U) -> U requires U == i64 => bounded(a)

  # expect-error(constraint, "requires.unmet")
  const fn bare_relay<U>(a: U) -> U => bounded(a)

  const fn one_only<const X: f64>(v: f64) -> f64 requires X == 1.0 => v

  const fn outer<const Y: f64>(v: f64) -> f64 requires Y == 1.0 => one_only<Y>(v)

  # expect-error(constraint, "requires.unmet")
  const fn bare_outer<const Y: f64>(v: f64) -> f64 => one_only<Y>(v)

  const fn total<T>(a: T, b: T) -> T requires add_(T, T) -> T => a + b

  const fn twice<T>(a: T) -> T => total(a, a)

  const fn add(a: i64, b: i64) -> i64 => a + b

  const fn need<R, ...Ps, ...As>(f: const fn(...{Ps}) -> R, args: ...{As for f}) -> R
      requires each k in arg_keys(As) { As[k] == Ps[k] } => f(...args)

  const fn given_on<R, ...Ps, ...As>(f: const fn(...{Ps}) -> R, args: ...{As for f}) -> R
      requires each k in arg_keys(As) { As[k] == Ps[k] } => need(f, ...args)

  # expect-error(constraint, "requires.unmet")
  const fn bare_given_on<R, ...Ps, ...As>(f: const fn(...{Ps}) -> R, args: ...{As for f}) -> R => need(f, ...args)

  test stated {
      assert relay(1) == 1
      assert narrow(2) == 2
      assert outer<1.0>(2.5) == 2.5
      assert twice(2) == 4
      assert given_on(add, 2, 3) == 5
  }
  ```

  `relay` and `narrow` state enough for `bounded`, and `outer` for
  `one_only`. `bare_relay` rejects where it is declared, though each
  call may give an `i64`, and `bare_outer` though each may give 1.0.
  `twice` states nothing of the `+` that `total` asks for, and is
  accepted (condition 6).
  `given_on` gives `f` and its whole pack on, so the packs of `need`
  are its own, and it states the `each` that `need` requires.
  `bare_given_on` states nothing and rejects where it is declared,
  though each call may give arguments that fit (condition 1).

  GEN-7d. **A conversion a membership authorizes (D4).** Under a
  membership the body may convert, or match a function type, as every
  listed type allows, and not otherwise.

  1. D4 judges a conversion or a function-type match under a membership:
     every listed type that the rest of the `requires` does not rule out
     admits it (GEN-3, GEN-3b). An equality of the type parameter with
     one type, `requires T == i64`, says as much as the membership that
     lists that type alone, `T in {i64}`.
  2. It is judged at any place that expects a type (an annotation, a
     `var`, a result, an operand, an element, an argument; EXPR-5) and
     at a parameter of function type (FN-17).
  3. Under `T is S` a T is given where an S is expected, or a struct
     that S inherits from, as a struct is where its parent is (TYPE-3;
     GEN-3e), and so an `atomic<T>` where an `atomic<S>` is. A
     `list<T>` is no `list<S>`.
  4. In a branch that a test of a type selects in an instance, D4
     judges nothing (GEN-7j, condition 2).

  Deliberate rejections, complete module:

  ```hgl
  module examples.generic_membership_conversion

  abstract struct Base<A> { value: A }

  struct Child<T>: Base<T> { label: str }

  # expect-error(type, "type.mismatch")
  const fn bare_parent<T>(x: Child<T>) -> Base<i64> => x

  # expect-error(type, "type.mismatch")
  const fn str_parent<T>(x: Child<T>) -> Base<i64> requires T in {str} => x

  struct Stamp<A> { a: A }

  const fn stamp_of(s: Stamp<i64>) -> i64 => s.a

  const fn apply_stamp<U>(s: Stamp<U>, f: const fn(Stamp<U>) -> i64) -> i64 => f(s)

  # expect-error(type, "type.mismatch")
  const fn bare_go<T>(s: Stamp<T>) -> i64 => apply_stamp(s, stamp_of)
  ```

  Nothing makes a `Child<T>` a `Base<i64>` for an unresolved `T`, and a
  `Child<str>` is none. Nothing makes `stamp_of` a
  `const fn(Stamp<T>) -> i64` either. Accepted illustration, bounded
  fragment of that module:

  ```hgl
  const fn parent<T>(x: Child<T>) -> Base<i64> requires T in {i64} => x

  const fn go<T>(s: Stamp<T>) -> i64 requires T in {i64} => apply_stamp(s, stamp_of)

  const fn same_parent<T>(x: Child<T>) -> Base<i64> requires T == i64 => x

  const fn whole<T>(x: T) -> i64 requires T == i64 => x

  const fn left_parent<T>(x: Child<T>) -> Base<i64> requires T in {i64, str} && !(T == str) => x
  ```

  Under `requires T in {i64}` the one listed type admits each: a
  `Child<i64>` is a `Base<i64>` (TYPE-3), and `stamp_of` takes a
  `Stamp<i64>`. `same_parent` and `whole` state the same with an
  equality, and in `left_parent` the rest of the `requires` rules the
  `str` out (condition 1).

  GEN-7e. **Each instance selects its own candidate (I1).** D2 and D4
  judge a use once, for every instance. Each instance then selects its
  own candidate, conversion or function, as the same use written with
  the instance's types and values does, and rejects where that use
  would.

  1. I1 judges the candidate of each use of an operator that D2
     admitted, and the conversion or the function of D4: each instance
     selects its own (GEN-5), as the same use written with the
     instance's types and values does, with the output a call requests.
  2. It is one the call's setting admits: a
     [value candidate](#terms) in a node's hook or a value function and,
     where a graph is built, a [temporal candidate](#terms) before a
     value candidate that would be [lifted](#terms), no candidate that a
     `var` mark excludes (GEN-5b), and the value candidate for an
     all-scalar call.
  3. An assignment into a connection whose type has no temporal
     candidate rejects here (GEN-16, GEN-21).

  Accepted illustration, complete module:

  ```hgl
  module examples.generic_instance_candidate

  operator kind_of<V>(value: V) -> i64

  impl const fn kind_of(value: i64) -> i64 => 1
  impl const fn kind_of<T>(value: T) -> i64 requires !(T == i64) => 2

  const fn wrap<U>(value: U) -> i64 requires kind_of(U) -> i64 => kind_of(value)

  test own_candidate {
      assert wrap(7) == 1
      assert wrap(true) == 2
  }
  ```

  The instance `wrap(7)` makes selects the first candidate of `kind_of`,
  and the one `wrap(true)` makes the second. Deliberate rejection,
  bounded fragment: with `operator amb<A, B>(a: A, b: B) -> i64`,
  candidates for `(i64, B)`, for `(A, i64)` and for `(A, B)`, and
  `const fn pair<T>(a: T, b: T) -> i64 => amb(a, b)`, `pair` is accepted
  where declared, as the third candidate takes every `T`, and
  `pair("a", "b")` selects it. `pair(1, 1)` rejects at that call
  (`operator.ambiguous`), as `amb(1, 1)` does (GEN-6).

  GEN-7f. **What the selected candidate asks (I2).** What the candidate
  an instance selects marks `var` or `const`, or expects, is checked in
  that instance: D2 does not check it.

  1. I2 judges what the selected candidate asks of the call: a `var`
     parameter is given a place (FN-15), a `const` parameter a constant,
     and no `expect` of it is false of the constants the call gives
     (FN-20).

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.generic_instance_asks

  operator bump<T>(value: T) -> i64

  impl const fn bump<T>(value: T) -> i64 => 2
  impl const fn bump(var value: i64) -> i64 {
      value += 1
      return 1
  }

  const fn through<T>(value: T) -> i64 => bump(value)

  test admitted {
      assert through("a") == 2
  }

  test place_asked {
      # expect-error(name, "binding.immutable")
      assert through(3) == 1
  }
  ```

  The first candidate admits the body of `through`, and `through("a")`
  selects it. `through(3)` selects the second, whose `var` parameter the
  immutable `value` cannot be given: that instance rejects, as
  `bump(value)` written with an `i64` parameter would.

  GEN-7g. **The type the selected candidate gives (I3).** Candidates of
  one operator may give different types, so what a call in the body is,
  and whether the body may use it so, is settled in each instance.

  1. I3 judges the type the selected candidate gives: the call is of
     that type in the instance, and each use the body makes of it is
     judged there, as for the same body written with the instance's
     types.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.generic_instance_result

  operator fetch<T, R>(value: T) -> R

  impl const fn fetch<T>(value: T) -> i64 => 5
  impl const fn fetch(value: i64) -> str => "other"

  const fn inferred<T>(value: T) -> i64 {
      let answer = fetch(value)
      return answer
  }

  const fn asked<T>(value: T) -> i64 {
      let answer: i64 = fetch(value)
      return answer
  }

  operator items_of<T, C>(value: T) -> C

  impl const fn items_of<T>(value: T) -> list<i64, 2> => [1, 2]
  impl const fn items_of(value: i64) -> list<i64, 3> => [value, value + 1, value + 2]

  const fn first_of<T>(value: T) -> i64 => items_of(value)[0]

  test own_result {
      assert inferred("s") == 5
      assert asked(3) == 5
      assert first_of(5) == 5
      assert first_of("s") == 1
  }

  test result_does_not_fit {
      # expect-error(type, "type.mismatch")
      assert inferred(3) == 5
  }
  ```

  In the instance `inferred(3)` makes, `fetch(value)` selects the second
  candidate, `answer` is a `str`, and `return answer` does not fit.
  `asked(3)` is 5: its `let` requests an `i64`, which the second
  candidate does not give. Each instance of `first_of` indexes the list
  its own candidate gives.

  GEN-7h. **A body that gives no result (I4).** A type parameter that is
  the result may be bound to none (GEN-1). The body is then that of a
  function with no result.

  1. I4 judges a body that gives no result, a type parameter being bound
     to none: it is judged as that of a function that declares no result
     (FN-7).

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.generic_no_result

  fn record(value: i64) {
  }

  fn plus_one(value: i64) -> i64 => value + 1

  fn through<R>(f: fn(i64) -> R, a: i64) -> R => f(a)

  fn returned<R>(f: fn(i64) -> R, a: i64) -> R { return f(a) }

  fn counted(count: i64) -> i64 => through(plus_one, count)

  fn recorded(count: i64) {
      through(record, count)
  }

  fn rejected(count: i64) {
      # expect-error(type, "type.mismatch")
      returned(record, count)
  }

  test gives_result {
      assert eval counted(count: [1, 2]) == [2, 3]
  }
  ```

  `record` gives none, so R is none in the instance
  `through(record, count)` makes: its body `=> f(a)` is a statement. In
  the instance of `returned`, `{ return f(a) }` returns a value where
  the function declares no result, and rejects.

  GEN-7i. **A constant index (I5).** An index and a list's size may each
  be a constant that a generic argument decides. Whether the index is
  within the size is known only where both are, in the instance.

  1. I5 judges a constant index of a `list<V, N>` or of an
     `atomic<list<V, N>>` (EXPR-7), where the size or the index
     is a generic value parameter or is worked out from one, so that the
     two are known together only here.

  Accepted illustration, complete module:

  ```hgl
  module examples.generic_constant_index

  const fn head<T, N>(xs: list<T, N>) -> T => xs[0]

  test index {
      let xs: list<i64, 2> = [7, 8]
      assert head(xs) == 7
  }
  ```

  `head` is accepted where declared (GEN-7a, condition 2). Deliberate
  rejection, bounded fragment: `head(none)` for a `none` that is a
  `list<i64, 0>` rejects at that call (EXPR-7; GEN-33, proposed:
  `list.index`).

  An index that a loop's name gives (CTRL-16), bounded fragment, with
  `xs` a connection of `list<f64, 2>`:

  ```hgl
  fn total<const N: i64>(xs: list<f64, 2>) -> f64 {
      var sum = xs[0]
      for i in 1..<N { sum = sum + xs[i] }
      return sum
  }
  ```

  `total` is accepted where declared, and so is `total<2>(xs)`.
  `total<3>(xs)` rejects at that call (EXPR-7; GEN-33, proposed:
  `list.index`): in the pass where `i` is 2, `xs[i]` is outside the list.

  GEN-7j. **What a generic argument unrolls or selects (I6).** A loop over
  what a generic argument decides has its passes only in an instance, and what
  each composes is checked there.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.generic_pass

  const fn share<const I: i64>() -> f64 requires I in {0, 1} => 0.5

  fn summed<const N: i64>(price: f64) -> f64 {
      var sum = price
      for i in 0..<N { sum = sum + share<i>() }
      return sum
  }

  fn two(price: f64) -> f64 => summed<2>(price)

  fn three(price: f64) -> f64 {
      # expect-error(constraint, "requires.unmet")
      return summed<3>(price)
  }

  test pass {
      assert eval two(price: [1.0]) == [2.0]
  }
  ```

  `summed` is accepted where declared, and so is `summed<2>(price)`.
  `summed<3>(price)` rejects at that call: in its third pass `I` is 2
  (condition 4).

  The branch of a constant `if` in such a pass, on `key in arg_keys(Ps)` or on
  `T is S` or `T has S`, is checked in the instance too. So are a pack given to a call,
  what the `requires` of a callee asks of the loop's name, and what a slice
  takes.

  1. **The loops.** A loop unrolled, as a statement or as a loop form
     (EXPR-17, FN-19), has its passes only where what it is over is known, and
     what each pass composes is judged here. It is over one of these:
     - The keys of a pack among the declaration's generic parameters (GEN-17)
     - The fields of a struct that a type parameter stands for (GEN-10), or
       whose fields a generic argument gives (TYPE-26e), and their names
       (TYPE-29)
     - A compile-time constant of `list<str>` naming a generic parameter, in a
       loop that gives fields (FN-19e, TYPE-28); the loop's name is a
       constant `str` in each pass (CTRL-16)
     - A range whose bounds are both compile-time constants (GEN-8c), at least
       one of which names a generic value parameter, or the name of a loop of
       this list (EXPR-16); any other range is GEN-7a's (condition 4)
     - A fixed-size list whose size names a generic value parameter
     - In a `for` statement or a list, set, or dictionary loop form
       (CTRL-15, EXPR-17), an ordinary list, set, or dictionary whose passes
       a generic argument determines; the loop names stay ordinary values
       (CTRL-15)
  2. **The branches.** The branch a constant `if` selects where a generic
     argument decides it is judged here:
     - In a pass, by a condition that names a generic value parameter or the
       name of such a loop
     - In a pass or outside one, by `key in arg_keys(Ps)` for such a pack
     - In a pass or outside one, by `name in field_names(S)` (TYPE-29) where
       the name or S names a generic parameter. Where the loop, over a constant
       list of names, names none, its passes are those of the declaration, and
       of each pass this branch alone is the instance's (FN-19e, condition 6)
     - In a pass or outside one, by a constant condition that holds a `T is S`
       or a `T has S` naming a generic parameter (EXPR-34, GEN-59, CTRL-16)

     Where such a test of a type selects, D1 to D4 judge neither branch. The
     one selected is judged here alone, its operators, its conversions and the
     `requires` of what it calls included, as the same branch written with the
     instance's types and values.
  3. **A pack given to a call** (FN-19). The parameter each entry is bound to,
     and whether it fits, are judged here. A `requires` of the callee is D3's
     and I13's (GEN-7c, GEN-7r), but for what condition 4 judges and in a
     branch of condition 2 that a test of a type selects.
  4. **What a callee requires.** Each condition of a `requires` that D3 leaves
     to the passes (GEN-7c, condition 5) is judged in each pass, as in the
     same call or application written with the value the name has there and
     with the instance's types and values.
     - Where it does not hold it rejects with `requires.unmet`, at the call
       that GEN-7p names.
     - A branch that a pass does not compose is not judged, so
       `if k == "bid" { weight<k>() }` guards its call.
     - Where there is no pass there is nothing to judge.
  5. **A slice** of a tuple, a fixed-size list or a pack (EXPR-35, FN-19d),
     where a generic argument decides which elements it takes. Judged here are
     those elements, the type of the slice, and each use the body makes of it.
     A constant step of 0 that a generic argument decides is I8's (GEN-7l).

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.generic_unrolled

  fn tagged<R, ...Ps, ...As, const key: str = "key">(
      f: fn(...{Ps}) -> R,
      args: ...{As for f without key},
  ) -> R {
      let given = {for arg in arg_keys(Ps):
          if arg == key { "fixed" } else if arg in arg_keys(As) { args[arg] }}
      return f(...given)
  }

  fn labelled(key: str, price: f64) -> str => key

  fn numbered(key: i64, price: f64) -> f64 => price

  fn two(price: f64) -> str => tagged(labelled, price)

  fn three(price: f64) -> f64 {
      # expect-error(type, "type.mismatch")
      return tagged(numbered, price)
  }

  fn stairs<const N: i64>(x: i64) -> i64 {
      var sum = x
      for i in 0..<N {
          for j in 0..<i { sum = sum + j }
      }
      return sum
  }

  test passes {
      assert eval two(price: [1.5]) == ["fixed"]
      assert eval stairs<4>(x: [1]) == [5]
  }
  ```

  - **`tagged`.** Its loop is over the keys of `Ps`, which each instance knows
    (condition 1). In the instance `tagged(labelled, price)` makes, the pass
    for `key` gives `"fixed"` and the pass for `price` the argument. In the
    instance for `numbered` the pass for `key` gives a `str`, and
    `f(...given)` gives it to a parameter that is an `i64`: that instance
    rejects (condition 3).
  - **`stairs<4>`.** In this instance `i` is a constant in each pass of the
    outer loop, so the inner loop has its passes there too, and `j` is a
    constant in each (condition 1, CTRL-16). It is 0, then 0 and 1, then 0, 1
    and 2, which with the 1 of `x` add up to 5.

  What a function called in a pass requires (condition 4). Accepted
  illustration and deliberate rejections, complete module:

  ```hgl
  module examples.generic_requires_in_pass

  const fn weight<const K: str>() -> f64 requires K in {"bid", "ask"} => 0.5

  const fn scaled<const K: str, T>(value: T) -> f64 requires K in {"bid", "ask"} && T in {i64, f64} => 0.5

  fn weighted<R, ...Ps>(f: fn(...{Ps}) -> R, price: f64) -> f64 {
      var sum = price
      for k in arg_keys(Ps) { sum = sum + weight<k>() }
      return sum
  }

  const fn known<...Ps>(args: ...{Ps}) -> f64 {
      var sum = 0.0
      for k in arg_keys(Ps) {
          if k == "bid" || k == "ask" { sum += weight<k>() }
      }
      return sum
  }

  # expect-error(constraint, "requires.unmet")
  const fn unstated<T, ...Ps>(value: T, args: ...{Ps}) -> f64 {
      var sum = 0.0
      for k in arg_keys(Ps) { sum += scaled<k>(value) }
      return sum
  }

  const fn stated<T, ...Ps>(value: T, args: ...{Ps}) -> f64 requires T in {i64, f64} {
      var sum = 0.0
      for k in arg_keys(Ps) { sum += scaled<k>(value) }
      return sum
  }

  fn spread(bid: f64, ask: f64) -> f64 => ask - bid

  fn sized(bid: f64, size: f64) -> f64 => bid * size

  fn both(price: f64) -> f64 => weighted(spread, price)

  fn other(price: f64) -> f64 {
      # expect-error(constraint, "requires.unmet")
      return weighted(sized, price)
  }

  test in_pass {
      assert eval both(price: [1.0]) == [2.0]
      assert known(bid: 1, size: 2) == 0.5
      assert stated(3, bid: 1, ask: 2) == 1.0
  }
  ```

  - `both` gives `weight` the keys `bid` and `ask`, and it takes each. `other`
    gives it `size` in its second pass, and rejects.
  - In `known` the `if` composes the call for `bid` alone.
  - What `scaled` requires of `K` is left to the passes in `unstated` and in
    `stated`. What it requires of `T` is not, as `k` does not decide `T`:
    `unstated` rejects where it is declared, and `stated` states it (GEN-7c,
    condition 5).

  GEN-7k. **The instances a call makes (I7).** One instance may call
  for another. A call that would make instances without end rejects.

  1. I7 judges the instances a call makes: the one its generic arguments
     name, and those that instance's body calls for, at any depth,
     within the implementation's bound (GEN-13).
  2. Where I7 does not hold, the program rejects as GEN-13 says.

  Deliberate rejection, complete module:

  ```hgl
  module examples.generic_instance_limit

  const fn climb<const N: i64>(x: i64) -> i64 {
      if x <= 0 { return N }
      return climb<N + 1>(x - 1)
  }

  # expect-error(type, "generic.instance_limit")
  const fn climbed() -> i64 => climb<0>(3)
  ```

  `climb<N>` calls for `climb<N + 1>` whatever `x` is, so `climb<0>(3)`
  makes `climb<0>`, `climb<1>` and on without end where the program is
  compiled, and rejects at that call, though a run of it would return 3.

  GEN-7l. **The value of a constant (I8).** A rule that rejects a
  constant for its value, a duplicate label or a size that is no size,
  is applied where the value is known: in the instance, for a constant a
  generic argument decides, D2 and D3 aside.

  1. As I5 judges an index, so every other rule that rejects for the
     value of a constant is judged here, where the constant is a generic
     value parameter or is worked out from one (UNIT-13). That head
     decides which rules they are.
  2. Such as: a `switch` label that duplicates another (CTRL-6), a size
     that is no size (TYPE-10, TYPE-11), a number or a name that is no
     member of its enum (TYPE-7), a key or a member written twice in a
     dictionary or a set (EXPR-9), a slice's step of 0 (EXPR-35), a
     duration or a key that TIME-8 bounds, and a constant expression
     that fails where a constant is required (ERR-9).
  3. The rejection of a call by an `expect` of the function it calls is
     among them (FN-20), and for it a `Type` that names a type
     parameter, `type(x)` of an `x: T`, is such a constant too
     (TYPE-18).
  4. The `requires` of what the body calls or applies is not among them:
     D3 and I13 judge it, the value of a constant included, or I6 does,
     in a branch that a test of a type selects in an instance (GEN-7j,
     condition 2) and for what it asks of a loop's name (GEN-7j,
     condition 4).

  Accepted illustration, complete module:

  ```hgl
  module examples.generic_constant_value

  const fn pick<const K: i64>(v: i64) -> str {
      switch v {
          case 1: return "one"
          case K: return "other"
      }
      return "none"
  }

  test distinct_label {
      assert pick<2>(2) == "other"
      assert pick<2>(1) == "one"
  }
  ```

  `pick` is accepted where declared, and so is `pick<2>(v)`. Deliberate
  rejection, bounded fragment: `pick<1>(v)` rejects at that call
  (`switch.duplicate_label`), the report naming the instance `pick<1>`
  and the label `K`.

  A label that a loop's name gives (CTRL-16), bounded fragment:

  ```hgl
  const fn matches<...Ps>(key: str, args: ...{Ps}) -> i64 {
      var found = 0
      for k in arg_keys(Ps) {
          switch key {
              case "all": found += 1
              case k: found += 1
              default:
          }
      }
      return found
  }
  ```

  `matches` is accepted where declared, and so is
  `matches("bid", bid: 1, ask: 2)`. `matches("bid", bid: 1, all: 2)`
  rejects at that call (`switch.duplicate_label`): in its second pass
  both labels are `"all"`.

  GEN-7m. **The delta of a type parameter (I9).** A `delta<T>` is
  whatever the delta of the instance's type is, so whether that type has
  one, how it is read and what the body does with it are checked in the
  instance.

  1. I9 judges the delta of a type that names a type parameter: a
     `delta` type the body writes of one, `delta<T>` or `delta<Box<T>>`,
     and the delta that `delta_value` of an endpoint of such a type
     gives, its type written in the body or not (ERR-14).
  2. It stays as written where it is declared and is the delta of the
     instance's type here (TYPE-16).
  3. A type that has none rejects (`delta.unsupported_shape`, not
     `signal.position`): a `signal` and, proposed, a `Type` or
     a type that holds one (TYPE-19).
  4. A read of the delta of what the instance makes a window of a
     duration rejects where its place is neither a `result` nor a
     `delta<T>?` (TYPE-11): a place of `result<delta<T>, error>` or of
     `delta<T>?` is one that every instance that has a delta admits
     (ERR-14).
  5. Each use the body makes of that delta is judged here too, as for
     the same body written with the instance's types: a property it
     reads, `change.value`, and the type of the place it is given to.

  Accepted illustration, complete module:

  ```hgl
  module examples.generic_delta

  fn watch<T>(x: T) -> bool {
      when modified(x) {
          let d: result<delta<T>, error> = delta_value(x)
          return true
      }
  }

  fn counted(count: i64) -> bool => watch(count)

  test delta_of_instance {
      assert eval counted(count: [1, 2]) == [true, true]
  }
  ```

  `watch` is accepted where declared, and so is `watch(count)`.
  Deliberate rejections, bounded fragment, with `tick` a `signal` and
  `prices` a connection of `rolling_window<f64, 3s, 2s>`: `watch(tick)`
  rejects at that call (`delta.unsupported_shape`), the report naming
  the instance and the `delta<T>`. `watch(prices)` is accepted; with
  `let d: delta<T> = delta_value(x)` in the body's place it rejects at
  that call (`payload.unguarded`), and `watch(count)` is still accepted.

  A use of the delta (condition 5), bounded fragment, with `price` a
  connection of `i64`, `quote` one of `atomic<Quote>` and `reading` one
  of `atomic<Reading>`:

  ```hgl
  struct Quote { bid: i64 }
  struct Reading { value: i64 }

  fn changed<T>(value: T?) -> bool {
      when {
          let change = delta_value(value)
          let update: delta<T> = change.value
          return true
      }
  }
  ```

  `changed` is accepted where declared, and so is `changed(price)`.
  `changed(quote)` rejects at that call (`member.unknown`): `change` is a
  `Quote` there (TYPE-16a), which has no `value`. `changed(reading)`
  rejects at that call too (`type.mismatch`): `change` is a `Reading`,
  so `change.value` is an `i64`, and `update` takes a `Reading`.

  GEN-7n. **A pack expansion given to a struct or a native type (I10).**
  `Pair<...Ts>` gives a struct or a native type as many arguments as the
  pack holds, a number only an instance knows.

  1. I10 judges an application of a generic struct or of a generic
     native type (NATIVE-8) in which an argument is an expansion of a
     type pack among the declaration's generic parameters (GEN-10),
     `Pair<...Ts>` or `Link<...Ts>`, wherever the body writes it: in
     an annotation, a construction or a generic argument.
  2. The expansion stands for as many arguments as its pack holds in the
     instance, and the struct or the native type takes the whole list,
     the arguments written beside the expansion with those, or does not,
     as in the same application written with the instance's types. Once
     the argument count fits, the expanded arguments are judged as in
     that written application: an expanded row of `frame<...Ts>` is
     judged by I14 (GEN-7s, FRAME-2), an expanded `signal` by I11
     (GEN-7o), and any `requires` of the applied type by D3 and I13
     (GEN-7c, GEN-7r).

  Accepted illustration and deliberate rejections, bounded fragment:

  ```hgl
  struct Pair<A, B> { fields: tuple<A, B> }

  native type Link<A, B>

  const fn check<...Ts>(xs: tuple<...Ts>) -> bool {
      let p: Pair<...Ts>? = null
      return true
  }

  const fn check_link<...Ts>(xs: tuple<...Ts>) -> bool {
      let link: Link<...Ts>? = null
      return true
  }

  const fn flagged<...Ts>(xs: tuple<...Ts>) -> bool {
      let p: Pair<bool, ...Ts>? = null
      return true
  }
  ```

  `Pair` and `Link` each take `...Ts` for a pack of two, and `Pair` takes
  `Pair<bool, ...Ts>` for a pack of one. `check((1, 2))`,
  `check_link((1, 2))` and `flagged((1,))` are accepted. `check((1,))`,
  `check_link((1,))` and `flagged((1, 2))` each reject at that call
  (`generic.argument_count`), the report naming the instance and the
  application. With `...Ts{3:*}`, `check` and `check_link` reject where
  they are declared: no length the pack admits fits (GEN-7a, condition 3).

  Proposed illustration and deliberate rejections, complete module, a
  pack expansion as the row of a `frame` (`core.table` is FRAME-11's and
  `frame.row_type` is FRAME-13's):

  ```hgl
  module examples.frame_pack_expansion

  use core.table::{frame}

  struct Bid { price: f64 }

  const fn check_frame<...Ts>(xs: tuple<...Ts>) -> bool {
      let rows: frame<...Ts>? = null
      return true
  }

  fn probe<...Ts>(xs: ...Ts) -> i64 {
      let rows: frame<...Ts>? = null
      return 0
  }

  fn signal_row(tick: signal) -> i64 {
      # expect-error(type, "signal.position")
      return probe(tick)
  }

  test admitted_row {
      assert check_frame((Bid(price: 1.0),))
  }

  test scalar_row {
      # expect-error(type, "frame.row_type")
      assert check_frame((1,))
  }

  test wrong_count {
      # expect-error(type, "generic.argument_count")
      assert check_frame((1, 2))
  }
  ```

  `check_frame((Bid(price: 1.0),))` fits I10's count and I14's row check
  (FRAME-2). `check_frame((1,))` fits I10's count and rejects by I14
  because `i64` is no concrete struct. `check_frame((1, 2))` rejects by
  I10 for giving two arguments where `frame` takes one. `probe(tick)`
  fits I10's count and rejects at the call by I11 (`signal.position`,
  GEN-7o), not I14. Conformance planned.

  GEN-7o. **A type parameter or pack element bound to `signal` (I11).**
  A `signal` is no part of another type. Where an instance binds a type
  parameter or an element of a type pack to one, the body is checked as
  if it were written with `signal`.

  1. I11 judges a type parameter, or an element of a type pack, that the
     instance binds to `signal`, with `?` or without: the body is judged
     as the same body written with `signal` is, wherever a `signal` is
     no part of another type (TYPE-12, TYPE-14). `delta<T>` with `T`
     bound to `signal` is I9's (`delta.unsupported_shape`, GEN-7m) and
     not I11's.
  2. That is: a connection of that type as an entry of a tuple, a list
     or a set written out, or as a key or a value of a dictionary
     written out (EXPR-8, EXPR-9), or given to a field whose type
     is a type parameter or the nullable of one that this connection
     decides (TYPE-5, GEN-2); and a type the body writes with the
     parameter or with an expansion of the pack that is none for a
     `signal`, `tuple<T, f64>`, `Box<T>`, `tuple<...Ts>`, `Pair<...Ts>`,
     `frame<...Ts>` (GEN-7n) or a local's `T`.
  3. A field whose parameter the constructor's written arguments, the
     type expected or another field decides has that type where the body
     is declared, and D1 judges what it is given.

  Accepted illustration, complete module:

  ```hgl
  module examples.generic_signal

  fn second_of<T>(x: T, bid: f64) -> f64 => (x, bid)[1]

  fn priced(bid: f64) -> f64 => second_of(bid, bid)

  fn packed<...Ts>(xs: ...Ts) -> i64 {
      let held: tuple<...Ts>? = null
      return 0
  }

  fn packed_bid(bid: f64) -> i64 => packed(bid)
  ```

  `second_of` and `packed` are accepted where declared, and so are
  `second_of(bid, bid)` and `packed(bid)`. Deliberate rejections,
  bounded fragment: with `tick` a `signal`, `second_of(tick, bid)`
  rejects at that call (`signal.position`), the report naming the
  instance and the entry `x`: `tuple<signal, f64>` is no type (EXPR-8);
  `packed(tick)` rejects at that call (`signal.position`), the report
  naming the instance and `tuple<...Ts>` (the inner `tuple<signal>`
  rejects before the outer `?`, TYPE-14).

  GEN-7p. **Where an instance rejects.** A body's fault in one instance
  is reported at the call, written outside every generic body, that led
  to that instance, since the declaration itself is sound.

  1. An instance in which an entry of I1 to I6 or I8 to I15 does not
     hold rejects at the call that makes the instance, with the code its
     entry gives.
  2. The report names the instance and what in the body does not hold:
     the call in the body, where the entry judges one, and else the
     statement, the expression or the type.
  3. Where one instance makes another, the call rejected is the one
     written outside every generic body, and the report names each
     instance on the way.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.generic_instance_report

  operator shown<T, R>(value: T) -> R

  impl const fn shown<T>(value: T) -> str => "value"
  impl const fn shown(value: i64) -> i64 => value

  const fn label<T>(value: T) -> str {
      let text = shown(value)
      return text
  }

  const fn relabel<T>(value: T) -> str => label(value)

  test through_two {
      assert relabel(true) == "value"
  }

  test rejects_outside {
      # expect-error(type, "type.mismatch")
      assert relabel(7) == "value"
  }
  ```

  `relabel(7)` makes the instance `relabel<i64>`, which makes
  `label<i64>`, in which `return text` does not fit. The call rejected
  is `relabel(7)`, written in the test, and the report names both
  instances and `shown(value)`, the call in the body.

  GEN-7q. **A value required of an input the body cannot guard (I12).**
  A place that requires a value of a struct, a tuple or a fixed list
  needs `all_valid` of it (TIME-1), and a body may ask that only of an
  input its declaration makes a type with children (TIME-9). Where it
  may not, each instance is judged for the guard the body has.

  1. I12 judges a place that requires a value (ERR-14) of an input, or
     of a child of one, whose type names a type parameter and which
     neither the declared type nor the `requires` makes a type with
     children (TIME-9): `a: T` or `a: T?` with nothing said of `T`, or
     with `requires T in {i64, Quote}`.
  2. Where it is declared such a body is accepted under the guard it
     writes, `valid(a)` or the default admission. It can write no more:
     `all_valid(a)` rejects there (`endpoint.argument`, TIME-9). A read
     that no guard dominates rejects there, as in any body (TIME-4).
  3. An instance that gives that input a type with a plain abstract
     struct in it, `Shape` or `dict<str, Shape>`, has no value to read
     (TIME-9a, condition 3). It rejects whatever its guard
     (`type.mismatch`), but where that condition admits what the place
     asks, as a null test or `len(a)`. One in which that type is one of
     which a connection holds no ordinary value (TYPE-12) — such as a
     `signal`, a struct whose own or parent's declaration writes a
     window, or a type holding such a struct outside the argument of a
     `delta` — has no value to read either, and rejects whatever its
     guard (`type.not_ordinary`). Of the others, one in which its type
     is a struct, a tuple, a fixed list or the nullable of one rejects
     (`payload.unguarded`): `valid(a)` admits no whole read of one
     (TIME-1). So `a: T` given a `Quote` rejects, and `a: T?` given a
     `Quote?`. For every other instance, reading the input whole yields
     its ordinary value type (TYPE-9, TYPE-11g, TYPE-12), with each
     `atomic<V>` as `V` and each `rolling_window<V, Max, Min>` as
     `list<V>` at any depth outside the argument of a `delta`, and each
     use the body makes of that value is judged as in the same body
     written with the instance's types: so `return a`, `out.f = a`,
     `return double(a)` or `var x = a; return x` rejects
     (`type.mismatch`) wherever a `list<V>` (or `dict<K, list<V>>`,
     `Box<list<V>>`) stands for a window place whose arrival type is not
     that `list<V>` (TIME-7d, TYPE-11g). An instance in which every such
     use holds is accepted.
  4. Where the declared type or the `requires` makes the input a type
     with children, `list<T>`, `list<T, 2>`, `requires S in struct`,
     `requires S is Shape` (GEN-3e), `requires S has Quote` (GEN-59) or
     `requires S == Quote`, the body can write `all_valid(a)`. D1 judges
     its guard where it is declared, as in a declaration that has no
     generic parameter, and I12 judges all of condition 3 except its
     `payload.unguarded` guard check: whether there is an ordinary value
     to read and each use the body makes of that value's type in the
     instance. Under a membership the read must be admitted for every
     listed type, as a conversion must (D4): with
     `requires S in {Quote, dict<str, i64>}` a whole read of `a` needs
     `all_valid(a)`, though `valid(a)` would admit that of the
     dictionary (TIME-1).
  5. `return a`, `out = a` and `out.f = a` require a value of `a`
     (TIME-7e), and are judged here like any other whole read. Passing
     the change on writes `delta_value(a)`, which reads no value whole
     and is judged by I9 instead (GEN-7m); reading `delta_value(a)` in
     a `result<delta<T>, error>` place and returning its `ok` value is
     the form that admits every instance that has a delta, duration and
     sampled windows included.
  6. A generic node that needs a struct whole in every instance takes
     an `atomic<T>`.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.generic_whole_read

  struct Quote {
      bid: f64
      ask: f64
  }

  const fn double<V>(x: V) -> V => x

  fn twice<T>(a: T) -> T {
      when valid(a) { return double(a) }
  }

  fn bare<T>(a: T) -> T {
      when valid(a) { return a }
  }

  fn complete(a: Quote) -> Quote {
      when all_valid(a) { return double(a) }
  }

  fn pass<T>(a: T) -> T {
      when modified(a) { return delta_value(a) }
  }

  fn counted(count: i64) -> i64 => twice(count)

  fn named(name: str) -> str => twice(name)

  fn whole(q: Quote) -> Quote => complete(q)

  fn passed(q: Quote) -> Quote => pass(q)

  fn partial(q: Quote) -> Quote {
      # expect-error(phase, "payload.unguarded")
      let half = twice(q)
      return half
  }

  fn partial_return(q: Quote) -> Quote {
      # expect-error(phase, "payload.unguarded")
      let half = bare(q)
      return half
  }

  test whole_read_of_instance {
      assert eval counted(count: [1, 2]) == [1, 2]
      assert eval named(name: ["a"]) == ["a"]
  }
  ```

  `twice` and `bare` are accepted where declared: nothing makes `T` a
  type with children, so `valid(a)` is all either can ask. `twice(count)`
  and `twice(name)` are accepted. `twice(q)` and `bare(q)` both reject at
  the call, the report naming the instance and `double(a)` or `return a`:
  a `Quote` given to a value function or returned by name is read whole,
  and `valid(a)` holds once the bid alone has published. `complete` names
  its `Quote`, asks `all_valid` of it and is accepted. `pass(q)` is
  accepted: `delta_value(a)` publishes `a`'s delta and reads nothing
  whole. Deliberate rejection, bounded fragment: `twice` written with
  `when all_valid(a)` rejects where it is declared (`endpoint.argument`),
  whatever its calls give.

  Accepted illustration, bounded fragment, a `requires` that makes the
  input a type with children (condition 4):

  ```hgl
  abstract struct Shape { name: str }

  const fn double<V>(x: V) -> V => x

  fn doubled<T>(a: T) -> T requires T is Shape {
      when all_valid(a) { return double(a) }
  }
  ```

  With `when valid(a)` it rejects where it is declared
  (`payload.unguarded`), with no call.

  GEN-7r. **The operators a called function asks for (I13).** What a
  function's `requires` asks of an operator lies between that function
  and the types it is given. A caller states none of it (GEN-7c), so it
  is judged where the types are known.

  1. I13 judges each conjunct that D3 leaves to it (GEN-7c,
     condition 6): the instance rejects where the conjunct does not hold
     of what the call or application gives, as the same call or
     application written with the instance's types and values does
     (`requires.unmet`). A call or an application in a pass or a branch
     of GEN-7j is judged where the instance composes it, and not
     otherwise (CTRL-16).
  2. The report names the function called, or the struct or the native
     type applied, and the requirement that does not hold, beside the
     instances that led there (GEN-7p).
  3. A struct or a native type (NATIVE-8) applied outside a body — in
     the signature of a declaration, `-> Box<T>` or `-> Sum<T>`, in a
     generic struct, as the type of a field or as a parent, or in a
     generic native type, as the type of a property — is no body entry
     of I13 (GEN-7, condition 4), and is judged in the same way when the
     declaration is called or applied: what the applied type's
     `requires` asks of an operator is stated by no declaration that
     applies it, and rejects (`requires.unmet`) at the call, or at the
     application, that gives the types.
  4. A law of a function that the body's own parameter holds is, in such
     a conjunct too, what the body's `requires` states of it (GEN-18b).
  5. So what a call must meet is built from the `requires` of the
     functions called and the structs and native types applied, at any
     depth, and is written nowhere. It takes no
     part in selection: a candidate whose body calls `total`, and that
     states nothing, is selected for a `bool` too, and that call
     rejects. One that leaves such a type to another candidate states
     `add_(T, T) -> T` itself (GEN-5, A6).

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.generic_callee_operator

  const fn total<T>(a: T, b: T) -> T requires add_(T, T) -> T => a + b

  const fn twice<T>(a: T) -> T => total(a, a)

  const fn four_times<T>(a: T) -> T => twice(twice(a))

  operator doubled<T>(a: T) -> T

  impl const fn doubled<T>(a: T) -> T requires add_(T, T) -> T => a + a

  const fn stated<T>(a: T) -> T requires doubled(T) -> T => doubled(a)

  # expect-error(operator, "operator.no_candidate")
  const fn unstated<T>(a: T) -> T => doubled(a)

  test operator_of_the_callee {
      assert twice(2) == 4
      assert four_times(1.5) == 6.0
      assert stated(2) == 4
  }

  test no_such_operator {
      # expect-error(constraint, "requires.unmet")
      assert four_times(true)
  }
  ```

  `twice` and `four_times` call functions alone, and state nothing.
  `four_times(true)` rejects: a `bool` has no `+`, which `total` asks
  for, and the report names `four_times`, `twice`, `total` and
  `add_(T, T) -> T`. `doubled` is an operator, so a body that calls it
  uses it and states it, as `stated` does. `unstated` rejects where it
  is declared (GEN-7b). Conformance planned.
  GEN-7s. **A key or a row that a type parameter or pack decides (I14).**
  In a body a type parameter or a type pack may stand in a set's element
  or a dictionary's key, `set<T>`, `set<tuple<...Ts>>` or
  `set<tuple<str, T>>`, before `with key`, `set<T with key {.id}>`, and
  as the row of a table, `frame<T>` or `frame<...Ts>`.

  1. Of a key, I14 asks of the type that the instance gives what is asked of
     one written out: that a key may hold it (TYPE-1, TYPE-14) and, where the
     parts of a key follow, that it is a struct with each field they
     name, of a type that a key may hold (TYPE-25, conditions 3 and 10).
  2. The report names the instance and the type in the body, or, for
     `member.unknown` and the `key.unstable` or the `key.form` of a part,
     that part.
  3. What the declaration's `requires` says of the parameter is judged
     where it is declared (D1).
  4. A key's type that the body writes out is no entry here. Of an `x: T`
     given to a `set<Instrument>`, the instance does not ask by its type
     whether it holds an `f64`: one that does fails as the program runs
     (TYPE-1).
  5. Of a row, `frame<T>`, `frame<...Ts>` (once I10 admits its argument
     count, GEN-7n), or `frame<Box<T>>` with a generic struct `Box`, I14
     asks that the resulting row type be one a frame may have (FRAME-2),
     and nothing that condition 1 asks: a row may hold an `f64`. An
     ill-formed row type rejects with its own code and not I14's
     (FRAME-13): `delta.unsupported_shape` for `delta<signal>` (I9,
     GEN-7m, TYPE-16a), `signal.position` for any other `signal` (with
     `?` or without; I11, GEN-7o), `endpoint.position` for an `endpoint`
     type, and `type.not_ordinary` for a non-ordinary type under `?`
     (TYPE-14). The report names the instance,
     the type in the body and, where one is at fault, the field. `hinted` of
     [`examples.frame_rejections`](types-and-values.md#agreed-tables) is
     accepted for a `Bid`, which has an `f64`, and rejects for an `i64`.

  Accepted fragments, bounded, with the structs of `examples.key_parts`
  ([TYPE-25](types-and-values.md#agreed-value-rules)). Conformance
  planned:

  ```hgl
  const fn first_by<T>(a: T, b: T) -> i64 {
      let found: set<T with key {.id}> = {a, b}
      return len(found)
  }

  const fn unique_tuples<...Ts>(a: tuple<...Ts>, b: tuple<...Ts>) -> i64 {
      let found: set<tuple<...Ts>> = {a, b}
      return len(found)
  }
  ```

  For two options of one `id`, `first_by(low, high)` is 1.
  `first_by("a", "b")` rejects at that call (`key.form`), and so does
  one with two values of a struct that has no `id` (`member.unknown`).
  `unique_tuples((1, "a"), (2, "b"))` is 2, and
  `unique_tuples((1, 1.5), (2, 2.5))` rejects at that call
  (`key.unstable`), the report naming the instance and
  `set<tuple<...Ts>>`.

  GEN-7t. **The fields that a generic argument gives (I15).** `{...left}`,
  `struct{...L, x: f64}`, `struct{(K): i64}`, `{(K): 1}`, `Joined<L, R, on>`
  and `R[name]` have their fields, or their type, only once L, R, `K` and
  `on` are known. `Joined` is that of `examples.joined_rows` in
  [TYPE-26](types-and-values.md#agreed-value-rules).

  1. I15 judges such a type and such a value that the body writes, as the
     same one written out with the instance's fields is judged: that S is a
     struct, that each name is one and is given once, that every field
     required is given, and that each value fits its field.
  2. Where the body is declared, D1 judges the fields known there (TYPE-26e,
     condition 1), and a value given to one: two of them of one name reject
     there, those of a `...Tagged<T>` among them, the `Tagged` of
     `examples.proved_fields` in
     [TYPE-26e](types-and-values.md#agreed-value-rules). A computed name that
     names a generic parameter gives none of these. With `const K: str`,
     `struct{(K): i64, x: str}` in a body is accepted where it is declared,
     and a call that gives `"x"` for `K` rejects (`field.duplicate`). With `struct Pair { x: i64, y: i64 }`, so is
     `const fn pair<const K: str>() -> Pair => {(K): 1, x: 2}`: `pair<"y">()`
     makes a `Pair`, and `pair<"x">()` rejects (`argument.duplicate`).
  3. A type in the signature is judged by TYPE-26d, condition 3, at the same
     call.
  4. The report names the instance, the type or the value in the body, and
     the field.

  Accepted illustration: `joined` of the module `examples.unnamed_structs`
  ([TYPE-27](types-and-values.md#agreed-value-rules)), accepted where it is
  declared, and its `clash`, which rejects at the call.

- **GEN-8.** A call may write [generic arguments](#terms) of its callee
  itself, where GEN-2 would otherwise resolve them: types and values
  after the name, `count<i64>(3)` and `window<f64, 5>(x)`, or a generic
  value parameter by name, `ratio(a, b, zero: .error)`. This rule says
  what it may write, and what is then left to resolution and to
  defaults.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.generic_arguments_written

  const fn count<T>(n: i64) -> list<T> => []

  operator recast<T, V>(value: V) -> T

  impl const fn recast(value: i64) -> f64 => 0.0 + value

  impl const fn recast(value: i64) -> str => "n"

  const fn unwritten() -> i64 {
      # expect-error(type, "generic.unresolved")
      let values = count(3)
      return 1
  }

  test written {
      let values = count<i64>(3)
      assert values == []
      assert recast<f64>(2) == 2.0
      assert recast<str>(2) == "n"
  }
  ```

  `count<i64>(3)` writes `T`, which no argument says anything of, and
  `count(3)` in a place that expects no type leaves it unresolved.
  `recast<f64>(2)` writes `T`, the first of two, and `V` is resolved
  from `2`: an `i64`.

  1. A call may supply its generic arguments as a generic constructor
     does, `count<i64>(3)`.
  2. It may supply the first of them and leave the rest to be resolved
     under GEN-2: with `operator recast<T, V>(value: V) -> T`,
     `recast<f64>(count)` supplies T and resolves V from `count`.
  3. A struct application supplies all or none
     (`generic.argument_count`, GEN-2).
  4. A call rejects when it leaves a [generic parameter](#terms)
     unresolved (`generic.unresolved`).
  5. The table names the sub-rules.

  | Case | Rejects with | Sub-rule |
  | --- | --- | --- |
  | `instantiate` | `requires.unmet`; of an operator, `operator.no_candidate` | GEN-8a |
  | The types a call writes for a type pack | `pack.cardinality` | GEN-8b |
  | What a call gives a generic value parameter, after the name or by name | `generic.argument_constant` | GEN-8c |
  | A generic value parameter the call does not give | | GEN-8d |

  GEN-8a. **`instantiate`.** An `instantiate` declaration names a
  generic declaration with generic arguments, and requests
  [candidates](#terms) for them. It is no call, and exports nothing.

  1. `instantiate` requests candidates, not calls or exports.
  2. `_` there retains a generic parameter.
  3. A request that writes every generic argument is judged as a call
     that writes them is: a function's or a graph's `requires` that
     does not hold rejects (`requires.unmet`), and an operator's
     request that no candidate admits rejects
     (`operator.no_candidate`), each at the request. A request that
     leaves one open, with `_` or by writing fewer, is not judged.
     A law of a function parameter (GEN-18) is judged only at a call
     that supplies the function. The request checks what its generic
     arguments settle, leaving any condition that still depends on
     that law to the call.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.instantiate_requests

  operator recast<T, V>(value: V) -> T

  impl const fn recast<V>(value: V) -> str => "n"

  operator window<T, const size: i64 = 3>(value: T) -> list<T, size>

  impl const fn window<T, const size: i64>(value: T) -> list<T, size> => [for i in 0..<size: value]

  const fn id<T>(x: T) -> T requires T in {i64, f64} => x

  const fn twice<T>(f: const fn(T, T) -> T, x: T) -> T
      requires associative(f) => f(x, x)

  const fn add_pair(x: i64, y: i64) -> i64 => x + y

  instantiate twice<i64>

  instantiate recast<str, i64>, window<f64, _>

  instantiate id<i64>, id<_>, recast<str>

  # expect-error(constraint, "requires.unmet")
  instantiate id<str>

  # expect-error(operator, "operator.no_candidate")
  instantiate recast<i64, str>

  test requests {
      assert recast<str>(2) == "n"
  }

  const fn missing_law() -> i64 {
      # expect-error(constraint, "requires.unmet")
      return twice<i64>(add_pair, 2)
  }
  ```

  `instantiate twice<i64>` is accepted. It supplies no `f` and promises
  no law for a later caller. The call with `add_pair` rejects at
  constraint checking because a plain function declares no law
  (GEN-18). Conformance planned.

  `recast<str, i64>` writes both generic arguments. `window<f64, _>`
  writes `T` and retains `size`. Neither is a call: the test's own call
  of `recast` is one. `id<str>` writes the one generic argument of
  `id`, whose `requires` does not hold of a `str`: the request rejects
  as the call `id<str>("a")` would. `recast<i64, str>` asks for a
  candidate that gives an `i64`, and `recast` has none. `id<_>` leaves
  `T` open, and `recast<str>` writes one of two: neither is judged
  (condition 3).

  GEN-8b. **The types written for a pack.** A type pack stands for a
  sequence of types, as many as its cardinality admits (GEN-10), and
  for no one type. So the types a call writes for one are the whole of
  it, and never a first part.

  1. The types a call writes for a type pack are the pack, whole: with
     `const fn f<...Ts>(items: ...Ts) -> i64`, `f<i64>(1, true)` makes
     `Ts` the one type `i64`, so its [pack](#terms) takes one argument
     and the second rejects (`pack.cardinality`, GEN-10).
  2. A call that writes none leaves the pack to its arguments:
     `f(1, true)` makes it `i64, bool`.
  3. A declaration has one positional pack and one named pack at most
     (FN-8), as `*args` and `**kwargs` are.
  4. The types a call writes are the positional pack's; a named pack's
     types are never written, and come with its named arguments: with
     `const fn g<...Ts, ...Fields>(items: ...Ts, named: ...{Fields}) -> i64`,
     `g<i64, bool>(1, true, label: "a")` writes `Ts` and resolves
     `Fields` as `label: str`.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.pack_types_written

  const fn f<...Ts>(items: ...Ts) -> i64 => 1

  const fn g<...Ts, ...Fields>(items: ...Ts, named: ...{Fields}) -> i64 => 2

  const fn second() -> i64 {
      # expect-error(type, "pack.cardinality")
      return f<i64>(1, true)
  }

  test pack_types {
      assert f(1, true) == 1
      assert f<i64>(1) == 1
      assert g<i64, bool>(1, true, label: "a") == 2
  }
  ```

  `f(1, true)` makes `Ts` `i64, bool` from its arguments. `f<i64>(1)`
  writes the whole pack, one type, so `f<i64>(1, true)` has an argument
  too many. `g<i64, bool>(1, true, label: "a")` writes `Ts` alone, and
  `Fields` comes with `label`.

  GEN-8c. **What a call gives a generic value parameter.** A generic
  value parameter is a constant of the callee. A call may write it
  after the callee's name, as it writes a type, or give it by name, as
  it gives an [option](#terms). Either way, what it gives must be known
  where the program is compiled.

  1. A call may give a generic value parameter of its callee by name,
     among its named arguments or in a symbol's configuration (EXPR-10):
     `div_(a, b, zero: .error)`.
  2. A name binds the callee's generic value parameter of that name, or
     else its parameter of that name.
  3. The value a call gives a generic value parameter is a compile-time
     constant: a literal, an enum member however it is written (TYPE-7),
     `Zero.nan` or `.nan`, a constant (UNIT-13), a generic value
     parameter in scope, the name of a loop where CTRL-16 makes it a
     constant, or a const expression of those as UNIT-13 has it: an
     operator, a call of a value function, a constructor or an `if` on
     them. Such an expression is the constant its value is (UNIT-13):
     `sized<f64, double(width)>(1.0)` and
     `sized<f64, 8>(1.0)` are one instance (GEN-13). A failure in
     evaluating it rejects as a constant's does (`constant.failure`,
     ERR-9). One that is, holds or is computed from a `zoned_datetime`
     written without an offset is no such constant (LEX-12).
  4. Any other rejects, after the name or by name
     (`generic.argument_constant`).

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.generic_value_given

  enum Zero { ieee, nan, error }

  const fallback: Zero = .nan

  operator ratio(lhs: f64, rhs: f64) -> f64

  impl const fn ratio<const zero: Zero = .ieee>(lhs: f64, rhs: f64) -> f64
      requires zero in {.ieee, .nan} => lhs / rhs

  impl const fn ratio<const zero: Zero>(lhs: f64, rhs: f64) -> f64
      requires zero == .error => 0.0

  const fn passed_on<const z: Zero>(lhs: f64, rhs: f64) -> f64
      requires z in {.ieee, .error} => ratio(lhs, rhs, zero: z)

  const fn sized<T, const size: i64 = 3>(value: T) -> list<T, size> => [for i in 0..<size: value]

  const width: i64 = 4

  const fn double(x: i64) -> i64 => x * 2

  const fn chosen(policy: Zero) -> f64 {
      # expect-error(type, "generic.argument_constant")
      return ratio(1.0, 2.0, zero: policy)
  }

  const fn measured(n: i64) -> f64 {
      # expect-error(type, "generic.argument_constant")
      return sized<f64, n>(1.0)[0]
  }

  test given {
      assert ratio(1.0, 2.0, zero: .error) == 0.0
      assert ratio(1.0, 2.0, zero: Zero.nan) == 0.5
      assert ratio(1.0, 2.0, zero: fallback) == 0.5
      assert passed_on(1.0, 2.0, z: .error) == 0.0
      assert passed_on<.error>(1.0, 2.0) == 0.0
      assert 1.0 /{zero: .ieee} 2.0 == 0.5
      assert sized<f64, 5>(1.0)[4] == 1.0
      assert sized<f64, width + 1>(1.0)[4] == 1.0
      assert sized(1.0, size: width + 1)[4] == 1.0
      assert sized<f64, double(width)>(1.0)[7] == 1.0
      assert sized(1.0, size: double(width))[7] == 1.0
  }
  ```

  `zero` is given by name as an enum member, written `.error` and
  `Zero.nan`, as the constant `fallback`, and in `passed_on` as `z`, a
  generic value parameter in scope. `/{zero: .ieee}` gives it in a
  symbol's configuration, to core's `div_`. `passed_on<.error>` and
  `sized<f64, 5>` write the value after the name, and `width + 1` and
  `double(width)`, a call of a value function on a constant, are const
  expressions in either place. `policy` and `n` are parameters,
  not known where the program is compiled, and each rejects.

  GEN-8d. **A generic value parameter the call does not give.** A
  default is the last thing tried: what the call writes or gives by
  name, its place, its arguments and what a `requires` binds come
  first. A `requires` binds no [option](#terms) of an operator's
  candidate that has a default.

  1. A generic value parameter the call does not give takes its default,
     when it has one, last of all and only where resolution under GEN-2
     and GEN-3 leaves it unresolved, whatever the callee is, a function
     as an [operator](#terms). An option that a candidate declares and
     its operator does not takes it whatever the candidate's `requires`
     could bind, which tests it (GEN-6f, condition 3).
  2. An operator's, so resolved, takes part in the
     [output requested](#terms).
  3. For
     `operator window<T, const size: i64 = 3>(value: T) -> list<T, size>`,
     `let xs = window<f64>(x)` requests a `list<f64, 3>`, and
     `let ys: list<f64, 5> = window<f64>(x)` a `list<f64, 5>`; a
     `const fn window` declared so gives the same two types.

  Accepted illustration, complete module:

  ```hgl
  module examples.generic_value_default

  operator window<T, const size: i64 = 3>(value: T) -> list<T, size>

  impl const fn window<T, const size: i64>(value: T) -> list<T, size> => [for i in 0..<size: value]

  const fn sized<T, const size: i64 = 3>(value: T) -> list<T, size> => [for i in 0..<size: value]

  const fn pinned<const n: i64 = 4>() -> i64 requires n == 3 => n

  test value_default {
      let three = window<f64>(1.0)
      assert three[2] == 1.0
      let five: list<f64, 5> = window<f64>(1.0)
      assert five[4] == 1.0
      let also_three = sized<f64>(1.0)
      assert also_three[2] == 1.0
      let also_five: list<f64, 5> = sized<f64>(1.0)
      assert also_five[4] == 1.0
      assert sized(1.0, size: 2)[1] == 1.0
      assert window<f64, 5>(1.0)[4] == 1.0
      assert pinned() == 3
  }
  ```

  Nothing says what `size` is for `three`, so it takes the default, and
  the call requests a `list<f64, 3>`. The place of `five` says 5 before
  the default is tried. `sized`, a function, gives the same two types.
  `sized(1.0, size: 2)` gives `size` by name and `window<f64, 5>`
  writes it. In `pinned()` the `requires` binds `n` as 3, so its default
  of 4 is not taken.

  Codes, each with its primary location:

  - `generic.unresolved`: the callee's name, or for an application that leaves
    a struct's generic value parameter to a default that gives no value
    (GEN-2d) the struct's.
  - `generic.argument_constant`: the argument. GEN-2d says where for a
    default.

- **GEN-9.** A property clause records a law of an [operator](#terms),
  `associative` or `commutative`, or its identity, for the types the
  clause names. A [constraint predicate](#terms) reads the laws
  recorded (GEN-18). The language does not check that a recorded law
  holds: that is its author's word. It does check the clause itself,
  the identity's type included (GEN-9a).

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.property_clauses

  operator combined<T>(a: T, b: T) -> T
      properties<i64, f64> { associative, commutative, identity = 0 }

  impl const fn combined(a: i64, b: i64) -> i64 => a + b

  impl const fn combined(a: f64, b: f64) -> f64 => a + b

  impl const fn combined(a: str, b: str) -> str => a + b

  const fn regrouped<T>(f: const fn(T, T) -> T, a: T, b: T, c: T) -> T
      requires associative(f) => f(a, f(b, c))

  const fn text() -> str {
      # expect-error(constraint, "requires.unmet")
      return regrouped(combined, "a", "b", "c")
  }

  test property_clauses {
      assert regrouped(combined, 1, 2, 3) == 6
      assert regrouped(combined, 1.0, 2.0, 3.0) == 6.0
  }
  ```

  The clause declares both laws and the identity for `i64` and for
  `f64`: the identity is `0`, and `0.0` (EXPR-5). `associative(f)`
  holds of `combined` for those two types. `combined` has a
  [candidate](#terms) for `str`, but no clause names `str`, so nothing
  is known of it there and the predicate does not hold. For `f64` the
  law is a contract and no proof: nothing checks it, and addition that
  rounds does not keep it.

  1. Property clauses apply to explicit concrete domains.
  2. A clause gives its properties to each domain it names:
     `properties<i64, f64> { associative }` declares the law for `i64`
     and for `f64`.
  3. The identity it gives is a value of each of those types.
  4. Missing metadata gives no algebraic guarantee.
  5. Recorded laws are contracts, not proofs authorizing reassociation
     across overflow or floating-point effects.
  6. The sub-rule says what a clause may not write.

  | Case | Rejects with | Sub-rule |
  | --- | --- | --- |
  | A domain that is not concrete, an identity of another type, and what a clause says twice | `property.domain`, `type.mismatch`, `property.duplicate` | GEN-9a |

  GEN-9a. **What a clause may not write.** Each of these rejects where
  the operator is declared, whether or not anything reads the clause.

  1. A domain that names a [generic parameter](#terms) is not concrete,
     and rejects where it is declared (`property.domain`), as
     `properties<T> { associative }` does on
     `operator joined<T>(lhs: T, rhs: T) -> T`.
  2. An identity that is no value of each type its clause names rejects
     where it is declared (`type.mismatch`).
  3. A clause that names a domain an earlier clause of the operator
     names rejects where it is declared, and so do a domain that one
     clause names twice and a property that one clause gives twice,
     each with the code `property.duplicate`, at the later of the two.

  Deliberate rejections, complete module:

  ```hgl
  module examples.property_clause_rejections

  # expect-error(type, "type.mismatch")
  operator named<T>(lhs: T, rhs: T) -> T properties<i64> { identity = "zero" }

  # expect-error(type, "type.mismatch")
  operator halved<T>(lhs: T, rhs: T) -> T properties<i64, f64> { identity = 0.5 }

  # expect-error(operator, "property.duplicate")
  operator again<T>(lhs: T, rhs: T) -> T properties<i64, f64> { associative } properties<f64> { commutative }

  # expect-error(operator, "property.duplicate")
  operator twice<T>(lhs: T, rhs: T) -> T properties<i64, i64> { associative }

  # expect-error(operator, "property.duplicate")
  operator doubled<T>(lhs: T, rhs: T) -> T properties<i64> { associative, associative }
  ```

  `"zero"` is no `i64`, and `0.5` is an `f64` but no `i64`, the first
  type its clause names. `again` names `f64` in two clauses, `twice`
  names `i64` twice in one, and `doubled` gives `associative` twice:
  each is reported at the second. Bounded fragment: the domain `T` of
  condition 1 names the generic parameter `T`, and so does `list<T>`
  in `properties<list<T>> { associative }`. Neither is concrete, and
  each rejects at the domain (`property.domain`).
- **GEN-10.** A `requires` can ask something of every type in a pack, or
  of every field of a struct, without knowing how many there are. This
  rule gives the two quantifiers that do so, `each` and `any`, the views
  they range over, how many arguments a [pack](#terms) takes, and how a
  type pack is written among type arguments.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.pack_views

  const fn count_all<...Ts>(items: ...Ts) -> i64 requires each T in types(Ts) { T in {i64, f64} } => 1

  const fn has_text<...Ts>(items: ...Ts) -> i64 requires any T in types(Ts) { T == str } => 2

  test views {
      assert count_all(1, 2.0) == 1
      assert count_all() == 1
      assert has_text(1, "a") == 2
  }

  test each_fails {
      # expect-error(constraint, "requires.unmet")
      assert count_all(1, "a") == 1
  }

  test any_over_none {
      # expect-error(constraint, "requires.unmet")
      assert has_text() == 2
  }
  ```

  `count_all` asks that every type of `Ts` is an `i64` or an `f64`: it
  holds for none, and not for a `str`. `has_text` asks that at least one
  is a `str`: over none it does not hold.

  1. Pack views preserve positional order or supplied named keys.
  2. `schemas(pack)` is a runtime-only borrowed schema view, not a
     storable value/result or general reflection facility.
  3. A quantifier that does not hold may make its `requires` not hold.
     A call of a function, or an application of a struct or of a native
     type (NATIVE-8), whose `requires` does not hold rejects
     (`requires.unmet`, GEN-3). A
     [candidate](#terms) whose `requires` does not hold is not
     [admitted](#terms) (GEN-5, A6), and a call of its
     [operator](#terms) left with no candidate rejects
     (`operator.no_candidate`).

  | Of a pack or a view | Rejects | Detail |
  | --- | --- | --- |
  | `each` and `any` over a view | | GEN-10a |
  | An `any` that binds a generic | | GEN-10b |
  | How many arguments a pack takes | `pack.cardinality`; for a struct or a native type, `generic.argument_count` | GEN-10c |
  | A type pack among type arguments, as an [expansion](#terms) | `generic.argument_count`, `type.not_a_type`. Proposed code, GEN-28 | GEN-10d |
  | The view `field_types(S)` and how it is written | `field_types.form`, `name.unknown`, `type.not_a_type` | GEN-10e |
  | `each` and `any` over a struct's fields | | GEN-10f |
  | A requirement that repeats through `field_types` | Proposed code, GEN-24, where a requirement on the way holds only with the repeat left out, and the answer needs it | GEN-10g |
  | What an `each` makes known in a body | | GEN-10h |

  GEN-29 to GEN-32 are proposed, and say more of an expansion: among
  the [generic arguments](#terms) of a call, with a pattern, matched to
  bind a pack, and of a pack that has keys.

  GEN-10a. **`each` and `any`.** `each` holds where its body holds for
  every element of a view, and `any` where it holds for at least one.
  Over no element at all, `each` holds and `any` does not.

  1. `each T in types(Ts)` checks every selected type; an empty
     conjunction is true.
  2. `any T in types(Ts)` holds where its body holds for at least one,
     and over none it does not hold.
  3. After `any`, a name and `in` make the quantifier; `any` is
     otherwise the scalar type of that name.

  Accepted illustration, complete module:

  ```hgl
  module examples.pack_quantifiers

  const fn all_whole<...Ts>(items: ...Ts) -> bool requires each T in types(Ts) { T == i64 } => true

  const fn some_whole<...Ts>(items: ...Ts) -> bool requires any T in types(Ts) { T == i64 } => true

  const fn held(value: any) -> bool => true

  test quantifiers {
      assert all_whole(1, 2)
      assert all_whole()
      assert some_whole("a", 2)
  }
  ```

  `all_whole()` holds: an `each` over none is true. `some_whole()` would
  not: an `any` over none does not hold. In `held`, `any` is followed by
  no name and `in`, and is the type (condition 3).

  GEN-10b. **An `any` that binds a generic.** An `any` in a `requires` can do
  more than test: where its body would fix a [generic parameter](#terms) that
  nothing has resolved yet, the first element that fits, and that the rest of
  the `requires` holds with, decides it, unless another `any` of the
  `requires` so takes a different binding (GEN-3c, condition 3).

  Accepted illustration, complete module:

  ```hgl
  module examples.pack_any_first

  const fn first_key<K, ...Ts>(items: ...Ts) -> K
      requires any T in types(Ts) { T == list<K> } => items[0][0]

  test first {
      let names: list<str> = ["a"]
      let sizes: list<i64> = [7]
      assert first_key(names, sizes) == "a"
  }
  ```

  `K` is resolved by nothing else, so the first type of `Ts` that is a
  `list<K>` binds it: a `list<str>`, and K is `str` (condition 1).

  - **Which `any`.** It stands as a positive conjunct of its `requires`, under
    no `!` and no `||`.
  - **In which order.** The order is the pack's or the view's, and so that of
    the call's arguments or the struct's fields. Of a type pack that a
    function type also writes, it is that of the function given
    ([FN-8e](functions-and-phases.md#rules), condition 1). It is never the order the
    conjuncts are written in.

  1. **An equality.** Where the body of such an `any` is an equality that
     names an unresolved generic, each element for which the equality can hold
     offers a binding of that generic, in the pack's or the view's order.
     - The first with which every other conjunct of the `requires` holds binds
       it, unless another `any` so takes a different binding, which leaves the
       generic unresolved (GEN-3c, condition 3).
     - One with which a conjunct has no answer is GEN-15b's (condition 6).
     - No `any`, of this condition or of condition 2, binds an
       [option](#terms) of an operator's candidate that has a default. GEN-6f,
       condition 3, says when that default is known.
  2. **A membership.** Where the body of such an `any` is a
     [membership](#terms) of a type in a set of types that each name the
     unresolved generic, each element for which an alternative can hold offers
     one.
     - They are offered in the pack's or the view's order, the alternatives of
       one element taken in the order written.
     - The first with which every other conjunct holds binds it, unless
       another `any` so takes a different binding (condition 1).
  3. **What an alternative binds.** An alternative binds the one unresolved
     generic only where every other part of it is resolved, T of a
     `strip_null(T)` it names included, and the unresolved generic stands
     inside no `strip_null` (GEN-3).
  4. **Resolved already.** Where the generic is resolved already, by what the
     call writes, its place, or an argument before (GEN-2), the `any` tests
     with it and binds nothing.
  5. **Several generics.** Each `any` ranks the offers that satisfy every
     conjunct by the first matching element, then the first matching
     alternative.
     - Offers that differ only in a generic its body does not name rank
       together.
     - GEN-3c, condition 3, determines the joint binding and which parameters
       stay unresolved on a tie.

  Accepted illustration, complete module:

  ```hgl
  module examples.pack_any_binds

  const fn stamp<K, ...Xs>(entries: ...Xs) -> i64
      requires any X in types(Xs) { X in {dict<K, str>, dict<i64, K>} } && K == str => 17

  const fn paired<K, ...Ts>(items: ...Ts) -> list<K>
      requires any T in types(Ts) { T == list<K> } && any U in types(Ts) { U == dict<K, str> } => []

  test rest_holds {
      let names: list<str> = ["a"]
      let sizes: list<i64> = [7]
      let manifest: dict<i64, str> = {2: "north"}
      let routes: dict<str, str> = {"north": "east"}
      assert stamp(false, manifest, routes) == 17
      let agreed = paired(names, sizes, routes, manifest)
      let texts: list<str> = agreed
      let only = paired(names, sizes, manifest)
      let wholes: list<i64> = only
      assert texts == []
      assert wholes == []
  }

  test two_disagree {
      let names: list<str> = ["a"]
      let sizes: list<i64> = [7]
      let manifest: dict<i64, str> = {2: "north"}
      let routes: dict<str, str> = {"north": "east"}
      # expect-error(type, "generic.unresolved")
      let keys = paired(names, sizes, manifest, routes)
  }
  ```

  - **A membership.** In `stamp` the `bool` offers nothing. The
    `dict<i64, str>` offers K as `i64` by the first alternative, with which
    `K == str` does not hold, and as `str` by the second, which is taken
    (condition 2).
  - **Two that agree.** `paired(names, sizes, manifest)` binds K as `i64`: the
    first `any` offers `str` and then `i64`, and the second holds with `i64`
    alone. With `routes` before `manifest` both hold with either, and each
    `any` takes `str` first.
  - **Two that differ.** With `manifest` before `routes` the first takes `str`
    and the second `i64`, so K stays unresolved (GEN-3c, condition 3), and
    `paired<str>(names, sizes, manifest, routes)` settles it (condition 4).

  Bounded fragment, two generics (condition 5), with `names` a `list<str>`,
  `sizes` a `list<i64>`, `wholes` a `set<i64>`, `texts` a `set<str>`, and
  `const fn joined<K, J, ...Ts>(items: ...Ts) -> i64 requires any T in types(Ts) { T == list<K> } && any U in types(Ts) { U == set<J> } && K == J`.
  Every conjunct holds with K and J both `str`, and with both `i64`.

  - In `joined(names, sizes, wholes, texts)` the first `any` takes the pair
    with `str` and the second the pair with `i64`, so neither generic is
    resolved (`generic.unresolved`). It is not that K is `str`, J is `i64`,
    and `K == J` does not hold.
  - `joined<str>(names, sizes, wholes, texts)` is accepted, K being written
    and J `str` with it, and so is `joined(names, sizes, texts, wholes)`,
    where both take the pair with `str`.
  - Written without `&& K == J`, the function accepts
    `joined(names, sizes, wholes, texts)`, with K `str` and J `i64`: both
    pairs with K `str` are first for the first `any`, both with J `i64` for
    the second, and the pair of `str` and `i64` is first for both.

  Bounded fragments, with `As` the arguments and `Ps` the parameters of a
  function given (GEN-17):

  - `any arg in arg_keys(As) { As[arg] == dict<K, Ps[arg]> }` holds where at
    least one argument is a dictionary of its parameter's type, and K is the
    key type of the first such.
  - `any arg in arg_keys(As) { As[arg] in {dict<K, Ps[arg]>, dict<K, strip_null(Ps[arg])>} }`
    holds where at least one argument is a dictionary of its parameter's type,
    or of that type without its outer `?` (GEN-3), K being the key type of the
    first alternative that can hold (condition 2).

  GEN-10c. **Cardinality.** A pack takes any number of arguments unless
  a cardinality after it says how many.

  1. A cardinality follows the pack it bounds, on a pack parameter or a
     generic pack parameter: `{n}`, `{n:*}`, and `{n:m}` mean exact,
     minimum, and inclusive bounded arity, with m at least n. An upper
     bound below the lower rejects, at the upper bound
     (`pack.cardinality`).
  2. A call that gives a pack a number of arguments its cardinality does
     not admit rejects (`pack.cardinality`). Of a named pack that shares a
     function's type pack, the names are tested first
     ([FN-8e](functions-and-phases.md#rules), condition 7).
  3. A pack without one admits any number of arguments, none included.
  4. A generic struct takes an argument for each parameter that is no
     pack and, for its pack, as many as the pack admits; one whose only
     parameter is a pack that admits none may be named bare. An
     application that gives another number rejects, at the struct's name
     (`generic.argument_count`, GEN-2).

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.pack_cardinality

  const fn pair<...Ts{2}>(items: ...Ts) -> i64 => 2

  const fn some(items: ...i64{1:*}) -> i64 => items[0]

  const fn few(items: ...i64{1:2}) -> i64 => items[0]

  const fn any_number(items: ...i64) -> i64 => 0

  test admitted {
      assert pair(1, "a") == 2
      assert some(7, 8, 9) == 7
      assert few(7, 8) == 7
      assert any_number() == 0
  }

  test too_few {
      # expect-error(type, "pack.cardinality")
      assert pair(1) == 2
  }

  test too_many {
      # expect-error(type, "pack.cardinality")
      assert few(1, 2, 3) == 1
  }
  ```

  `pair` takes exactly two, `some` one or more, `few` one or two, and
  `any_number` any, none included. Bounded fragment for condition 4:
  `struct Row<...Ts>`, whose only parameter is a pack that admits none,
  may be named `Row`, and `Row<i64, str>` gives its pack two.

  GEN-10d. **A type pack among type arguments.** A type pack is a
  sequence of types and no type. Among type arguments it is written with
  `...` before its name, and stands for its types in their order.

  1. A type pack is given among type arguments as an expansion: `...`
     before the pack's name, `Pair<...Ts>`, as a pack of values is given
     to a call (FN-19).
  2. Type arguments are the types of a `tuple` and the generic arguments
     of a struct, of a native type (NATIVE-8), of a call, and of a
     function or an operator given with them and no call (FN-17).
  3. An expansion stands for as many arguments as its pack holds, the
     pack's types in their order, among whatever other arguments the
     list writes.
  4. Where the number the pack holds is a range, the application rejects
     only when no length in it makes the whole list, the arguments
     written beside the expansion with the pack's types, one the struct
     or the native type takes (GEN-7, D1, I10). It rejects then at the
     type's name (`generic.argument_count`).
  5. A type pack is no type (GEN-2). Outside an expansion its name is no
     type argument, so `Pair<Ts>` and `tuple<Ts>` reject, at the name.
     GEN-28 proposes the diagnostic code. Where one type is written it
     rejects as no type (`type.not_a_type`): `list<Ts>`, `value: Ts`.
  6. `tuple<...Ts>` is the tuple of the pack's types, in their order,
     and a parameter of that type binds `Ts` from the tuple it is given.
  7. When `Ts` is empty, `tuple<...Ts>` is `tuple<>`. Passing `()` to a
     parameter of that type binds `Ts` to the empty pack. The angle
     brackets are required even for the empty tuple type.

  Accepted illustration, bounded fragment:

  ```hgl
  struct Pair<A, B> {
      first: A
      second: B
  }

  const fn echo<...Ts>(value: tuple<...Ts>) -> tuple<...Ts> => value

  const fn boxed<...Ts>(value: tuple<...Ts>) -> bool {
      let pair: Pair<...Ts>? = null
      let flagged: tuple<bool, ...Ts>? = null
      return true
  }
  ```

  For a `Ts` of `i64` and `str`, `Pair<...Ts>` is `Pair<i64, str>` and
  `tuple<bool, ...Ts>` is `tuple<bool, i64, str>` (condition 3).
  `echo((1, "a"))` binds `Ts` to `i64` and `str` from the tuple, and
  `echo(())` binds it to the empty pack (conditions 6 and 7). Deliberate
  rejections: `value: tuple<Ts>` and `Pair<Ts>`, at `Ts` (GEN-28,
  proposed: `pack.unexpanded`); `list<Ts>` and `value: Ts`
  (`type.not_a_type`).

  GEN-10e. **The view `field_types`.** `field_types(S)` is the list of
  the declared types of the fields of a struct `S`. It is written in one
  place only, after the `in` of an `each` or an `any`.

  1. `field_types(S)`, of a struct type `S`, is a view of its fields'
     types, read where the program is compiled: the declared type of
     each field, one for each, a field `S` has from a parent included,
     in the order a loop over the struct takes them (CTRL-15).
  2. Each is the type TYPE-4 gives the field with the arguments `S` has:
     for `struct Box<T> { value: T }`, the view of a `Box<i64?>` is
     `i64?`. It is the type declared, whatever the field holds: a field
     of an abstract struct gives that struct. It has no hint (HINT-2).
     The parts of a key that the field writes stay with the name that the
     `each` or the `any` binds, as with a type parameter (TYPE-25,
     condition 7): they count where the name stands in a key, and nowhere
     else. For the field `leg: Leg with key {.id}` of the `Trade` of
     [`examples.field_hints`](types-and-values.md#hints-on-a-structs-field),
     `T in {Leg}` holds. A requirement of an operator that is given
     `set<T>` asks for a `set<Leg with key {.id}>`, where a `set<Leg>`
     would reject for the `f64` of a `Leg` (TYPE-1).
  3. The view is written after the `in` of an `each` or an `any` in a
     `requires` (GEN-3), and nowhere else.
  4. It is given one argument, positional and written as a name: given
     none, several, a named argument, or one that is no name, it rejects
     (`field_types.form`). That code is of the argument's form alone.
  5. The name stands in a type position and rejects there as any name
     does, at the name: one that nothing binds with `name.unknown`
     (UNIT-10), and one that binds no single type, a local, a function,
     a generic value parameter or a type pack, with `type.not_a_type`.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.field_types_form

  struct Row {
      id: i64
      name: str
  }

  const fn whole<S>(value: S) -> bool requires each T in field_types(S) { T in {i64, str} } => true

  # expect-error(name, "name.unknown")
  const fn missing<S>(value: S) -> bool requires each T in field_types(Missing) { T == i64 } => true

  test form {
      assert whole(Row(id: 1, name: "a"))
  }
  ```

  The view of a `Row` is `i64`, `str`, in the fields' order. `Missing`
  is bound by nothing. Bounded fragment: `field_types()`,
  `field_types(S, U)`, `field_types(s: S)`, `field_types(3)` and
  `field_types((S))` reject (`field_types.form`): a name in parentheses
  is not written as a name. `field_types(value)`, of a parameter
  `value`, rejects with `type.not_a_type`.

  GEN-10f. **`each` and `any` over a struct's fields.** The two
  quantifiers range over a struct's fields as over a pack. Each is one
  term of its enclosing `requires`, a function's, a struct's, an
  operator's or a candidate's, and it is the whole `requires` that
  decides.

  1. `each T in field_types(S) { ... }` checks every field's type, and
     holds for a struct that has no field, where an `any` does not.
  2. An `any` over the view that stands as a positive conjunct binds an
     unresolved generic as one over a pack does (GEN-10b), the fields
     taken in the view's order.
  3. It is tested wherever its `requires` is, as one term of it, and
     reads no body.
  4. The whole `requires` decides (GEN-15): a candidate whose `requires`
     does not hold is no candidate of the call (GEN-5), nor of a
     [named operator requirement](#terms) that asks only whether one
     exists (GEN-16), and a field that does not meet the `each` removes
     the candidate only where the whole then does not hold.
  5. Over a type that is no struct neither quantifier holds, and
     `S in struct` holds for concrete structs alone (GEN-3), so
     `S in struct && each T in field_types(S) { ... }` holds neither for
     an `i64` nor for an abstract `S`, even with no fields, and rejects
     nothing.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.field_types_view

  struct Row {
      id: i64
      name: str
  }

  struct Empty {
  }

  struct Mixed {
      id: i64
      at: f64
  }

  operator leaf<T>(value: T) -> str

  impl const fn leaf(value: i64) -> str => "i64"
  impl const fn leaf(value: str) -> str => "str"

  const fn shown<S>(value: S) -> str
      requires S in struct && each T in field_types(S) { leaf(T) -> str } => "all leaves"

  const fn loose<S>(value: S) -> str
      requires S == Mixed || each T in field_types(S) { leaf(T) -> str } => "admitted"

  const fn has_text<S>(value: S) -> str
      requires any T in field_types(S) { T == str } => "has text"

  test fields {
      assert shown(Row(id: 1, name: "a")) == "all leaves"
      assert shown(Empty()) == "all leaves"
      assert loose(Mixed(id: 1, at: 1.0)) == "admitted"
      assert has_text(Row(id: 1, name: "a")) == "has text"
  }

  test a_field_without {
      # expect-error(constraint, "requires.unmet")
      assert shown(Mixed(id: 1, at: 1.0)) == "all leaves"
  }

  test any_over_none {
      # expect-error(constraint, "requires.unmet")
      assert has_text(Empty()) == "has text"
  }

  test no_struct {
      # expect-error(constraint, "requires.unmet")
      assert shown(7) == "all leaves"
  }
  ```

  `leaf` has no candidate for the `f64` of `Mixed`, so `shown` rejects
  it, and `loose` admits it whatever its fields are: its whole
  `requires` holds (condition 4). `Empty` meets the `each` and not the
  `any` (condition 1). An `i64` is no struct (condition 5). Bounded
  fragment for condition 2: with `struct Row { cells: list<i64, 5> }`
  and
  `const fn width<S, const N: i64 = 3>(value: S) -> i64 requires any T in field_types(S) { T in {list<i64, N>, list<f64, N>} } => N`,
  `width(row)` of a `Row` is 5, the field binding N before its default
  is taken (GEN-2).

  GEN-10g. **A requirement that repeats through `field_types`.** A
  requirement asked of every field can come round to itself, as where a
  struct holds itself. With no negation on the way the repeat holds, so
  such a struct meets the requirement where its other fields do. Under a
  negation GEN-16e applies. Where a requirement on the way holds only
  with the repeat left out, and the answer needs it, the program rejects.

  1. Where testing a named operator requirement comes, through this view
     and with no negation on the way, to the same requirement of the
     same types, it holds there, so a struct that holds itself (TYPE-6)
     meets a requirement that its other fields meet.
  2. Where a requirement tested on the way to that repeat holds with the
     repeat left out and does not hold with it counted, as where the
     repeat admits a second candidate as specific as the one that took
     the types (GEN-5), and the answer of the test needs that
     requirement (GEN-15b), the program rejects as under a negation
     (GEN-16), at the call or the requirement that began the whole test.
     GEN-24 proposes the diagnostic code.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.field_types_repeat

  struct Node {
      value: i64
      next: Node?
  }

  struct Odd {
      flag: bool
      next: Odd?
  }

  operator leaf<T>(value: T) -> str

  impl const fn leaf(value: i64) -> str => "i64"
  impl const fn leaf<T>(value: T?) -> str requires leaf(T) -> str => "nullable"
  impl const fn leaf<S>(value: S) -> str
      requires S in struct && each T in field_types(S) { leaf(T) -> str } => "struct"

  test holds_itself {
      assert leaf(Node(value: 1, next: null)) == "struct"
  }

  test other_field_fails {
      # expect-error(operator, "operator.no_candidate")
      assert leaf(Odd(flag: true, next: null)) == "struct"
  }
  ```

  `leaf(Node)` asks `leaf` of each field: of `i64`, which holds, and of
  `Node?`, which asks `leaf(Node)` again. That repeat holds, and `Node`
  is admitted (condition 1). `Odd` has a `bool`, which no candidate
  takes, so the repeat does not save it. Deliberate rejections, bounded
  fragment, each at the call written (GEN-24, proposed:
  `requires.cycle`), with `struct R { x: i64 }` and candidates
  `a<A>(x: A, y: R) requires each T in field_types(R) { b(T, T) -> str }`,
  `b<B>(x: i64, y: B)` and
  `b<A>(x: A, y: i64) requires a(R, R) -> str`: `b(1, 2)` and
  `a(R(x: 1), R(x: 2))`. Counted, the second candidate of `b` ties with
  the first and `b(i64, i64)` does not hold; left out, the first alone
  takes it and it holds (condition 2).

  GEN-10h. **What an `each` makes known in a body.** Where a function or
  a candidate cannot be called unless its `each` over `field_types(S)`,
  or over the keys or the types of a pack, holds, its body may loop over
  the fields of a value of `S` or over the keys of that pack and use on
  each what the `each` asks of it.

  1. Where the whole `requires` cannot hold unless the `each` does, as
     where the `each` is a positive conjunct of it:

     - For `each T in field_types(S) { ... }`, a loop in the body over a
       value of `S` (CTRL-15) is judged where it is declared with a
       field whose declared type `T` satisfies the `each`, and each
       [instance](#terms) has the loop's [passes](#terms) for the fields
       of `S` (GEN-7, I6): for an abstract `S`, only those `S` declares
       or inherits, not a concrete child's further fields (CTRL-15).
       Over an ordinary struct (a struct that is an ordinary value type
       under TYPE-12, in a value function, a hook, or as an ordinary
       value in composition), `v` and `getattr_(row, name)` have the
       ordinary value type of `T` — every `atomic<X>` at any depth of
       `T` outside the argument of a `delta` replaced by `X` (TYPE-9,
       TYPE-12) — so D1 to D4 judge conversions, annotations and matches
       (GEN-7d) using that projected type for every type the `each`
       admits for `T` (so `T == atomic<Venue?>` gives `Venue?`), while a
       named operator requirement in value code already tests `atomic<X>`
       as `X` (GEN-16c, condition 5). Over a temporal input in a hook
       whose struct declares a window field (such as `Recent`, TYPE-12),
       CTRL-12 governs traversal and guards: a two-name loop reads the
       struct whole and rejects (`type.not_ordinary`), while a one-name
       loop reads no payload of itself, and any `getattr_(row, name)`
       read the body makes projects a `rolling_window<V, Max, Min>`
       field to `list<V>` (TYPE-11, TYPE-12) and an `atomic<X>` outside
       `delta<...>` to `X`. Where a generic struct receives a window as
       a generic argument (`Box<rolling_window<i64, 2>>`, TYPE-12),
       CTRL-12 admits both one-name and two-name loops, and any field
       read (`v`, or `getattr_(row, name)` in the body) projects
       `rolling_window<V, Max, Min>` to `list<V>` and `atomic<X>`
       outside `delta<...>` to `X`. Over a structural connection of `S`
       in composition, a read of the field projects as its declared type
       `T` (EXPR-7); over an `atomic<S>` connection, it projects as
       EXPR-7 gives for a field of an atomic struct.
     - For `each k in arg_keys(Ps) { ... }` or
       `each T in types(Ps) { ... }`, a loop in the body over the keys
       of `Ps`, `for k in arg_keys(Ps)` (CTRL-15, GEN-17b), is judged
       where it is declared with the loop's key `k`, the type `Ps[k]`,
       and an entry `args[k]` of a pack of `Ps` (FN-19), meeting what
       the `each` states of its bound key or type, as a requirement on a
       generic parameter does (GEN-7, D1 to D4), and each instance has
       the loop's passes for the keys of `Ps` (GEN-7, I6).

  2. Under any other `requires` the `each` makes nothing known in the
     body.
  3. Where an `R has S` of the `requires` states a field too, `v` and
     `getattr_(row, name)` in a loop `for name, v in row` still have the type
     that reading that field of `row` gives for the struct itself
     (CTRL-15, TYPE-9, EXPR-7), without widening from S. `row.price` has
     the type that S gives (GEN-59, condition 6).

  Accepted illustration, complete module:

  ```hgl
  module examples.field_types_loop

  struct Row {
      id: i64
      name: str
  }

  operator leaf<T>(value: T) -> str

  impl const fn leaf(value: i64) -> str => "i64"
  impl const fn leaf(value: str) -> str => "str"

  const fn summary<S>(value: S) -> str
      requires each T in field_types(S) { leaf(T) -> str }
  {
      var out = ""
      for name, field in value {
          out += name + ":" + leaf(field) + ";"
      }
      return out
  }

  test loop {
      assert summary(Row(id: 1, name: "a")) == "id:i64;name:str;"
  }
  ```

  The `each` is the whole `requires` of `summary`, so `leaf(field)` is
  known in the loop where `summary` is declared, and the instance for a
  `Row` has a pass for `id` and one for `name`. Deliberate rejection,
  bounded fragment: the same body under
  `requires S == Row || each T in field_types(S) { leaf(T) -> str }`
  rejects where it is declared: the `each` need not hold, and makes
  nothing known (condition 2).

  Accepted illustration of an `each` over a pack's types and over its
  keys, complete module:

  ```hgl
  module examples.pack_each_loop

  abstract struct Shape { name: str }

  struct Round : Shape { radius: f64 }

  struct Box : Shape { side: f64 }

  operator leaf<T>(value: T) -> str

  impl const fn leaf(value: i64) -> str => "i64"
  impl const fn leaf(value: str) -> str => "str"

  const fn names<...Ts>(items: ...Ts) -> str
      requires each U in types(Ts) { U is Shape }
  {
      var out = ""
      for k in arg_keys(Ts) { out += items[k].name }
      return out
  }

  const fn tags<...Ps>(args: ...{Ps}) -> str
      requires each k in arg_keys(Ps) { leaf(Ps[k]) -> str }
  {
      var out = ""
      for k in arg_keys(Ps) { out += k + ":" + leaf(args[k]) + ";" }
      return out
  }

  test pack_loops {
      assert names(Round(name: "o", radius: 1.0), Box(name: "b", side: 2.0)) == "ob"
      assert tags(id: 1, label: "a") == "id:i64;label:str;"
  }
  ```

  In `names`, `each U in types(Ts) { U is Shape }` makes `items[k].name`
  known in the loop over `arg_keys(Ts)` (GEN-3e). In `tags`,
  `each k in arg_keys(Ps) { leaf(Ps[k]) -> str }` makes `leaf(args[k])`
  known in the loop over `arg_keys(Ps)` (GEN-7b). Conformance planned.

  Codes, each with its primary location:

  - `pack.cardinality`: an upper bound below the lower; the upper bound. Of a
    call that gives a pack a number of arguments its cardinality does not
    admit; the first argument beyond the upper bound, or the call's closing
    parenthesis where too few are given. Of a named pack that shares a
    function's type pack, FN-8e says when.
  - `field_types.form`: the view.

- **GEN-11.** A [generic parameter](#terms) is bound from the type of
  what a call is given, and from the type asked of its result (GEN-2).
  A `ref` mark changes nothing in that: it is a mode, and no part of a
  type. Nor does a read by an index or a member: it is a call.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.generic_references

  struct Quote { bid: f64 }

  fn pick<T>(flag: bool, ref low: T, ref high: T) -> ref T {
      when modified(flag) {
          if flag { return high }
          return low
      }
  }

  fn follow<T>(value: T) -> T {
      when { return value }
  }

  fn picked(flag: bool, bid: f64, ask: f64) -> f64 {
      let chosen = follow(pick(flag, bid, ask))
      return chosen
  }

  fn first_of<T>(items: list<T, 3>) -> T {
      let first = items[0]
      return first
  }

  fn best(quote: Quote) -> f64 {
      let bid = follow(quote.bid)
      return bid
  }

  fn mixed(flag: bool, bid: f64, count: i64) -> f64 {
      # expect-error(type, "type.mismatch")
      let chosen = follow(pick(flag, bid, count))
      return chosen
  }

  test generic_references {
      assert eval picked(flag: [true], bid: [1.0], ask: [2.0]) == [2.0]
      assert eval first_of(items: [[1.0, 2.0, 3.0]]) == [1.0]
      assert eval best(quote: [Quote(bid: 3.0)]) == [3.0]
  }
  ```

  Each `let` expects no type, so the arguments alone bind. `pick` binds
  `T` as `f64` from `bid`, a [connection](#terms) of `f64` given to
  `ref low: T`, and `follow` binds its `T` as `f64` from the `ref`
  result of `pick`. In `mixed`, `count` is an `i64` and does not fit
  that `T`. `items[0]` is a call of `getitem_` and `quote.bid` of
  `getattr_`: each binds the generics of core's
  [candidate](#terms) from the connection it reads.

  1. No type holds a reference (TYPE-12), so argument inference removes
     none.
  2. A generic binds from the type of the connection it is given, at a
     `ref` parameter as at any other (FN-16). An argument that does not
     fit what is so bound rejects a function's call (`type.mismatch`).
     At an [operator](#terms)'s call the candidate is not
     [admitted](#terms), and the call rejects where none is left
     (`operator.no_candidate`, GEN-2).
  3. `ref low: T` given a connection of `f64` binds T to `f64`, and so
     does `value: T` given a `ref` result of `f64`, whose target that
     input observes (TIME-10).
  4. A [requested output](#terms) binds a whole output variable as
     requested, or, where it is nullable, as GEN-2 says (GEN-11a).
  5. A structural projection is a call of `getattr_` or `getitem_`
     (GEN-19, GEN-21), and binds the generics of the candidate it
     selects as any call does (GEN-2). One of the language's own types
     keeps EXPR-7's rejections (`type.mismatch`, `member.unknown`,
     `tuple.index`); only one that selects among a program's candidates
     rejects with `operator.no_candidate` (GEN-19).

  GEN-11a. **A requested output.** Where a call's result is a type
  parameter alone, `-> T`, what the call writes, and then what its
  place asks of the result, can bind `T` before any argument is looked
  at.

  1. A whole output variable is a result that is a type parameter
     alone, `-> T`, marked `ref` or not. A [generic argument](#terms)
     the call writes for it binds it whole, nullable included:
     `head<i64?>(values)` makes `T` an `i64?`.
  2. Where the call writes none, a place that is not nullable binds `T`
     to the type it expects. It binds nothing where a `requires` lists
     what `T` can be, as `O in {T, result<T, error>}` does for O, the type
     that the place expects is not one so listed, the call writes a type
     that is, and lifting passes a connection of it to the place as
     another type (FN-12): a `rolling_window<f64, 3>` as a `list<f64>`, a
     `dict<str, atomic<Order>>` as a `dict<str, Order>`. The place then
     asks as GEN-5c has it (condition 6).
  3. Where the call writes none, a nullable place `U?` binds nothing
     before the arguments. The arguments decide `T`, in declared
     parameter order, or a `requires` binds it, by an equality or a
     positive `any` (GEN-3, GEN-10).
  4. A call that none of these resolves rejects (`generic.unresolved`,
     GEN-2). A result so bound that does not fit its place rejects
     (`type.mismatch`, EXPR-5), or, at an operator's call that no
     candidate meets, with `operator.no_candidate` (GEN-5).

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.generic_requested_output

  const fn head<T>(values: list<T>) -> T => values[0]

  const fn required<T>(value: T?) -> T => value

  const fn fixed<T>() -> T requires T == i64 => 7

  const fn undecided() -> i64 {
      # expect-error(type, "generic.unresolved")
      let x: i64? = required(null)
      return 1
  }

  const fn written_first() -> f64 {
      # expect-error(type, "type.mismatch")
      let real: f64 = head<i64>([1, 2])
      return real
  }

  const fn open_place() -> i64 {
      # expect-error(type, "type.mismatch")
      let real: f64? = head([1, 2])
      return 1
  }

  test requested_output {
      let real: f64 = head([1, 2])
      assert real == 1.0
      let whole = head([1, 2])
      assert whole == 1
      let written = head<i64?>([1, 2])
      assert written == 1
      let held: i64? = head([1, 2])
      assert held == 1
      let bound: i64? = fixed()
      assert bound == 7
      let kept: i64? = head<i64>([1, 2])
      assert kept == 1
  }
  ```

  `real` asks an `f64` of `head`: `T` is `f64`, and the literals are
  taken as `f64`. Nothing is asked for `whole`, so the arguments decide:
  an `i64`. `written` is an `i64?`, as the call writes, and `kept`
  writes `i64` in a nullable place. The nullable place of `held` leaves
  `T` to the arguments, an `i64`, and that of `bound` to the `requires`
  of `fixed`. In `undecided`, `null` says nothing of `T`, and nothing
  else does. In `written_first` the call writes `i64` before its place
  is looked at, and an `i64` is no `f64`. In `open_place` the place
  `f64?` binds nothing, the arguments make `T` an `i64`, and that
  result does not fit.
- **GEN-12.** Where two [candidates](#terms) take a call equally well,
  R6 of GEN-5 prefers the one whose parameter types say more about the
  arguments. This rule says how the two are compared, and in what order
  a generic is bound while a call is matched.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.specificity_compared

  operator held<T>(value: T) -> str

  impl fn held<T>(ref value: T) -> str {
      when modified(value) { return "variable" }
  }

  impl fn held(value: f64) -> str {
      when { return "f64" }
  }

  fn seen(price: f64) -> str => held(price)

  fn counted(count: i64) -> str => held(count)

  const fn same<T>(left: T, right: T) -> T => left

  operator matched<A, B>(a: A, b: B) -> str

  impl const fn matched<T>(a: T, b: T) -> str => "same"

  const fn later() -> i64 {
      # expect-error(type, "type.mismatch")
      let text = same(right: "a", left: 1)
      return 1
  }

  const fn unmatched() -> str {
      # expect-error(operator, "operator.no_candidate")
      return matched(1, "a")
  }

  test specificity_compared {
      assert eval seen(price: [1.0]) == ["f64"]
      assert eval counted(count: [1]) == ["variable"]
      assert same(right: 1, left: 2.0) == 2.0
      assert matched(1, 2) == "same"
  }
  ```

  `held(price)` selects the candidate for `f64`, the more specific:
  the `ref` of the other gives that one nothing. `held(count)` has the
  other alone. In `same(right: 1, left: 2.0)`, `left` is declared first
  and binds `T` as `f64`, whatever order the call writes. In `later` it
  binds `T` as `i64`, and `"a"` does not fit. In `unmatched` the one
  candidate of `matched` is not [admitted](#terms) for the same reason,
  and none is left. Bounded fragment: `flagged(ref value: f64)` and
  `flagged(value: f64)` of one [operator](#terms) differ by the mark
  alone, so neither [outranks](#terms), and `flagged(price)` is
  ambiguous (`operator.ambiguous`, GEN-5).

  1. Compare structural specificity (GEN-5, R6) component by component
     (GEN-12a).
  2. A `ref` mark adds no priority (FN-16).
  3. A repeated variable counts once (GEN-12b).
  4. A prior binding constrains every later occurrence in declared
     parameter order. A later one that does not fit it rejects a
     function's call (`type.mismatch`). At an operator's call the
     candidate is not admitted, and the call rejects where none is
     admitted (`operator.no_candidate`, GEN-2).

  GEN-12a. **Component by component.** Two candidates are compared one
  component at a time. To outrank, one must be at least as specific at
  every component, and more specific at one.

  1. The components are the parameters the operator declares, one by
     one (GEN-5e), and the parts of a parameter's type, one by one. A
     value in a type, a list's size or a generic value argument of a
     struct, is a part as a type in it is.
  2. A candidate outranks another where it is at least as specific at
     every component and more specific at one.
  3. Where each is more specific at a different component, neither
     outranks (GEN-5e).
  4. At a part that is a value, a candidate that writes the value is
     more specific than one that writes a generic value parameter there
     (GEN-5n), and either is more specific than a list that writes no
     size. A value is written where the part is a constant that names
     no generic parameter of the candidate: `2`, the name of a constant,
     `WIDTH`, or `WIDTH + 1`, as in `list<i64, WIDTH>` (TYPE-10). Two
     that write the value are as specific as each other, whichever way
     each spells it.

  Accepted illustration, complete module:

  ```hgl
  module examples.specificity_components

  operator paired<A, B>(a: A, b: B) -> str

  impl const fn paired<A, B>(a: A, b: B) -> str => "any"

  impl const fn paired<B>(a: i64, b: B) -> str => "first i64"

  impl const fn paired<T, const N: i64>(a: i64, b: list<T, N>) -> str => "sized"

  impl const fn paired(a: i64, b: list<i64, 2>) -> str => "exact"

  test specificity_components {
      assert paired("a", "b") == "any"
      assert paired(1, "b") == "first i64"
      assert paired(1, ["a", "b"]) == "sized"
      assert paired(1, [1, 2]) == "exact"
  }
  ```

  The components of `paired` are its parameters `a` and `b`, and in `b`
  the parts of a list: its element and its size
  (GEN-5n). "first i64" is more specific than "any" at `a` and as
  specific at `b`. "sized" is as specific as that at `a` and more at
  `b`. "exact" is as specific as "sized" at `a`, and more at both parts
  of `b`: `i64` over `T` at the element, and 2 over `N` at the size
  (condition 4). So each outranks those before it for a call all of
  them take.
  Bounded fragment: candidates for `tuple<i64, B>` and for
  `tuple<A, i64>` are each more specific at one part of a `(1, 1)`.
  Neither outranks, and the call is ambiguous (`operator.ambiguous`,
  GEN-5). So it is with values: for
  `struct Grid<const r: i64, const c: i64>`, candidates for
  `Grid<r, 1>` and for `Grid<1, c>` each write one value of a
  `Grid<1, 1>`, and that call is ambiguous. A `Grid<2, 1>` has the
  first alone, and a `Grid<1, 2>` the second.
  Bounded fragment, a constant's name (condition 4): with
  `const WIDTH: i64 = 2`, a candidate for `list<i64, WIDTH>` writes the
  size, and a list of two `i64` selects it before one for
  `list<i64, n>`. Beside a candidate for `list<i64, 2>` it writes the
  same value in another spelling: the two tie (GEN-6h), and that call
  is ambiguous (`operator.ambiguous`).
  Bounded fragment, no size: of candidates for `list<i64, 2>` and for
  `list<i64>`, with none for `list<i64, n>`, a list of two `i64`
  selects the first, and a list of three has the second alone.

  GEN-12b. **A repeated variable.** A candidate that writes one
  variable in two components asks that both be of one type. Beside a
  candidate that is the same but for writing independent variables
  there, it is the more specific.

  1. A repeated variable counts once: its first occurrence binds it,
     and each later one must fit that binding (GEN-12, condition 4).
  2. Where two admitted candidates differ only in that one repeats a
     variable where the other writes independent ones, and no other
     rank step parts them, the candidate that repeats it is the more
     specific, and is selected.

  Accepted illustration, bounded fragment, with candidates
  `rel<T>(a: T, b: T)` and `rel<A, B>(a: A, b: B)` of one operator:
  `rel(1, 2)` selects the first. Once `a` binds `T`, `b` has to fit
  that binding, so that candidate is more specific than the one with
  independent variables. `rel(1, "x")` selects the second: the first is
  not admitted, `"x"` not fitting the `T` that `1` bound.
- **GEN-13.** A [generic parameter](#terms) stands for something fixed
  where the program is compiled: a type, a type pack, or a value. This
  rule says how its kind is told, what its value's type is, when two
  sets of [generic arguments](#terms) make the same thing, and how many
  [instances](#terms) one call may make.

  Accepted illustration, complete module:

  ```hgl
  module examples.generic_kinds

  struct Box<T> { value: T }

  struct Scaled<const k: f64> { value: f64 }

  const fn width<T, N>(items: list<T, N>) -> i64 => N

  const fn inner<const N: i64>() -> i64 => N

  const fn outer<const N: i64>() -> i64 => inner<N + 1>()

  test generic_kinds {
      let three: list<i64, 3> = [1, 2, 3]
      assert width(three) == 3
      assert Box(value: 7).value == 7
      let one: Scaled<1> = Scaled<1.0>(value: 2.0)
      assert one.value == 2.0
      assert outer<1>() == 2
  }
  ```

  In `width`, `T` is a type and `N` a value, a list's size: each is
  told by where it stands. `Scaled<1>` and `Scaled<1.0>` are one type,
  so `one` takes the value constructed. `outer<1>()` makes the instance
  `outer<1>`, and that one makes `inner<2>`.

  1. A generic parameter denotes a type, type pack, or compile-time
     ordinary value, never a temporal [connection](#terms) or current
     payload.
  2. A type parameter bound to none (GEN-1) denotes no result.
  3. The table names the sub-rules.

  | Case | Rejects with | Sub-rule |
  | --- | --- | --- |
  | The kind of a parameter: a type or a value | `generic.kind_conflict`, `generic.kind_unresolved`, `generic.unresolved` | GEN-13a |
  | The type of a value parameter | `requires.unmet`, `generic.unresolved`; of an [operator](#terms), `operator.no_candidate` | GEN-13b |
  | The same generic arguments, one type or one instance | `type.mismatch` | GEN-13c |
  | The instances a call makes | `generic.instance_limit` | GEN-13d |

  GEN-13a. **The kind of a parameter.** A parameter written with
  neither `const` nor `...` is a type or a value by how its declaration
  uses it. One that is used both ways, or by a struct in neither,
  rejects.

  1. Infer its kind from signature positions and constraints: the type
     of a parameter, a result, or a field, or a part of one, makes it a
     type, and so do `...S`, `S[name]` and `field_names(S)` (TYPE-26); a
     size or a default makes it a value; as an argument of a generic
     type it is what that type's parameter is.
  2. An explicit `const N: V` declares a value parameter of ordinary
     type V.
  3. Reject conflicting kinds (`generic.kind_conflict`), and a struct's
     parameter whose kind no field or constraint determines
     (`generic.kind_unresolved`).
  4. A function or an [operator](#terms) whose signature and constraints
     determine no kind for a parameter is accepted: a call supplies the
     parameter, a type or a value, and one that does not rejects
     (`generic.unresolved`). GEN-6k, condition 6, says what a candidate of
     such an operator declares.
  5. A native type's parameter is a type by its declaration, and no kind is
     inferred for it (NATIVE-8).

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.generic_kind_inference

  struct Box<T> { value: T }

  struct Wrap<T> { inner: Box<T> }

  struct Sized<N> { values: list<f64, N> }

  # expect-error(type, "generic.kind_conflict")
  struct Mixed<X> { values: list<X, X> }

  # expect-error(type, "generic.kind_unresolved")
  struct Unused<X> { value: i64 }

  const fn typed<const N: f64>() -> f64 => N

  const fn free<X>() -> i64 => 1

  const fn unsupplied() -> i64 {
      # expect-error(type, "generic.unresolved")
      return free()
  }

  test kind_inference {
      assert Wrap(inner: Box(value: 7)).inner.value == 7
      let three: list<f64, 3> = [1.0, 2.0, 3.0]
      assert Sized(values: three).values[2] == 3.0
      assert typed<1>() == 1.0
      assert free<i64>() == 1
  }
  ```

  The `T` of `Wrap` is a type: it is the argument of `Box`, whose
  parameter is one. The `N` of `Sized` is a size, a value. `X` is the
  element and the size of one list in `Mixed`, and stands nowhere in
  `Unused`. `free` uses `X` nowhere and is accepted: `free<i64>()`
  supplies it, and `free()` does not. Bounded fragment: in
  `const fn defaulted<X>(value: i64 = X) -> i64`, `X` is a default, and
  so a value.

  GEN-13b. **The type of a value parameter.** A value parameter has a
  type as well as a value. A `requires` may ask something of that type,
  which says nothing of the value.

  1. `type(N) in {i64, f64}` constrains the ordinary type of a value
     parameter N; `T in {i64, f64}` instead constrains a type parameter
     T. A function's call or a struct's application that does not meet
     it rejects (`requires.unmet`, GEN-3). A [candidate](#terms) that
     does not is not [admitted](#terms) (GEN-5), and an operator's call
     left with none rejects (`operator.no_candidate`).
  2. `type(N)` is the type of N, a `Type` (TYPE-18), fixed where the
     program is compiled: it reads no runtime payload.
  3. Constraining N's type does not resolve N's value: a call where
     nothing else resolves N leaves it unresolved
     (`generic.unresolved`, GEN-2).

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.generic_value_type

  const fn configuration<N>() -> bool requires type(N) in {i64, f64} => true

  const fn text() -> bool {
      # expect-error(constraint, "requires.unmet")
      return configuration<"a">()
  }

  const fn unvalued() -> bool {
      # expect-error(type, "generic.unresolved")
      return configuration()
  }

  test value_type {
      assert configuration<1>()
      assert configuration<1.5>()
  }
  ```

  `N` is a value: `type(N)` is asked of it, and a call writes it. `1`
  is an `i64` and `1.5` an `f64`; `"a"` is a `str`, which the
  `requires` does not list (GEN-3). `configuration()` writes no `N`,
  nothing else resolves it, and the `requires` supplies none.

  GEN-13c. **The same arguments, the same thing.** A generic type or
  function written twice with the same arguments is one type, or one
  instance. Constants are the same as UNIT-13 has them, however they
  are written.

  1. Generic arguments that are the same, each type canonical and each
     value one constant (UNIT-13), make one type, or one instance of a
     generic function; arguments that differ make another.
  2. For `struct Scaled<const k: f64>`, `Scaled<1>` and `Scaled<1.0>`
     are one type, and `Scaled<-0.0>` is not `Scaled<0.0>`: one given
     where the other is expected is a value of another type
     (`type.mismatch`, EXPR-5).

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.generic_identity

  struct Scaled<const k: f64> { value: f64 }

  const fn reciprocal<const k: f64>() -> f64 => 1.0 / k

  const fn signed() -> f64 {
      # expect-error(type, "type.mismatch")
      let zero: Scaled<0.0> = Scaled<-0.0>(value: 1.0)
      return zero.value
  }

  test identity {
      let one: Scaled<1> = Scaled<1.0>(value: 2.0)
      assert one.value == 2.0
      assert reciprocal<1>() == reciprocal<1.0>()
  }
  ```

  `1` and `1.0` are one `f64` constant, so `Scaled<1>` and
  `Scaled<1.0>` are one type, and `reciprocal<1>` and
  `reciprocal<1.0>` one instance. `-0.0` and `0.0` are two constants,
  though they are equal (GEN-3): a `Scaled<-0.0>` is no `Scaled<0.0>`.

  GEN-13d. **The instances a call makes.** One instance may call for
  another. All of them are made where the program is compiled, so a
  call that makes instances of one declaration without end is rejected
  there.

  1. A call makes the instance its generic arguments name, and that
     instance the ones its body calls for, at any depth.
  2. Where the instances of one declaration never end when the program
     is compiled, the program rejects, whatever a run of it would do.
  3. An implementation has a bound on the instances of one declaration,
     and rejects the program where they pass it, with the code
     `generic.instance_limit`, at the call that makes the first of
     them.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.generic_instances

  const fn inner<const N: i64>() -> i64 => N

  const fn middle<const N: i64>() -> i64 => inner<N + 1>()

  const fn outer<const N: i64>() -> i64 => middle<N + 1>()

  const fn turn<const N: i64>(steps: i64) -> i64 {
      if steps <= 0 { return N }
      return turn<(N + 1) % 4>(steps - 1)
  }

  const fn grow<const N: i64>(x: i64) -> i64 {
      if x <= 0 { return N }
      return grow<N + 1>(x - 1)
  }

  const fn grown() -> i64 {
      # expect-error(type, "generic.instance_limit")
      return grow<0>(3)
  }

  test instances {
      assert outer<1>() == 3
      assert turn<0>(6) == 2
  }
  ```

  `outer<1>()` makes `outer<1>`, which calls for `middle<2>`, which
  calls for `inner<3>`: three instances. `turn<0>` calls for `turn<1>`,
  and so round to `turn<0>` again: four instances, each made once,
  however long the calls go on. `grow<N>` calls for `grow<N + 1>`
  whatever `x` is, so `grow<0>(3)` makes `grow<0>`, `grow<1>` and on
  without end, and rejects at that call, though a run of it would
  return 3.

  Codes, each with its primary location:

  - `generic.kind_conflict`: the later use.
  - `generic.kind_unresolved`: the parameter's name.

- **GEN-14.** In an expression, a `<` written directly after a name
  may open [generic arguments](#terms), and a `<` set apart from it
  compares. This rule says which it is, from how it is written and
  what the name is, how the arguments inside are read, and where they
  close.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.generic_argument_syntax

  struct Box<T> { value: T }

  const limit: i64 = 2

  const fn count<T>(n: i64) -> list<T> => []

  const fn scaled<T>{by: i64 = 2}(value: i64) -> i64 => value * by

  const fn unopened() -> bool {
      # expect-error(type, "generic.invalid_application")
      let less = count<3
      return true
  }

  const fn ordered() -> bool {
      # expect-error(type, "generic.invalid_application")
      let less = Box < 3
      return true
  }

  test generic_argument_syntax {
      let small = limit < 3
      assert small
      assert Box<i64>(value: 7).value == 7
      let values = count<i64>(3)
      assert values == []
      assert scaled<i64>{by: 3}(4) == 12
      assert scaled<i64> {by: 3}(4) == 12
  }
  ```

  `limit` is a constant, so `limit < 3` compares. In `Box<i64>(...)`
  and `count<i64>(3)` the `<` directly follows a generic type and a
  generic function, and opens arguments. `count<3` is written the same
  way: its `<` opens arguments, `3` with nothing after it is none, and
  it is not read again as a comparison. `Box < 3` compares a type's
  name, which `<` does not order. The braces of `scaled`'s
  configuration follow its `>` at once or after a space, as they follow
  a name (EXPR-10).

  1. Retain `<...>` for generic arguments.
  2. In a type position, or directly following (LEX-27) a name resolved
     to a generic type, function, [operator](#terms), or interface
     (SVC-3b) in an expression, `<` opens generic arguments rather than
     a comparison.
     Directly following is with no whitespace, comment, line break or
     line continuation between the two. LEX-27 asks it twice of a call
     or a constructor that writes no configuration: the `<` touches the
     name, and the `(` touches the `>`. Where a call writes its
     configuration (EXPR-10), or an interface is given with its options
     (SVC-3a), those braces stand after the `>`, and a call's `(`
     touches their `}` and not the `>`. Their `{` follows
     the `>` as it follows a name that has no generic arguments
     (EXPR-10): it is the next token, and spaces may stand between. So
     `latest<f64>{path: "b"}("a")` and `latest<f64> {path: "b"}("a")`
     are one call, and `latest<f64>{path: "b"} ("a")` is none. With a
     gap before the `<` or before the `(`, `Box <i64>(value: 7)` or
     `Box<i64> (value: 7)`, there is no application, and it rejects;
     so does the type `Box <i64>`. In an expression a `<` that stands
     apart from the name before it is a comparison (LEX-27).
  3. Reject an invalid application without comparison fallback
     (`generic.invalid_application`): a `<` that directly follows such
     a name and opens no arguments.
  4. Ordinary `<` and `>` do not order type names. A `<` comparison
     whose left operand is a generic type's name, `Box < 3`, rejects
     the same way (`generic.invalid_application`).
  5. The table names the sub-rules.

  | Case | Rejects with | Sub-rule |
  | --- | --- | --- |
  | What each argument is: a type or a value | `generic.argument_kind`, `generic.argument_constant` | GEN-14a |
  | The spelling `Type` as an argument | `generic.argument_kind`, `generic.argument_constant` | GEN-14b |
  | Where the argument list closes | | GEN-14c |

  GEN-14a. **What each argument is.** An argument is a type, for a
  type parameter or a type pack, or a value, for a value parameter:
  the [generic parameter](#terms) decides. The way an argument is
  written does not.

  1. Check each argument against the corresponding parameter kind;
     shared name syntax is not a second interpretation. One of the
     other kind rejects (`generic.argument_kind`).
  2. A lone name among the arguments is a constant when it names a
     value.
  3. Value arguments must satisfy GEN-8: each given to a value
     parameter is a compile-time constant, and one that is not rejects
     (`generic.argument_constant`).
  4. A lone name of a constant (UNIT-13), of a generic value
     parameter, or of a local or a parameter, other than `Type`
     (GEN-14b), rejects with `generic.argument_kind` where every place
     it may take is a type parameter's or a type pack's: in a call, a
     written type, a constructor and `instantiate`. It rejects with
     that code alone: not with `type.not_a_type` (UNIT-10, GEN-13), and
     not with `generic.argument_constant`, which is a value
     parameter's (condition 3).
  5. After an expansion of a type pack whose length is a range, the
     places a name may take are those the lengths leave for it.
     Condition 4 rejects it only where every one is a type's; otherwise
     the pack's lengths decide (GEN-10d).
  6. The first operand of the built-in `list` is a type by the
     [grammar](types-and-values.md#grammar) and no generic argument:
     `list<limit>` rejects with `type.not_a_type` (UNIT-10).

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.generic_argument_kinds

  struct Box<T> { value: T }

  struct Row<T, ...Ts> { first: T }

  const limit: i64 = 2

  const fn count<T>(n: i64) -> list<T> => []

  # expect-error(type, "generic.argument_kind")
  instantiate count<limit>

  const fn sized<T, const size: i64 = 3>(value: T) -> list<T, size> => [for i in 0..<size: value]

  const fn valued() -> i64 {
      # expect-error(type, "generic.argument_kind")
      return Box<3>(value: 7).value
  }

  const fn typed() -> f64 {
      # expect-error(type, "generic.argument_kind")
      return sized<f64, i64>(1.0)[0]
  }

  const fn named() -> i64 {
      # expect-error(type, "generic.argument_kind")
      let values = count<limit>(3)
      return 1
  }

  const fn annotated() -> i64 {
      # expect-error(type, "generic.argument_kind")
      let box: Box<limit> = Box(value: 7)
      return box.value
  }

  const fn constructed() -> i64 {
      # expect-error(type, "generic.argument_kind")
      return Box<limit>(value: 7).value
  }

  const fn listed() -> i64 {
      # expect-error(type, "type.not_a_type")
      let values: list<limit> = []
      return 1
  }

  const fn packed() -> i64 {
      # expect-error(type, "generic.argument_kind")
      let row: Row<i64, 3> = Row(first: 1)
      return 1
  }

  const fn runtime(n: i64) -> f64 {
      # expect-error(type, "generic.argument_constant")
      return sized<f64, n>(1.0)[0]
  }

  const fn parameter(n: i64) -> i64 {
      # expect-error(type, "generic.argument_kind")
      let values = count<n>(3)
      return 1
  }

  const fn local() -> i64 {
      let x = 2
      # expect-error(type, "generic.argument_kind")
      return Box<x>(value: 7).value
  }

  const fn rowed() -> i64 {
      let row: Row<i64, str, bool> = Row(first: 1)
      return row.first
  }

  test generic_argument_kinds {
      assert sized<f64, limit>(1.0)[1] == 1.0
      assert sized<f64, 2>(1.0)[1] == 1.0
  }
  ```

  `size` is a value parameter: `limit`, a lone name that names a
  constant, and `2` are values for it, and `i64` is a type. `n` is a
  value too, but a parameter, not known where the program is compiled:
  for the value parameter `size` it is no constant. `T` of `Box` and of
  `count` is a type parameter: `3` is a value, and so is `limit`, in
  `count<limit>(3)`, in `Box<limit>` written as a type or a
  constructor, and in `instantiate`; so are the parameter `n` and the
  local `x`, each rejected with `generic.argument_kind` alone
  (condition 4). The pack
  `Ts` of `Row` takes types, `str` and `bool`, and no `3`. The operand
  of `list<limit>` is no generic argument (condition 6).

  Accepted illustration and deliberate rejection after a ranged pack,
  bounded fragment, executable conformance planned:

  ```text
  struct Row<T, ...Ts> { first: T }

  struct Mixed<T, const n: i64, ...Ts> { first: T }

  const limit: i64 = 2

  const fn ranged<const n: i64, ...Us{1:2}>(items: ...Us) -> bool {
      # expect-error(type, "generic.argument_kind")
      let row: Row<...Us, n>? = null
      return true
  }

  const fn either<...Us{1:2}>(items: ...Us) -> bool {
      let row: Mixed<...Us, limit>? = null
      return true
  }
  ```

  In `ranged` every length of `Us` puts `n` in `Ts`, and it rejects. In
  `either` a length of one puts `limit` in the value parameter `n` of
  `Mixed`, so the application is admitted (condition 5, GEN-10d).

  GEN-14b. **The spelling `Type`.** `Type` is the type of a type
  (TYPE-18), and a value may be named `Type` as well. What an argument
  written `Type` is follows the parameter's kind. Where the declaration
  leaves the kind to the call, a value named `Type` comes first.

  1. For the spelling `Type` (TYPE-18), the parameter kind decides: a
     type parameter takes the descriptor type, as a type pack does, and
     a value parameter uses ordinary value lookup. Where that finds no
     value, `Type` is the descriptor type, a type where a value is
     asked, and rejects (`generic.argument_kind`).
  2. Where the call supplies the kind (GEN-13), use ordinary value
     lookup first.
  3. If it finds no value named `Type`, the argument supplies the
     descriptor type.
  4. A value so found is held to GEN-8 as any value argument is: one
     that is no compile-time constant rejects
     (`generic.argument_constant`).

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.generic_argument_type_spelling

  const fn sized<T, const size: i64 = 3>(value: T) -> list<T, size> => [for i in 0..<size: value]

  const fn empty<T>() -> list<T> => []

  const fn free<X>() -> i64 => 1

  const fn local_value() -> i64 {
      let Type = 2
      let kinds: list<Type> = empty<Type>()
      # expect-error(type, "generic.argument_constant")
      return free<Type>()
  }

  const fn no_value() -> f64 {
      # expect-error(type, "generic.argument_kind")
      return sized<f64, Type>(1.0)[0]
  }

  test with_constant {
      const Type: i64 = 2
      assert sized<f64, Type>(1.0)[1] == 1.0
      let kinds: list<Type> = empty<Type>()
      assert kinds == []
      assert free<Type>() == 1
  }

  test without_value {
      let kinds: list<Type> = empty<Type>()
      assert kinds == []
      assert free<Type>() == 1
  }
  ```

  `T` of `empty` is a type parameter, so `empty<Type>` takes the
  descriptor type, whatever is named `Type`: in `local_value` too.
  `size` is a value parameter: in `with_constant` it looks up the
  constant, 2, and in `no_value` it finds none. The signature of `free`
  says nothing of the kind of `X`, so the call supplies it. In
  `local_value` it finds the local `Type` first, a value that is no
  constant, and rejects. In `with_constant` it finds the constant. In
  `without_value` it finds none, and supplies the descriptor type.

  GEN-14c. **Where the argument list closes.** At the current generic
  nesting level a `>` closes the argument list, so a greater-than
  expression written there needs parentheses.

  1. At the current generic nesting level, `>` closes the argument
     list; parenthesize a greater-than expression used as a constant
     argument.
  2. Nested generic closers follow LEX-8: each is a separate `>` token,
     and closes the list of its own level.

  Accepted illustration, complete module:

  ```hgl
  module examples.generic_argument_closers

  struct Box<T> { value: T }

  const limit: i64 = 2

  const fn flagged<const on: bool>() -> bool => on

  test generic_argument_closers {
      assert flagged<(limit > 1)>()
      assert flagged<limit >= 1>()
      let nested: Box<Box<i64>> = Box(value: Box(value: 1))
      assert nested.value.value == 1
      let deep: list<list<i64>> = [[1]]
      assert deep[0][0] == 1
  }
  ```

  The parentheses keep `limit > 1` one argument. `>=` is one token and
  closes nothing. In `Box<Box<i64>>` the first `>` closes the inner
  list and the second the outer: two tokens, as in `list<list<i64>>`.
  Deliberate rejection, bounded fragment: `flagged<limit > 1>()` closes
  its list after `limit`, and what is left is no application
  (GEN-14, condition 3).

  Codes, each with its primary location:

  - `generic.invalid_application`: the name.
  - `generic.argument_kind`: the argument.

- **GEN-15.** A `requires` joins its terms with `!`, `&&` and `||`.
  This rule says how they group where no parentheses are written, and
  that the grouping decides which equalities may bind. Parentheses
  group as they are written.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.constraint_precedence

  const fn either<T>(value: T) -> str requires T == i64 || T == f64 && T == str => "either"

  const fn grouped<T>(value: T) -> str requires (T == i64 || T == f64) && T == str => "grouped"

  const fn other<T>(value: T) -> str requires !T in {i64} && T in {i64, f64} => "other"

  operator classed<T>(value: T) -> str

  impl const fn classed<T>(value: T) -> str requires T == i64 || T == f64 && T == str => "classed"

  const fn real() -> str {
      # expect-error(constraint, "requires.unmet")
      return either(1.5)
  }

  const fn whole() -> str {
      # expect-error(constraint, "requires.unmet")
      return grouped(1)
  }

  const fn text() -> str {
      # expect-error(constraint, "requires.unmet")
      return other("a")
  }

  const fn unclassed() -> str {
      # expect-error(operator, "operator.no_candidate")
      return classed(1.5)
  }

  test constraint_precedence {
      assert either(1) == "either"
      assert other(1.5) == "other"
      assert classed(1) == "classed"
  }
  ```

  The `requires` of `either` is `T == i64 || (T == f64 && T == str)`:
  it holds of an `i64`, and of an `f64` it does not, the second group
  asking a `str` as well. `grouped` writes the other grouping in
  parentheses, which no type meets. In `other` the `!` takes
  `T in {i64}` alone: an `f64` holds, and a `str`, no `i64` but not
  listed either, does not. The [candidate](#terms) of `classed` has
  the `requires` of `either`: for an `f64` it is not
  [admitted](#terms), and the call has no candidate.

  1. Constraint negation binds before conjunction, which binds before
     disjunction: `A || B && C` means `A || (B && C)`, for Boolean
     constraints A, B, and C. Parentheses override that grouping.
  2. Evaluate binding equalities under GEN-3's restrictions (GEN-15a).
  3. A `requires` so grouped that does not hold has the outcomes of
     GEN-3, condition 3. A function's call or a struct's application
     rejects (`requires.unmet`). A candidate whose `requires`, or whose
     [operator](#terms)'s, does not hold is not admitted (GEN-5, A6),
     and an operator's call left with none rejects
     (`operator.no_candidate`).
  4. A term can have no answer, where its test comes to a repeat. The
     program rejects only where the `requires` needs that answer
     (GEN-15b).

  GEN-15a. **Which equalities bind.** An equality binds only where the
  grouping leaves it under no `!` and no `||`. Anywhere else it tests
  what is already resolved.

  1. An equality under no `!` and no `||` may bind one unresolved
     [generic parameter](#terms) from known data, solved to a fixed
     point with the other positive conjuncts, in whatever order they
     are written: `A && B` and `B && A` accept the same calls and
     resolve the same (GEN-3c, condition 3).
  2. An equality under a `!` or a `||` only tests, under a double
     negation too. Where its parameter is already resolved, an equality
     tests it and binds nothing.
  3. Where no binding that is offered lets every conjunct hold, the
     `requires` does not hold, with the outcomes of GEN-15,
     condition 3. An equality whose binding an `any` beside it offers
     too is met by it, whichever is written first (GEN-10b).
  4. A parameter the call needs that nothing resolves rejects
     (`generic.unresolved`, GEN-2). Other sources resolve one as well:
     a [generic argument](#terms) the call writes or names, its
     arguments and its place, a positive conjunctive `any` (GEN-10),
     and a value parameter's default.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.constraint_bindings

  const fn bound<T>() -> T requires T == i64 && T in {i64, f64} => 7

  const fn loose<T>() -> i64 requires T == i64 || T == f64 && T == f64 => 7

  const fn doubled<T>() -> i64 requires !!(T == i64) => 7

  const fn sized<const n: i64 = 3>() -> i64 requires n == 3 || n == 4 => n

  const fn unbound() -> i64 {
      # expect-error(type, "generic.unresolved")
      return loose()
  }

  const fn negated() -> i64 {
      # expect-error(type, "generic.unresolved")
      return doubled()
  }

  const fn written() -> f64 {
      # expect-error(constraint, "requires.unmet")
      return bound<f64>()
  }

  test constraint_bindings {
      let seven = bound()
      assert seven == 7
      assert loose<i64>() == 7
      assert doubled<i64>() == 7
      assert sized() == 3
  }
  ```

  The equality of `bound` is a conjunct of the whole `requires`, and
  binds `T` as `i64`. Written, `bound<f64>()` resolves `T` first: the
  equality tests it, and does not hold. Those of `loose` stand under
  `||` and that of `doubled` under two `!`, so they only test:
  `loose()` and `doubled()` leave `T` unresolved, and with `T` written
  each holds. In `sized()` the equalities bind nothing either, and the
  default resolves `n`.

  GEN-15b. **A term with no answer.** The test of a requirement can come
  to a repeat that has no answer: one under a negation (GEN-16e), or one
  where a requirement holds only with the repeat left out (GEN-16f, and
  GEN-10g through `field_types`). The program rejects only where the
  `requires` needs that answer. So the order in which the terms are
  written changes neither whether a call is accepted nor its code.

  1. A requirement has no answer of its own where it needs such a
     repeat, or needs the answer of a candidate's `requires` that is left
     with none. One whose test comes to such a repeat and does not need
     it has its answer.
  2. An `||` with a side that holds, holds, and an `&&` with a side that
     does not hold, does not hold, whatever the other side is. Neither
     rejects. An `each` is in this an `&&` of what it asks of each
     element, and an `any` an `||` (GEN-10a).
  3. Anywhere else a term with no answer leaves what it stands in with
     none, a `!` among them.
  4. Where a call, an application or an `instantiate` request needs the
     answer of a `requires` that is left with none, a candidate's among
     them, the program rejects, at the place and with the code that the
     rule of the repeat gives (GEN-24).
  5. A call of an operator, and a requirement, needs the answer of A6
     for each candidate that A1 to A5 leave, since each is judged on its
     own before any is ranked (GEN-5). A6 is in this an `&&` of the
     operator's `requires` and the candidate's own (condition 2). One
     with no answer leaves the call or the requirement with none, though
     a more specific candidate would outrank it.
  6. An `any` that binds a generic passes over a binding only where a
     conjunct does not hold with it (GEN-10b). Where one has no answer
     with a binding, and no other fails to hold, the `requires` is left
     with none, and no later binding is taken. The answers for a binding
     after the one that is taken are not needed.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.requirement_order

  operator left<T>(value: T) -> str
  operator right<T>(value: T) -> str
  operator both<T>(value: T) -> str

  impl const fn left<T>(value: T) -> str requires !left(T) || T == i64 => "left"
  impl const fn right<T>(value: T) -> str requires T == i64 || !right(T) => "right"
  impl const fn both<T>(value: T) -> str requires !both(T) && T == i64 => "both"

  test other_side_holds {
      assert left(1) == "left"
      assert right(1) == "right"
  }

  test other_side_does_not_hold {
      # expect-error(operator, "operator.no_candidate")
      assert both(1.5) == "both"
  }
  ```

  The candidate of each operator asks that operator of its own `T` under
  a `!`, a repeat with no answer. For an `i64` the other side of the
  `||` holds, on the right in `left` and on the left in `right`, and both
  calls are accepted. For an `f64` the other side of the `&&` does not
  hold, so the candidate of `both` is not admitted. Deliberate
  rejections, bounded fragment, each at the call written (GEN-24,
  proposed: `requires.cycle`): `left(1.5)`, `right(1.5)` and `both(1)`,
  where the other side leaves the answer to the repeat. Accepted, bounded
  fragment: `shown(1)`, with
  `const fn shown<T>(value: T) -> str requires left(T) -> str => left(value)`
  beside them. The test of its requirement comes to the repeat too, and
  `left` takes an `i64` without it (condition 1).

  With `impl const fn left(value: f64) -> str => "f64"` beside them,
  `left(1.5)` still rejects: the generic candidate has no answer for an
  `f64`, though the other is more specific (condition 5). With
  `operator kept<T>(value: T) -> str requires T == i64` and
  `impl const fn kept<T>(value: T) -> str requires !kept(T) => "kept"`
  beside them, `kept(1.5)` rejects with `operator.no_candidate`: the
  operator's `requires` does not hold, so the candidate's own answer is
  not needed. `kept(1)` needs it, and rejects as `both(1)` does. With
  `const fn taken<U, ...Ts>(items: ...Ts) -> i64 requires any T in types(Ts) { U == T } && left(U) -> str => 1`
  beside them, `taken(1, 1.5)` is accepted, with `U` an `i64`. In
  `taken(1.5, 1)` the first binding, an `f64`, leaves `left(U) -> str`
  with no answer, and the program rejects at that requirement
  (condition 6; GEN-24, proposed: `requires.cycle`).

  The same holds of a repeat with no negation. With `R`, `a` and `b` of
  `examples.requirement_counted` ([GEN-16f](#rules)), where
  `b(i64, i64)` has no answer, and a `const fn g<A>(x: A) -> str` with
  the `requires` given, its two sides in either order:

  | The `requires` of `g` | `g(R(x: 1))` | `g(1)` |
  | --- | --- | --- |
  | `A == R \|\| b(i64, i64) -> str` | Accepted | Rejects (GEN-24, proposed: `requires.cycle`) |
  | `A == i64 && b(i64, i64) -> str` | Rejects (`requires.unmet`) | Rejects (GEN-24, proposed: `requires.cycle`) |
- **GEN-16.** A `requires` may hold a term written as a call,
  `label(T) -> str`. This rule says what such a term means: a
  [constraint predicate](#terms), which tests what is known where the
  program is compiled, or a [named operator requirement](#terms), which
  asks that an [operator](#terms) can be called with the types given, so
  that the body may call it.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.operator_requirement

  struct Point { x: f64 }

  operator label<T>(value: T) -> str

  impl const fn label(value: i64) -> str => "whole"

  const fn text<T>(x: T) -> str requires label(T) -> str => label(x)

  test holds {
      assert text(7) == "whole"
  }

  test does_not_hold {
      # expect-error(constraint, "requires.unmet")
      assert text(Point(x: 1.0)) == "point"
  }
  ```

  `text` requires `label` of its `T`, and its body calls it under that
  requirement. `label` has a [candidate](#terms) for an `i64`, so
  `text(7)` is accepted. It has none for a `Point`: the requirement does
  not hold, and `text(Point(x: 1.0))` rejects at that call.

  1. A term written as a call is a constraint predicate or a named
     operator requirement (GEN-16a).
  2. A named operator requirement holds where one most-specific
     candidate of the operator, of those that the declaration could
     call, takes the types and the [options](#terms) it gives, and gives
     the result where one is written (GEN-16b, GEN-16c, GEN-16h).
  3. A term that does not hold may make its `requires` not hold. A call
     of a function, or an application of a struct or of a native type
     (NATIVE-8), whose `requires` does not hold rejects
     (`requires.unmet`, GEN-3). A candidate whose
     `requires` does not hold is not [admitted](#terms) (GEN-5, A6), and
     a call of its operator left with no candidate rejects
     (`operator.no_candidate`).
  4. A `requires` states what the body of its own declaration uses. The
     compiler warns where the two differ (GEN-16i).

  | Of a constraint call | Rejects | Detail |
  | --- | --- | --- |
  | Its form, and what it is given: types | `requirement.operand`, where it is written | GEN-16a |
  | What it is tested against: the candidates that its declaration could call | | GEN-16b |
  | Its types and its result: taken as written, [widened](#terms), never [read](#terms); an `atomic` in an argument of a value call, but inside the argument of a `delta`, as the value it holds | | GEN-16c |
  | A test that comes back to a candidate it is testing | `operator.no_candidate`, for a call left with no candidate | GEN-16d |
  | The same with a negation on the way | Proposed code, GEN-24, where the answer needs the repeat | GEN-16e |
  | The same where a requirement on the way holds only with the candidate left out | Proposed code, GEN-24, where the answer needs that requirement | GEN-16f |
  | A modifier, `var` or `const`, before a type | | GEN-16g |
  | The options it names, in braces | `argument.unknown`, `argument.duplicate`, `requirement.operand` | GEN-16h |
  | What the body uses beside it | Warnings: `requires.incomplete`, `requires.unused`, `requires.excluded` | GEN-16i |

  GEN-16a. **A predicate or a requirement.** A term of a `requires`
  written as a call is one of two things, and what it names says which:
  a predicate, which tests what is known where the program is compiled,
  or an operator, which makes the term a requirement.

  1. Constraint calls share one syntactic form. Resolve their meaning
     from the referenced declaration or intrinsic: a constraint
     predicate tests compile-time data; a named operator requirement
     tests callability with the supplied types.
  2. A result arrow constrains that operator's result type, and options
     in braces name what the operator is given beside the types
     (GEN-16h). Neither is admitted on a predicate call.
  3. This grants no arbitrary function calls.
  4. What a named operator requirement is given are types: an argument
     that is a value, `leaf(7)`, or a set, `leaf({i64, str})`, rejects
     where the requirement is written (`requirement.operand`). What its
     options are given, GEN-16h says.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.requirement_forms

  operator total<T>(l: T, r: T) -> T properties<i64> { associative }

  impl const fn total(l: i64, r: i64) -> i64 => l + r

  operator less<T>(l: T, r: T) -> T

  impl const fn less(l: i64, r: i64) -> i64 => l - r

  const fn fold3<T>(f: const fn(T, T) -> T, a: T, b: T, c: T) -> T requires associative(f) => f(f(a, b), c)

  const fn sum3<T>(a: T, b: T, c: T) -> T requires total(T, T) -> T => total(total(a, b), c)

  test forms {
      assert fold3(total, 1, 2, 3) == 6
      assert sum3(1, 2, 3) == 6
  }

  test no_law {
      # expect-error(constraint, "requires.unmet")
      assert fold3(less, 1, 2, 3) == 0
  }
  ```

  `associative(f)` is a predicate (GEN-18): it holds of `total`, whose
  properties declare the law for an `i64`, and not of `less`.
  `total(T, T) -> T` names an operator, and is a requirement. Deliberate
  rejection, bounded fragment: `requires total(T, 7)`, whose second
  argument is a value, rejects where it is written
  (`requirement.operand`).

  GEN-16b. **Tested against what the declaration could call.** A
  requirement asks for an operation that the body may use, so the
  candidates that answer it are those a call in that body selects among
  (GEN-5a).

  1. A requirement in the `requires` of a graph is tested against the
     operator's [temporal candidates](#terms) and its value candidates.
     A candidate that is a graph, and an adaptor written with a body,
     are graphs here.
  2. One in the `requires` of a node, of a value function or of a value
     candidate is tested against the value candidates alone, and so is
     one in the `requires` of a declaration that has no HGL body: an
     operator, a struct, a service or a native declaration.
  3. It holds where one most-specific candidate of those takes the types
     supplied (GEN-5). In a graph a temporal candidate outranks a value
     candidate for the same types, as for a call with a temporal
     argument (GEN-5o). A requirement gives no connection, so a `var`
     mark drops no value candidate (GEN-5b).
  4. So a graph may state what a node or a value function that it calls
     may not: core's candidates of `+{invalid: .identity}` are temporal,
     and `add_{invalid: .identity}(T, T) -> T` holds in a value function
     only for a type whose program declares a value candidate with that
     option.
  5. In a graph a requirement does not say which kind of candidate
     answers it. A use that takes one kind alone is admitted under it
     where the graph is declared (GEN-7, D2), and each
     [instance](#terms) rejects where its type has none of that kind
     (GEN-7, I1; `operator.no_candidate`):

     - An assignment into a [connection](#terms), by `setitem_` or
       `setattr_`, takes a temporal candidate (GEN-21).
     - A call in an anonymous value function takes a value candidate.
     - An operator given where a `const fn(...)` is expected takes a
       value candidate (FN-17a).
     - A call of an operator whose candidate is a node or a value
       function, and requires the same operator, needs a value candidate
       of it (condition 2).

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.requirement_callable

  operator tick<V>(value: V) -> V

  impl fn tick(value: i64) -> i64 {
      when { return value }
  }

  impl const fn tick(value: f64) -> f64 => value

  operator pass<T>(a: T) -> T

  impl fn pass<T>(a: T) -> T requires tick(T) -> T => tick(a)

  operator hold<T>(a: T) -> T

  impl fn hold<T>(a: T) -> T requires tick(T) -> T {
      when { return tick(a) }
  }

  const fn computed<T>(a: T) -> T requires tick(T) -> T => tick(a)

  fn reals(x: f64) -> f64 => pass(x)

  fn wholes(n: i64) -> i64 => pass(n)

  fn held(x: f64) -> f64 => hold(x)

  fn passed_on<T>(a: T) -> T requires tick(T) -> T => hold(a)

  fn passed_real(x: f64) -> f64 => passed_on(x)

  fn passed_whole(n: i64) -> i64 {
      # expect-error(operator, "operator.no_candidate")
      return passed_on(n)
  }

  fn held_whole(n: i64) -> i64 {
      # expect-error(operator, "operator.no_candidate")
      return hold(n)
  }

  fn computed_whole(n: i64) -> i64 {
      # expect-error(constraint, "requires.unmet")
      return computed(n)
  }

  test callable {
      assert eval reals(x: [1.5]) == [1.5]
      assert eval wholes(n: [1]) == [1]
      assert eval held(x: [1.5]) == [1.5]
      assert eval passed_real(x: [1.5]) == [1.5]
  }
  ```

  `tick` has a value candidate for an `f64` and a temporal one for an
  `i64`. `pass` is a graph, and may call either: its requirement holds
  of both. The candidate of `hold` is a node and `computed` a value
  function, and each may call the value candidate alone: of an `i64`
  their requirements do not hold, so `hold(n)` has no candidate, and
  `computed(n)` rejects. `passed_on` is a graph that gives its `a` to
  `hold`. It is accepted where it is declared, with the warning
  `requires.unused`, since it states `tick` and uses `hold` (GEN-16i).
  Its instance for an `i64` rejects, as `hold(n)` does (condition 5).
  Conformance planned.

  GEN-16c. **Types and result as written.** A call can
  read a `T?` or a `result`, and its place can give a result
  its form. A requirement has no value to read and no place: neither an
  argument nor a candidate's result is read. Widening still applies, and
  a requirement that asks for a value call takes an `atomic`, at any depth
  of an argument but inside the argument of a `delta`, as the value it
  holds (FN-12).

  1. The types are taken as supplied. A requirement gives no value to
     read: a candidate that takes a T answers no requirement of a `T?`
     (ERR-12) or of a `result<T, error>` (ERR-15), and one that takes
     either [whole](#terms) does.
  2. An argument is widened as an ordinary value is at a call (GEN-5).
     A requirement supplies no connection, so none is made a success: a
     candidate that takes a `result<T, error>` answers no requirement
     of a T. For
     `convert(D) -> str`, GEN-5d tests the supplied operand type D.
  3. A result arrow is taken as written too. A requirement has no place
     for a result to take its form at: a candidate that gives a
     `result<R, error>` or an `R?` answers no requirement of `-> R`,
     though a call that gives an ordinary value meets a place that asks
     an R (GEN-5), and one that gives a
     `result<R, error>` answers none of `-> R?`.
  4. One that gives R answers a requirement of `-> R?` (TYPE-14).
  5. A requirement that is tested against the value candidates alone
     (GEN-16b, condition 2) asks for a value call, whatever its operator
     is and wherever its types come from, `field_types` (GEN-10e) among
     them. A value candidate takes an argument type `atomic<X>` there as
     X, the type of the value that the call is given (TYPE-12), and
     conditions 1 and 2 are then of X: `compare_(T, T)` with
     `atomic<list<Tree>>` for T is answered by a
     `compare_<V>(list<V>, list<V>)`, V being `Tree`. The whole
     argument type is converted as FN-12 converts the type of a lifted
     argument: `span(dict<str, atomic<Folder>>)` is answered by a candidate
     for a `dict<str, Folder>`. So the argument of a `delta` stays as it is
     written: a candidate for a `delta<list<i64>?>` answers no requirement
     of a `delta<atomic<list<i64>?>>`, another type (TYPE-16b). The type
     that the requirement gives stays as
     it is written, and a result arrow is taken as condition 3 has it.
  6. A [temporal candidate](#terms) never answers a requirement through
     the payload of an `atomic`, at any depth: to it an `atomic<X>` is one
     endpoint, whole. So where the only candidate for X is temporal, a
     requirement of condition 5 does not hold.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.requirement_as_written

  struct OnlyInt { v: i64 }

  operator label<T>(value: T) -> str

  impl const fn label(value: OnlyInt) -> str => "only"

  const fn text<T>(x: T) -> str requires label(T) -> str => label(x)

  const fn plain(x: OnlyInt) -> str => text(x)

  const fn maybe(x: OnlyInt?) -> str {
      # expect-error(constraint, "requires.unmet")
      return text(x)
  }

  operator parse<R, T>(value: T) -> R

  impl const fn parse(value: str) -> result<i64, error> => ok(7)

  const fn number<T>(x: T) -> i64 requires parse(T) -> i64 => parse<i64>(x)

  const fn outcome<T>(x: T) -> result<i64, error>
      requires parse(T) -> result<i64, error> => parse(x)

  const fn direct(x: str) -> i64 => parse<i64>(x)

  const fn generic(x: str) -> i64 {
      # expect-error(constraint, "requires.unmet")
      return number(x)
  }

  operator half<R, T>(value: T) -> R

  impl const fn half(value: i64) -> i64 => value // 2

  const fn halved<T>(x: T) -> i64? requires half(T) -> i64? => half(x)

  test as_written {
      assert plain(OnlyInt(v: 1)) == "only"
      assert direct("7") == 7
      assert is_ok(outcome("7"))
      assert halved(4) == 2
  }
  ```

  `label` has a candidate for an `OnlyInt` alone, so `text` of an
  `OnlyInt?` rejects: the requirement reads no nullable (condition 1).
  `direct` calls `parse` at a place, which reads the result. `number`
  requires `-> i64`, which a candidate that gives a `result<i64, error>`
  does not answer, so `number(x)` rejects; `outcome` requires the result
  itself, and is accepted (condition 3). The candidate of `half` gives
  an `i64`, and answers `-> i64?` (condition 4).

  Accepted illustration and deliberate rejections, complete module; core's
  [OPS-3](https://github.com/hhenson/hgl_core/blob/main/spec/scalar-operators.md#contract)
  declares `CmpResult` and its members,
  [OPS-14](https://github.com/hhenson/hgl_core/blob/main/spec/scalar-operators.md#contract)
  the candidates of `compare_` for a struct and for a list, and
  [COLL-1](https://github.com/hhenson/hgl_core/blob/main/spec/collection-operations.md#rules)
  `len`. Conformance planned:

  ```hgl
  module examples.requirement_atomic

  struct Tree {
      value: i64
      children: atomic<list<Tree>> = []
  }

  struct Folder {
      size: i64
      folders: dict<str, atomic<Folder>> = {:}
  }

  operator span<T>(value: T) -> i64

  impl const fn span(value: i64) -> i64 => 1

  impl const fn span<T>(value: list<T>) -> i64 => len(value)

  impl const fn span(value: dict<str, Folder>) -> i64 => len(value)

  const fn spans<S>(value: S) -> i64
      requires each T in field_types(S) { span(T) -> i64 }
  {
      var sum = 0
      for name, field in value { sum += span(field) }
      return sum
  }

  operator moved<T>(change: T) -> i64

  impl const fn moved(change: delta<list<i64>?>) -> i64 => 1

  const fn moves<T>(change: T) -> i64 requires moved(T) -> i64 => moved(change)

  const fn plain_delta(change: delta<list<i64>?>) -> i64 => moves(change)

  const fn atomic_delta(change: delta<atomic<list<i64>?>>) -> i64 {
      # expect-error(constraint, "requires.unmet")
      return moves(change)
  }

  operator reach<T>(value: T) -> i64

  impl const fn reach(value: i64) -> i64 => 1

  impl fn reach<T>(value: list<T>) -> i64 {
      when { return len(value) }
  }

  const fn reaches<S>(value: S) -> i64
      requires each T in field_types(S) { reach(T) -> i64 }
  {
      var sum = 0
      for name, field in value { sum += reach(field) }
      return sum
  }

  fn reached<T>(value: T) -> i64 requires reach(T) -> i64 => reach(value)

  fn by_entry(items: list<i64>) -> i64 => reached(items)

  fn as_one(items: atomic<list<i64>>) -> i64 {
      # expect-error(constraint, "requires.unmet")
      return reached(items)
  }

  test payload {
      let low = Tree(value: 0, children: [Tree(value: 1)])
      let high = Tree(value: 0, children: [Tree(value: 2)])
      assert (low <=> high) == CmpResult.less
      assert (low <=> low) == CmpResult.equivalent
      assert spans(low) == 2
      assert spans(Folder(size: 3, folders: {"a": Folder(size: 1)})) == 2
      assert eval by_entry(items: [[1, 2]]) == [2]
  }

  test temporal_alone {
      # expect-error(constraint, "requires.unmet")
      assert reaches(Tree(value: 0)) == 1
  }
  ```

  Core's candidate for a struct asks `compare_` of each field's type. For
  `children` that is `atomic<list<Tree>>`, which core's candidate for a
  list takes as a `list<Tree>` (condition 5). That one asks `compare_` of
  a `Tree`, the repeat, which holds (GEN-10g). `span` has a value
  candidate for a list, so `spans(low)` is accepted, and one for a
  `dict<str, Folder>`, which answers for the `dict<str, atomic<Folder>>` of
  `folders` (condition 5). `moved` has one for a `delta<list<i64>?>`, which
  answers for that type in `plain_delta` and not for the
  `delta<atomic<list<i64>?>>` of `atomic_delta`: `moves(change)` rejects
  there. The one candidate of
  `reach` for a list is temporal, and `reaches` is a value function: its
  requirement does not hold of `children`, and `reaches(Tree(value: 0))`
  rejects. `reached` is a graph, so that candidate is tested for it
  (GEN-16b, condition 1). It answers for the `list<i64>` of `by_entry`,
  and not for the `atomic<list<i64>>` of `as_one`, which it does not take
  as the list: `reached(items)` rejects there (condition 6).

  GEN-16d. **A requirement that comes back to itself.** A candidate's
  own `requires` may hold a requirement, so testing one can lead round
  to a candidate already under test. With no negation on the way, and
  but for a repeat through `field_types`, which holds as GEN-10 says,
  that candidate is left out: no candidate answers its own requirement.

  1. Testing a requirement tests the `requires` of the candidates it is
     tested against, and so may come to a repeat: a candidate whose
     `requires` it is already testing, for a call or for a requirement,
     with the same types and the same options.
  2. A candidate left out before its [conditions](#terms) are checked is
     no repeat, as one is that does not give the result asked for
     (GEN-5).
  3. A repeat with no negation on the way, other than one through
     `field_types` (GEN-16f), does not hold: the candidate is left out
     there, so a candidate does not answer its own requirement, and a
     call that then has no candidate rejects (`operator.no_candidate`).
  4. The report of a call or a requirement that rejects for a candidate
     so left out names that candidate and the requirement that came back
     to it.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.requirement_repeat

  struct P {
      x: i64
  }

  operator same<T>(l: T, r: T) -> bool
  operator differ<T>(l: T, r: T) -> bool

  impl const fn same<T>(l: T, r: T) -> bool requires differ(T, T) -> bool => !differ(l, r)
  impl const fn differ<T>(l: T, r: T) -> bool requires same(T, T) -> bool => !same(l, r)
  impl const fn same(l: i64, r: i64) -> bool => l == r

  operator pick<T>(value: T) -> str

  impl const fn pick<T>(value: T) -> str requires same(T, T) -> bool => "same"
  impl const fn pick<T>(value: T) -> str requires !same(T, T) => "none"

  const fn has_same<T>(value: T) -> bool requires same(T, T) -> bool => true

  operator tag<T, R>(value: T) -> R

  impl const fn tag(value: i64) -> str requires !(tag(i64) -> bool) => "ok"

  const fn demo() -> str => tag(1)

  test repeat {
      assert differ(1, 2)
      assert pick(1) == "same"
      assert pick(P(x: 1)) == "none"
      assert demo() == "ok"
  }

  test own_requirement {
      # expect-error(operator, "operator.no_candidate")
      assert same(P(x: 1), P(x: 1))
  }

  test left_out {
      # expect-error(constraint, "requires.unmet")
      assert has_same(P(x: 1))
  }
  ```

  `same` is declared for an `i64`, so `differ(1, 2)` follows from it,
  and `pick(1)` is `"same"`. For `P` neither is declared: `same(P, P)`
  asks `differ(P, P)`, whose candidate asks `same(P, P)`, the candidate
  being tested, which is left out. Neither holds (condition 3), so
  `same(P(x: 1), P(x: 1))` and `has_same(P(x: 1))` reject, and
  `pick(P(x: 1))` is `"none"`. In `demo` the call asks a `str` of `tag`.
  Its requirement asks a `bool`, which the candidate does not give: it
  is left out there, and is no repeat (condition 2).

  GEN-16e. **A repeat under a negation.** Where a `!` stands between a
  candidate's `requires` and the repeat, leaving the candidate out would
  make the answer turn on where the test began. The program rejects where
  the answer needs the repeat.

  1. Where a test comes to a repeat with a negation on the way, a `!`
     that any requirement stands under from that candidate's `requires`
     to the repeat, however many there are, and the answer of the test
     needs that repeat (GEN-15b), the program rejects, at the
     call or the requirement that began the whole test, not at one
     tested on the way. GEN-24 proposes the diagnostic code.
  2. Two requirements that each negate the other have no one answer:
     which held would turn on which was tested first.

  Accepted illustration, complete module:

  ```hgl
  module examples.requirement_negation

  operator first<T>(value: T) -> str
  operator second<T>(value: T) -> str

  impl const fn first<T>(value: T) -> str requires !second(T) => "first"
  impl const fn second<T>(value: T) -> str requires !first(T) => "second"
  ```

  The declarations reject nothing: a `requires` is tested where a call
  or a requirement asks. Deliberate rejections, bounded fragment, each
  at the call written (GEN-24, proposed: `requires.cycle`): `first(1)`,
  whose candidate asks `!second(i64)`, whose candidate asks
  `!first(i64)`, the candidate the call is testing; and `second(1)`, the
  same from the other side. A requirement begins a test too. With
  `const fn shown<T>(value: T) -> str requires first(T) -> str => first(value)`
  beside them, the call `shown(1)` has the `requires` of `shown`
  tested, and its requirement `first(T) -> str` begins the test that
  comes to the repeat. The rejection is at that requirement, in the
  declaration of `shown`, and not at the call `shown(1)`. Were the
  repeat to hold, `!first(i64)` would be false, `second` would take no
  `i64`, and `first(1)` would be admitted, where a test begun at
  `second(1)` would admit that and not `first(1)`. In GEN-16d's `pick`, the `!` stands before the candidate
  of `same`, not between its `requires` and the repeat, so nothing
  rejects.

  GEN-16f. **Where a requirement holds only with the candidate left
  out.** Take a candidate that GEN-16d has left out. In one case that
  is refused: a requirement tested on the way holds with the candidate
  left out, and would not hold with it counted. The program then
  rejects, where the answer needs that requirement.

  1. What a repeat through `field_types` with no negation on the way
     gives, GEN-10 says.
  2. Of any other repeat with no negation on the way: where a
     requirement tested on the way to it holds with the candidate left
     out and does not hold with it counted, and the answer of the test
     needs that requirement (GEN-15b), the program rejects, at the
     call or the requirement that began the whole test, as GEN-10 says
     of a repeat through `field_types`. GEN-24 proposes the diagnostic
     code.

  Accepted illustration, complete module:

  ```hgl
  module examples.requirement_counted

  struct R {
      x: i64
  }

  operator a<A, B>(x: A, y: B) -> str
  operator b<A, B>(x: A, y: B) -> str

  impl const fn a<B>(x: R, y: B) -> str => "a1"
  impl const fn a<A>(x: A, y: R) -> str requires b(i64, i64) -> str => "a2"

  impl const fn b<B>(x: i64, y: B) -> str => "b1"
  impl const fn b<A>(x: A, y: i64) -> str requires a(R, R) -> str => "b2"

  test one_candidate {
      assert a(R(x: 1), 2) == "a1"
      assert b(1, "x") == "b1"
  }
  ```

  Each call of the test fits one candidate, and tests no requirement.
  Deliberate rejections, bounded fragment, each at the call written
  (GEN-24, proposed: `requires.cycle`):
  `a(R(x: 1), R(x: 2))`, where `a2` asks `b(i64, i64)`, `b2` asks
  `a(R, R)` and comes back to `a2`. Left out, `a1` alone takes
  `a(R, R)` and it holds; counted, `a2` ties with `a1` and it does not.
  `b(1, 2)` rejects the same way from the other side.

  GEN-16g. **A modifier before a type.** A requirement may ask that the
  candidate takes an argument as a place, `var`, or as a constant,
  `const`. With no modifier it asks nothing of the mark.

  1. An argument of a requirement may state a modifier, `var` or
     `const`, before its type: the requirement then holds only where the
     candidate selected marks that parameter so. One that states none
     holds whatever the candidate marks.
  2. `requires iadd_(var T, T)` holds where the candidate for two T
     takes its first as a place, and `requires !bump(var T)` where no
     candidate for a T does.
  3. A body is still checked against the candidate its instance selects
     (GEN-7, I2): where that one marks a parameter `var`, the argument
     given is a place (FN-15).
  4. That a modifier stands nowhere else is proposed by GEN-25.

  Accepted declaration fragments:

  ```hgl
  operator bump<T>(var value: T, by: T)             # every candidate marks `value`
  impl const fn bump(var value: i64, by: i64) { value = value + by }

  const fn twice<T>(var total: T, by: T)
      requires bump(var T, T) {
      bump(total, by)
      bump(total, by)
  }
  ```

  `twice` requires a candidate of `bump` that takes its first argument
  as a place, and gives it `total`, its own `var` parameter. Deliberate
  rejection, bounded fragment: `impl const fn bump(value: f64, by: f64)`,
  which leaves out the `var` its operator states (GEN-6; GEN-23,
  proposed: `impl.parameter`).

  GEN-16h. **Options.** A requirement may name [options](#terms) of its
  operator, in braces before its types. It then asks for a candidate
  that takes the types with those options.

  1. An option is written as in a call's braces (EXPR-10),
     `add_{invalid: .identity}(T, T) -> T`, and never among the types.
     One named twice rejects (`argument.duplicate`).
  2. An option that the operator's candidates declare as a generic value
     parameter (GEN-6e) is given a constant, which may name a generic
     value parameter of the declaration: `paced{mode: M}(T) -> T`. Any
     other is given a type, as the arguments are, and that type is taken
     as theirs are (GEN-16c): `eq_{abs: f64}(T, T) -> bool`. A type
     where a constant stands, or a constant where a type stands, rejects
     at it (`requirement.operand`).
  3. A candidate answers the requirement as it admits a call that gives
     those options (GEN-6f): one that does not declare an option named
     is no candidate. An option not named is what the types and the result
     of the requirement resolve, as a call's arguments and place do
     (GEN-2b). Where they do not, it takes the candidate's default, and
     where it has none, the candidate answers only if its `requires` binds
     the option (GEN-6f, condition 3).
  4. An option that no candidate of the operator declares, whichever
     kind the candidate is, rejects where it is written
     (`argument.unknown`).
  5. A type may have an operation with an option and lack it without, or
     the reverse. So `add_(T, T) -> T` and
     `add_{invalid: .identity}(T, T) -> T` are two requirements, and
     neither says that the other holds.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.requirement_option

  enum Mode { fast, slow }

  operator paced<T>(value: T) -> T

  impl const fn paced<const mode: Mode>(value: i64) -> i64 requires mode == .fast => value + 1

  impl const fn paced<const mode: Mode>(value: i64) -> i64 requires mode == .slow => value + 2

  const fn quick<T>(value: T) -> T
      requires paced{mode: .fast}(T) -> T => paced{mode: .fast}(value)

  const fn chosen<T, const M: Mode>(value: T) -> T
      requires paced{mode: M}(T) -> T => paced{mode: M}(value)

  fn total<T>(a: T, b: T) -> T
      requires add_{invalid: .identity}(T, T) -> T => a +{invalid: .identity} b

  fn whole_total(a: i64, b: i64) -> i64 => total(a, b)

  const fn computed_total<T>(a: T, b: T) -> T
      requires add_{invalid: .identity}(T, T) -> T => a +{invalid: .identity} b

  # expect-error(name, "argument.unknown")
  const fn misspelt<T>(value: T) -> T requires paced{mood: .fast}(T) -> T => value

  # expect-error(constraint, "requirement.operand")
  const fn kind_given<T>(value: T) -> T requires paced{mode: Mode}(T) -> T => value

  test options {
      assert quick(1) == 2
      assert chosen(1, M: .slow) == 3
      assert eval whole_total(a: [1, _], b: [_, 2]) == [1, 3]
  }

  test option_not_met {
      # expect-error(constraint, "requires.unmet")
      assert quick("a") == "a"
  }

  test nodes_alone {
      # expect-error(constraint, "requires.unmet")
      assert computed_total(1, 2) == 3
  }
  ```

  `mode` is a generic value parameter, so it is given a constant, `.fast`
  or `M`. Core's candidates of the `+` that `total` asks for are
  temporal. `total` is a graph, and its requirement holds of an `i64`.
  `computed_total` is a value function: it is accepted where it is
  declared, and its requirement does not hold of an `i64` (GEN-16b,
  condition 4). Conformance planned.

  GEN-16i. **A `requires` that does not match its body.** A `requires` states
  what the body itself uses, and all of it. One that differs from its body in
  a way of the table below is accepted, and the compiler warns of it, as
  conditions 2 to 6 say.

  Accepted illustration, complete module:

  ```hgl
  module examples.requirement_not_used

  const fn total<T>(a: T, b: T) -> T requires add_(T, T) -> T => a + b

  const fn twice<T>(a: T) -> T => total(a, a)

  # the warning `requires.unused`, at `add_(T, T) -> T`
  const fn repeated<T>(a: T) -> T requires add_(T, T) -> T => total(a, a)

  test used {
      assert twice(2) == 4
      assert repeated(2) == 4
  }
  ```

  `total` uses `+`, and states it. `twice` uses no operator, and states none.
  `repeated` states what `total` uses, and is warned of.

  | The `requires` | The warning | Condition |
  | --- | --- | --- |
  | Leaves out an option | `requires.incomplete` | 2 |
  | Asks for an operator the body does not use | `requires.unused` | 3 |
  | Lists a type or a value which a function called, or a struct or native type applied, there does not take for what it requires of an operator | `requires.excluded` | 6 |

  1. **What the body is.** The body is the text of the declaration, the
     anonymous functions written in it included. What a function that it calls
     uses, or the candidate of an operator that it uses, is no use of the
     body's: that function or candidate states it, and may come to use
     something else (GEN-7c).
  2. **An option left out.** A use that a requirement states (GEN-7b), where
     none that states it names the same options, each with the same type or
     constant, is a warning (`requires.incomplete`), at the use. The report
     gives the requirement to write. There is no warning:
     - Where something else in the `requires` makes the use known with its
       options, as a membership may
     - In a branch that a test of a type selects, where a use needs no
       requirement (GEN-7j, condition 2)
  3. **An operator not used.** A requirement that states no use in the body is
     a warning (`requires.unused`), at the requirement.
     - So is one that names the options of no use that it states, where
       another requirement names those of each.
     - One under a `!`, beside an `||` or in an `any` has no such warning.
     - One in an `each` states a use for each type that the `each` ranges
       over.
     - Where the body needs the requirement for a candidate of another
       operator that it calls (GEN-7b, condition 6), the report gives the
       requirement to write in its place, the one that states that call.
  4. **One report.** A requirement whose only fault is its options is reported
     once: at the use, or, where another requirement names the options of each
     use it states, at the requirement. Where the body has the use both with
     the option and without, and the `requires` states both, neither is
     reported.
  5. **A candidate, and no body.**
     - A candidate has no `requires.unused`: its `requires` says which calls
       select it (GEN-5, A6), whether its body uses the operator or not. It
       has `requires.incomplete` and `requires.excluded` as a function has.
     - A declaration with no HGL body (GEN-16b, condition 2) has none of the
       three.
  6. **A type or a value that every call rejects.** One that a membership
     lists, and that every call rejects for what a called function, or an
     applied struct or native type (NATIVE-8), requires of an operator,
     is a warning (`requires.excluded`), at that type or value.
     - **What is asked.** The caller states nothing of what those ask, so the
       compiler builds it from their `requires` (GEN-7r): it takes each
       conjunct that I13 judges in the body (and in the body of each function
       called there, at any depth within the bound of GEN-13) and each
       conjunct that GEN-7r, condition 3, judges for a struct or a native
       type applied in the declaration's signature (or in the signature of a
       function called there).
     - **The report** names the function, the struct or the native type
       that states the conjunct, and the requirement.

     The warning is given where all of these hold:
     - The membership is of a parameter, `T in {i64, bool}` or
       `M in {.fast, .slow}`, and is one that `&&` joins or the whole
       `requires`.
     - What is listed names no generic parameter, as `list<U>` does, and the
       rest of the `requires` does not rule it out (GEN-3b, condition 5).
     - The conjunct, with what the calls and applications give, names no
       generic parameter but the one listed, and no type that only an
       instance gives (GEN-7g), and it does not hold of what is listed.
     - No call or type application on the way is in a pass or a branch of
       GEN-7j, which an instance may not compose.
  7. **To silence one.** `@suppress_warning("requires.unused")` before a
     function acknowledges the warning (ERR-10), as for one that only tests a
     type.

  Accepted illustration, complete module:

  ```hgl
  module examples.requirement_matches_body

  const fn total<T>(a: T, b: T) -> T requires add_(T, T) -> T => a + b

  const fn twice<T>(a: T, b: T) -> T => total(a, b)

  # the warning `requires.incomplete`, at the `==`: write `requires eq_{abs: f64}(T, T) -> bool`
  const fn near<T>(a: T, b: T) -> bool requires eq_(T, T) -> bool => a =={abs: 0.1} b

  # the warning `requires.unused`, at `eq_(T, T) -> bool`
  const fn near_plain<T>(a: T, b: T) -> bool
      requires eq_(T, T) -> bool && eq_{abs: f64}(T, T) -> bool => a =={abs: 0.1} b

  const fn near_or_exact<T>(a: T, b: T) -> bool
      requires eq_(T, T) -> bool && eq_{abs: f64}(T, T) -> bool => a == b || a =={abs: 0.1} b

  const fn listed<T>(a: T, b: T) -> bool requires T in {i64, f64} => a =={abs: 0.1} b

  # the warning `requires.excluded`, at the `bool`
  const fn either<T>(a: T) -> T requires T in {i64, bool} => twice(a, a)

  native type Sum<T> requires add_(T, T) -> T

  # the warning `requires.excluded`, at the `bool`
  const fn held_sum<T>(a: T) -> T requires T in {i64, bool} {
      let s: Sum<T>? = null
      return a
  }

  # the warning `requires.excluded`, at the `bool`
  const fn empty_sum<T>(a: T) -> Sum<T>? requires T in {i64, bool} => null

  const fn held_sum_n<T, const N: i64>(a: T) -> T requires T in {i64, bool} {
      for i in 0..<N {
          let s: Sum<T>? = null
      }
      return a
  }

  @suppress_warning("requires.unused")
  const fn has_sum<T>(value: T) -> bool requires add_(T, T) -> T => true

  operator summed<T>(a: T, b: T) -> T

  impl const fn summed<T>(a: T, b: T) -> T requires add_(T, T) -> T => total(a, b)

  test matched {
      assert twice(1, 2) == 3
      assert near(1.0, 1.05)
      assert near_plain(1.0, 1.05)
      assert near_or_exact(1.0, 1.05)
      assert listed(1.0, 1.05)
      assert either(2) == 4
      assert held_sum(2) == 2
      assert empty_sum(2) == null
      assert held_sum_n<bool, 0>(true)
      assert has_sum(1)
      assert summed(1, 2) == 3
  }
  ```

  - **Warned of.** The `requires` of `near` leaves out `abs`. In `near_plain`
    the plain `eq_(T, T) -> bool` names the options of no use it states, while
    `eq_{abs: f64}(T, T) -> bool` names those of the `==`. `either`
    lists a `bool` and calls `twice`, which calls `total`, and a `bool` has no
    `+`: `either(2)` gives 4, and the compiler warns of the `bool`, the report
    naming `total` and `add_(T, T) -> T`. `held_sum` lists a `bool` and
    applies `Sum<T>`, which asks for `+`: `held_sum(2)` gives 2, and the
    compiler warns of the `bool`, the report naming `Sum` and
    `add_(T, T) -> T`. `empty_sum` applies `Sum<T>` in its signature alone
    (GEN-7r, condition 3), and warns of the `bool` the same way.
  - **Not warned of.** In `near_or_exact` the body uses both, in `listed` the
    membership makes the `==` known with its option, `held_sum_n` puts
    `Sum<T>` inside a `for` pass of GEN-7j so `held_sum_n<bool, 0>(true)`
    composes no pass and succeeds, and `summed` is a candidate.

  Deliberate rejections, bounded fragments of the module
  `examples.requirement_matches_body` ([GEN-16i](#rules)): `either(true)`,
  `held_sum(true)`, `empty_sum(true)` and `held_sum_n<bool, 1>(true)` each
  reject at that call (`requires.unmet`, GEN-7r). Conformance planned.

  Codes, each with its primary location:

  - `requirement.operand`: the argument, or what the option is given.
  - `argument.unknown`: an option that no candidate of the operator declares;
    its name.
  - `argument.duplicate`: an option given twice; the later name.

- **GEN-17.** A declaration that takes a function can read that
  function's parameters as a named pack, so that one declaration serves
  functions of any parameters. It reads their names and types where the
  program is compiled.

  Accepted illustration, complete module:

  ```hgl
  module examples.function_pack

  const fn scaled(price: f64, factor: f64) -> f64 => price * factor

  const fn labelled(key: str, price: f64) -> str => key

  const fn applied<R, ...Ps, ...As>(f: const fn(...{Ps}) -> R, args: ...{As for f}) -> R
      requires each arg in arg_keys(As) { As[arg] == Ps[arg] } => f(...args)

  const fn order<R, ...Ps>(f: const fn(...{Ps}) -> R) -> str {
      var out = ""
      for arg in arg_keys(Ps) { out += arg + " " }
      return out
  }

  const fn rest<R, ...Ps>(f: const fn(key: str, ...{Ps}) -> R) -> str {
      var out = ""
      for arg in arg_keys(Ps) { out += arg + " " }
      return out
  }

  test function_pack {
      assert applied(scaled, 2.0, factor: 3.0) == 6.0
      assert applied(labelled, "a", 1.0) == "a"
      assert order(scaled) == "price factor "
      assert rest(labelled) == "price "
  }
  ```

  `Ps` is a type pack among the [generic parameters](#terms). Given
  `scaled` it is `price: f64` and `factor: f64`, in that order, and
  given `labelled` it is `key: str` and `price: f64`: `applied` serves
  both. It takes the arguments of a call of `f` in a [pack](#terms)
  declared for `f` (FN-8), asks each to be of its parameter's type
  (GEN-17b), and gives them on (FN-19). In `rest` the function type
  writes `key` itself, so `Ps` is the one parameter left, `price`.

  1. In a function type (FN-17) a named pack stands for the parameters
     the fixed ones leave: `f: fn(...{Ps}) -> R` binds `Ps` to the
     parameters of the function given, each under its own name with its
     type, in the order declared.
  2. A pack is read by its keys where the program is compiled. GEN-17a
     says what a key is, GEN-17b how the keys and the types under them
     are read, and GEN-17c how a pack is asked whether it has a key.
  3. Nothing of a function is read but its parameters' names and types,
     its result type, and the laws it declares (GEN-18), and nothing is
     read while the program runs.
  4. Where an ordinary named pack of the declaration is written of the
     same type pack, `f: const fn(...{Ks}) -> R, kwargs: ...{Ks}`, `Ks` is
     what condition 1 makes it, and
     [FN-8e](functions-and-phases.md#rules) says what a call gives the
     pack.

  GEN-17a. **A pack's keys.** Each entry of a pack is read by its key:
  its name, or its position where it has no name.

  1. An entry's key is its name, a constant `str`, or, for an entry
     that has no name, its position, a constant `i64`.
  2. The entries a function's own positional pack takes are at the
     positions `0`, `1`, and on, each of that pack's element type.
  3. Those its own named pack takes are under the names the call gives
     them (FN-8).
  4. A key is compared with a constant `str` or `i64` by `==` and `!=`,
     and one of the other kind is not equal to it.
  5. In a pack declared by position, `xs: ...T` or `xs: ...Ts`, or a
     slice of one (FN-19d), a
     position in brackets that is below zero counts from the end: of two
     entries, `xs[-1]` is the one whose key is 1. The number is no key:
     no entry has it, and `arg_keys` gives none below zero. In any
     other pack, one declared with braces, `args: ...{As for f}`, or one
     that a loop makes (FN-19a), a key is taken as written, whatever the
     pack holds, and `args[-1]` rejects (`pack.name`).

  Accepted illustration, complete module:

  ```hgl
  module examples.function_pack_keys

  const fn total(scale: f64, values: ...f64) -> f64 => scale

  const fn tagged<...Fields>(named: ...{Fields}) -> i64 => 2

  const fn kinds<R, ...Ps, ...As>(f: const fn(...{Ps}) -> R, args: ...{As for f}) -> str {
      var out = ""
      for arg in arg_keys(Ps) {
          if arg == "scale" { out += "s" }
          else if arg == 0 { out += "0" }
          else if arg != 1 { out += "+" }
          else { out += "1" }
      }
      return out
  }

  const fn labelled_by<R, ...Ps, ...As>(f: const fn(...{Ps}) -> R, args: ...{As for f}) -> bool
      requires any arg in arg_keys(Ps) { arg == "label" } => true

  test function_pack_keys {
      assert kinds(total, 2.0, 3.0, 4.0, 5.0) == "s01+"
      assert kinds(total, 2.0) == "s"
      assert labelled_by(tagged, label: "a")
  }
  ```

  In the first call `total`'s own pack takes `3.0`, `4.0` and `5.0`, so
  `Ps` has `scale` under its name and three entries of `f64` at the
  keys 0, 1 and 2. A position is not equal to `"scale"`, a key of the
  other kind, so those three [passes](#terms) go on to the comparisons
  with 0 and 1. In the second call the pack takes nothing and `Ps` has
  the one key. `tagged`'s own named pack takes `label: "a"` under the
  name the call gives, which the `any` finds (GEN-10).

  GEN-17b. **The keys and the types under them.** `arg_keys(Ps)` is a
  pack's keys and `Ps[arg]` the type under one. With them a declaration
  says what each argument is to be, and writes a type from a
  parameter's.

  1. `arg_keys(Ps)` is the keys, in order.
  2. `Ps[arg]` is the type under one of them.
  3. `Ps[arg]` is a type wherever one is written (`pack_member`),
     `dict<K, Ps[arg]>` among them.
  4. Both are read in a `requires` (GEN-3),
     `each arg in arg_keys(As) { As[arg] == Ps[arg] }`, and in a body
     where a `for` is unrolled (CTRL-15), `for arg in arg_keys(Ps)`.
  5. A key the pack has not rejects (`pack.name`).

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.function_pack_members

  const fn scaled(price: f64, factor: f64 = 2.0) -> f64 => price * factor

  const fn fits<R, ...Ps, ...As>(f: const fn(...{Ps}) -> R, args: ...{As for f}) -> bool
      requires each arg in arg_keys(As) { As[arg] == Ps[arg] } => true

  const fn every<R, ...Ps, ...As>(f: const fn(...{Ps}) -> R, args: ...{As for f}) -> bool
      requires each arg in arg_keys(Ps) { As[arg] == Ps[arg] } => true

  const fn slots<R, ...Ps>(f: const fn(...{Ps}) -> R) -> i64 {
      var n = 0
      for arg in arg_keys(Ps) {
          let seen: dict<str, Ps[arg]> = {:}
          if seen == ({:}) { n += 1 }
      }
      return n
  }

  const fn text() -> bool {
      # expect-error(constraint, "requires.unmet")
      return fits(scaled, "a")
  }

  const fn short() -> bool {
      # expect-error(type, "pack.name")
      return every(scaled, 1.0)
  }

  test function_pack_members {
      assert fits(scaled, 1.0)
      assert every(scaled, 1.0, 3.0)
      assert slots(scaled) == 2
  }
  ```

  `fits(scaled, 1.0)` holds: `As` has the one key `price`, and the type
  under it is `f64` in `As` and in `Ps`. Given `"a"` the `requires`
  does not hold, and the call rejects (`requires.unmet`, GEN-3).
  `every` reads the keys of `Ps` instead. The call that leaves `factor`
  to its default has no such key in `As` (FN-8), so `As[arg]` rejects
  for that key (condition 5). `slots` writes a dictionary type from
  each parameter's type, in a pass for each key.

  GEN-17c. **Whether a pack has a key.** `arg in arg_keys(As)` asks
  whether a pack has a key, so that a body treats a parameter the call
  left out apart from one it gave.

  1. `arg in arg_keys(As)` yields a compile-time `bool`. It is `true`
     if the key is present and `false` if it is absent.
  2. The expression has comparison precedence. A function can return it
     directly, and a `let` can bind it. In conditions, CTRL-16 governs
     branch checking in `if` and GEN-3 governs `requires`.
  3. The left operand must be a bound name denoting a constant `str`
     or `i64` key (GEN-17a). The name in `arg_keys` must denote a pack
     whose keys are known for that instance.
  4. Membership bypasses `in_` (EXPR-21).

  Accepted illustration, complete module:

  ```hgl
  module examples.function_pack_has_key

  const fn scaled(price: f64, factor: f64 = 2.0) -> f64 => price * factor

  const fn given<R, ...Ps, ...As>(f: const fn(...{Ps}) -> R, args: ...{As for f}) -> str {
      var out = ""
      for arg in arg_keys(Ps) {
          if arg in arg_keys(As) && arg != "price" { out += "g" } else { out += "-" }
      }
      return out
  }

  const fn takes<R, ...Ps, const key: str = "key">(f: const fn(...{Ps}) -> R) -> bool {
      if key in arg_keys(Ps) { return true } else { return false }
  }

  const fn has_position<...Ps, const key: i64>(items: ...Ps) -> bool {
      return key in arg_keys(Ps)
  }

  const fn binds_key<R, ...Ps, const key: str = "key">(f: const fn(...{Ps}) -> R) -> bool {
      let present = key in arg_keys(Ps)
      return present
  }

  test function_pack_has_key {
      assert given(scaled, 1.0) == "--"
      assert given(scaled, 1.0, 3.0) == "-g"
      assert takes{key: "factor"}(scaled)
      assert !takes(scaled)
      assert has_position{key: 1}(3, 4)
      assert !has_position{key: 1}(3)
      assert binds_key{key: "factor"}(scaled)
      assert !binds_key(scaled)
  }
  ```

  In `given` the condition is `(arg in arg_keys(As)) && (arg != "price")`,
  the test standing where a comparison stands. The first call leaves
  `factor` to its default, so `As` has no such key and the pass for
  `factor` takes the `else`. The second gives it. In `takes` the left
  is a generic value parameter that is a key: `scaled` has a parameter
  `factor`, and none named `key`. Each `if` takes its branch where the
  program is compiled (CTRL-16). `has_position` returns `true` with two
  items and `false` with one because position `1` is the second entry.
  In `binds_key`, `present` has type `bool` and is `true` for `factor`
  and `false` for `key`.

  Codes, each with its primary location:

  - `pack.name`: a key that the pack has not, or, in a pack declared by
    position, a position outside it, counted from either end (FN-19); the key,
    or, where the call's entries decide it, the call that GEN-7p names.

- **GEN-18.** Some code is right only for a function that keeps a
  law: regrouping the calls of an associative one, or swapping the
  operands of a commutative one. `associative(f)` and `commutative(f)`
  let a declaration ask that of a function it is given.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.law_predicates

  operator plus<T>(a: T, b: T) -> T properties<i64> { associative, commutative }

  impl const fn plus(a: i64, b: i64) -> i64 => a + b

  impl const fn plus(a: f64, b: f64) -> f64 => a + b

  operator joined<T>(a: T, b: T) -> T properties<str> { associative }

  impl const fn joined(a: str, b: str) -> str => a + b

  const fn add(a: i64, b: i64) -> i64 => a + b

  const fn regrouped<T>(f: const fn(T, T) -> T, a: T, b: T, c: T) -> T
      requires associative(f) => f(a, f(b, c))

  const fn swapped<T>(f: const fn(T, T) -> T, a: T, b: T) -> T
      requires commutative(f) => f(b, a)

  operator paired<T>(f: const fn(T, T) -> T, a: T) -> T

  impl const fn paired<T>(f: const fn(T, T) -> T, a: T) -> T requires associative(f) => f(a, a)

  const fn plain() -> i64 {
      # expect-error(constraint, "requires.unmet")
      return regrouped(add, 1, 2, 3)
  }

  const fn anonymous() -> i64 {
      # expect-error(constraint, "requires.unmet")
      return regrouped(fn(a, b) => a + b, 1, 2, 3)
  }

  const fn real() -> f64 {
      # expect-error(constraint, "requires.unmet")
      return regrouped(plus, 1.0, 2.0, 3.0)
  }

  const fn text() -> str {
      # expect-error(constraint, "requires.unmet")
      return swapped(joined, "a", "b")
  }

  const fn unadmitted() -> i64 {
      # expect-error(operator, "operator.no_candidate")
      return paired(add, 1)
  }

  test law_predicates {
      assert regrouped(plus, 1, 2, 3) == 6
      assert swapped(plus, 1, 2) == 3
      assert regrouped(joined, "a", "b", "c") == "abc"
      assert paired(plus, 2) == 4
  }
  ```

  `plus` declares both laws for `i64`, so both predicates hold of it
  where its operands are `i64`. Where they are `f64` no clause names
  the type, and `associative(f)` does not hold, though `plus` has a
  [candidate](#terms) there. `joined` declares the one law for `str`:
  `associative(f)` holds of it and `commutative(f)` does not. `add`
  gives what `plus` gives, but it is no [operator](#terms) and declares
  no law, and neither does the anonymous function. Those four calls
  reject as a function's call does. `paired` is an operator whose one
  candidate asks the law, so `paired(add, 1)` rejects as an operator's
  call does (condition 4).

  1. `associative(f)` and `commutative(f)`, of a parameter that takes a
     function (FN-17), are [constraint predicates](#terms) (GEN-16).
  2. Each holds where the function given is an operator whose property
     clauses declare that law for the type its operands have in the
     function type (GEN-9).
  3. Each does not hold for any other function, an anonymous one
     included.
  4. A `requires` that does not hold for want of a law has the outcomes
     of GEN-3, condition 3. A function's call rejects
     (`requires.unmet`). A candidate whose `requires`, or whose
     operator's, does not hold is not [admitted](#terms) (GEN-5, A6),
     and an operator's call left with none rejects
     (`operator.no_candidate`).
  5. GEN-18a has a predicate as a default, and GEN-18b a predicate of a
     body's own parameter.

  GEN-18a. **A law as a default.** A declaration that has a way for
  either case takes the law as a generic value parameter whose default
  is the predicate. A call then says nothing of the law, or gives it
  itself.

  1. A predicate may be the default of a generic value parameter of
     type `bool`, `<const associative: bool = associative(f)>`.
  2. A call that does not give the parameter takes what the predicate
     says of the function it gives.
  3. One that gives it, `fold{associative: true}(...)`, takes what it
     gives.
  4. It is the one default that reads an argument (UNIT-8), which it
     can because the function is known where the call is compiled.

  Accepted illustration, complete module:

  ```hgl
  module examples.law_default

  operator plus<T>(a: T, b: T) -> T properties<i64> { associative }

  impl const fn plus(a: i64, b: i64) -> i64 => a + b

  const fn add(a: i64, b: i64) -> i64 => a + b

  operator fold<V, const associative: bool = associative(f)>(f: const fn(V, V) -> V, items: list<V>) -> str

  impl const fn fold<V, const associative: bool = associative(f)>(f: const fn(V, V) -> V, items: list<V>) -> str
      requires associative => "tree"

  impl const fn fold<V, const associative: bool = associative(f)>(f: const fn(V, V) -> V, items: list<V>) -> str
      requires !associative => "chain"

  test law_default {
      let xs: list<i64> = [1, 2, 3]
      assert fold(plus, xs) == "tree"
      assert fold(add, xs) == "chain"
      assert fold(fn(a, b) => a - b, xs) == "chain"
      assert fold{associative: true}(add, xs) == "tree"
  }
  ```

  `fold` has a candidate for the law holding and one for it not
  holding. The first three calls give no `associative`, so each takes
  what the predicate says: true of `plus`, false of `add` and of the
  anonymous function. The last gives it, and the candidate for the law
  is selected for `add`: the caller answers for the law.

  GEN-18b. **A law of the body's own parameter.** A body cannot know
  the law of a function it has not seen. Its declaration states the
  law, or takes it as a parameter of its own.

  1. Of a body's own parameter that takes a function, a predicate holds
     in that body only where the declaration's `requires` states it:
     the body knows nothing of the function given (FN-17) and is judged
     where it is declared (GEN-7, D2, D3).
  2. So a function that gives its parameter on to a call that requires
     a law states the law, `requires associative(f)`, and a call of it
     with a function that has not the law rejects at that call.
  3. One that states none and gives its parameter on to such a call
     rejects where it is declared.

     - A call of an operator rejects with `operator.no_candidate`
       (GEN-7, D2), also where the operator has a candidate for the law
       holding and one for it not holding: between them they take every
       function and neither takes every one.
     - A call of a function whose own `requires` states the law rejects
       with `requires.unmet` (GEN-7, D3).

  4. A function that takes either declares the law as its own generic
     value parameter, `<const associative: bool = associative(f)>`,
     with `requires associative in {true, false}`, and gives it on,
     `fold{associative: associative}(f, a, b)`: each
     [instance](#terms) then selects its own candidate (GEN-3; GEN-7,
     I1).
  5. A call that leaves a parameter whose default is a predicate to
     that default (GEN-18a), of a function the body's own parameter
     holds and of whose law the `requires` says nothing, rejects where
     it is declared: the default has no value there. An operator's call
     rejects with `operator.no_candidate`, also where a candidate takes
     every value of the parameter. A function's call rejects with
     `generic.unresolved`: it leaves that parameter of its callee
     unresolved (GEN-8). The body states the law or its absence
     (condition 2), gives the parameter in the call (GEN-18a,
     condition 3), or takes the law as its own parameter and gives it
     on (condition 4).

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.law_passed_on

  operator plus<T>(a: T, b: T) -> T properties<i64> { associative }

  impl const fn plus(a: i64, b: i64) -> i64 => a + b

  const fn add(a: i64, b: i64) -> i64 => a + b

  const fn regrouped<T>(f: const fn(T, T) -> T, a: T, b: T, c: T) -> T
      requires associative(f) => f(a, f(b, c))

  operator fold<V, const associative: bool = associative(f)>(f: const fn(V, V) -> V, items: list<V>) -> str

  impl const fn fold<V, const associative: bool = associative(f)>(f: const fn(V, V) -> V, items: list<V>) -> str
      requires associative => "tree"

  impl const fn fold<V, const associative: bool = associative(f)>(f: const fn(V, V) -> V, items: list<V>) -> str
      requires !associative => "chain"

  const fn stated<T>(f: const fn(T, T) -> T, a: T, b: T, c: T) -> T
      requires associative(f) => regrouped(f, a, b, c)

  const fn stated_fold<V>(f: const fn(V, V) -> V, items: list<V>) -> str
      requires associative(f) => fold(f, items)

  const fn chained_fold<V>(f: const fn(V, V) -> V, items: list<V>) -> str
      requires !associative(f) => fold(f, items)

  # expect-error(constraint, "requires.unmet")
  const fn bare<T>(f: const fn(T, T) -> T, a: T, b: T, c: T) -> T => regrouped(f, a, b, c)

  # expect-error(operator, "operator.no_candidate")
  const fn bare_fold<V>(f: const fn(V, V) -> V, items: list<V>) -> str => fold(f, items)

  const fn either<V, const associative: bool = associative(f)>(f: const fn(V, V) -> V, items: list<V>) -> str
      requires associative in {true, false} => fold{associative: associative}(f, items)

  operator red<T, const law: bool = associative(f)>(f: const fn(T, T) -> T, a: T) -> str

  impl const fn red<T, const law: bool = associative(f)>(f: const fn(T, T) -> T, a: T) -> str => "any"

  impl const fn red<const law: bool = associative(f)>(f: const fn(i64, i64) -> i64, a: i64) -> str
      requires law => "law"

  # expect-error(operator, "operator.no_candidate")
  const fn bare_red<T>(f: const fn(T, T) -> T, a: T) -> str => red(f, a)

  const fn stated_red<T>(f: const fn(T, T) -> T, a: T) -> str requires associative(f) => red(f, a)

  const fn told_red<T>(f: const fn(T, T) -> T, a: T) -> str => red{law: false}(f, a)

  const fn inner<V, const lawful: bool = associative(f)>(f: const fn(V, V) -> V, a: V) -> V => a

  # expect-error(type, "generic.unresolved")
  const fn bare_inner<V>(f: const fn(V, V) -> V, a: V) -> V => inner(f, a)

  const fn unlawful() -> i64 {
      # expect-error(constraint, "requires.unmet")
      return stated(add, 1, 2, 3)
  }

  test law_passed_on {
      let xs: list<i64> = [1, 2, 3]
      assert stated(plus, 1, 2, 3) == 6
      assert stated_fold(plus, xs) == "tree"
      assert either(plus, xs) == "tree"
      assert either(add, xs) == "chain"
      assert chained_fold(add, xs) == "chain"
      assert stated_red(plus, 1) == "law"
      assert told_red(plus, 1) == "any"
  }
  ```

  `stated` and `stated_fold` state the law, and `stated(add, 1, 2, 3)`
  rejects at that call. `bare` and `bare_fold` state none and reject
  where they are declared, `bare_fold` though `fold` has a candidate
  for each case. In `either` the instance for `plus` selects the
  candidate for the law, and the instance for `add` the other.
  `bare_red` leaves `law` to its default and states no law, so `law`
  has no value in that body: it rejects where it is declared, though
  the first candidate of `red` takes either value (condition 5).
  `stated_red` states the law, and `told_red` gives `law` itself.
  `chained_fold` states that `f` has not the law: the default is false
  in its body, and its call of `fold` selects the second candidate.
  `bare_inner` leaves `lawful` of the function `inner` to its default
  and states nothing, and rejects there too.

- **GEN-19.** Brackets and a dot read a part of a value or of a
  [connection](#terms). Such a read is a call of an identity, `getitem_` or
  `getattr_`, but for a child read in a hook, which is an endpoint, and the
  language's own forms (GEN-19c). This rule says which [candidate](#terms)
  each read calls, and how a program's own type takes the syntax.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.index_and_member_reads

  struct Quote {
      bid: f64
      ask: f64
  }

  const fn third(values: list<f64>) -> f64 => values[2]

  const fn spread(quote: Quote) -> f64 => quote.ask - quote.bid

  fn bid(quote: Quote) -> f64 => quote.bid

  const fn missing(quote: Quote) -> f64 {
      # expect-error(name, "member.unknown")
      return quote.mid
  }

  const fn past(pair: tuple<i64, str>) -> str {
      # expect-error(type, "tuple.index")
      return pair[2]
  }

  test index_and_member_reads {
      assert third([1.0, 2.0, 3.0]) == 3.0
      assert spread(Quote(bid: 1.0, ask: 3.0)) == 2.0
      assert eval bid(quote: [Quote(bid: 1.0, ask: 3.0)]) == [1.0]
  }
  ```

  `values[2]` is `getitem_(values, 2)` and `quote.ask` is
  `getattr_(quote, "ask")`: each calls core's candidate for an ordinary value.
  In `bid` the member is read of a connection, and selects its child.
  `quote.mid` names no field and `pair[2]` is past the tuple's end: each
  rejects as EXPR-7 has it (condition 5).

  1. Index and member syntax bind `getitem_` and `getattr_` wherever a value
     or a connection is read by an index or a member.
  2. `x[k]` is `getitem_(x, k)`.
  3. `x.name` is `getattr_(x, "name")`, the member's name given as a `str`
     constant.
  4. **The language's own types.** Core declares both identities and owns the
     candidates of the language's own types. TYPE-2, TYPE-24, EXPR-7 and ERR-6
     give the contract for those reads.
  5. **Another type.** A candidate declared for another type gives that type
     the syntax, selected as any candidate is (GEN-5): a read that none
     [admits](#terms) rejects (`operator.no_candidate`).
     - The language's own types keep the narrower codes of EXPR-7
       (`type.mismatch`, `member.unknown`, `tuple.index`).
     - So a member read of a language type that has no members, as `xs.length`
       of a list or `n.foo` of an `i64`, asks the program's candidates, a
       generic one among them, and rejects with `member.unknown` where none
       admits it. The written call with a constant name does the same
       (GEN-19b).
  6. **Types whose members are fixed.** No candidate a program declares, even
     a generic one, takes a member read of these types:

     | Type | Its members |
     | --- | --- |
     | A struct, an `error` | Only their fields |
     | Each of the six types with date or clock properties | Only the members TYPE-2 lists for it |
     | A `bytes` | Only `is_contiguous` (TYPE-24) |

     - The read binds Core's candidate (GEN-19a), including a written call
       (GEN-19b) and an atomic projection. A hook's child calls none
       (GEN-19c).
     - An unknown name rejects (`member.unknown`).
     - A candidate of `getattr_` declared outside core's mandatory module
       (UNIT-11) that writes one of these types as its first parameter's type
       would never be selected, and rejects where it is declared; GEN-37
       proposes the code.
     - Core's own candidates, which these reads bind (condition 4), are core's
       to declare and do not reject: the same declaration made in any other
       module does.
  7. **Types whose brackets are fixed.** A list, a tuple, a `str`, a `bytes`,
     a window and a dictionary have brackets of the language's own: an index,
     and of a dictionary a key, is all that they read of one (EXPR-7). No
     candidate a program declares takes an index read of one of these six
     types, whatever its key's type (GEN-19d).
  8. **Through a `T?` or a `result`.** These read the T (GEN-19e):
     - A dot on the `T?` or the `result` of a type in condition 6, a native
       type or a delta that is a type of its own (TYPE-16b)
     - Brackets or a call of `getitem_` on the `T?` or the `result` of a type
       in condition 7

     `.value` and `.error` of a `result` are its own (GEN-19c). Any other dot
     or brackets on a `T?` or a `result` select among the candidates
     (GEN-19g).
  9. The tables say which candidate each read calls (GEN-19a), and which reads
     are none (GEN-19c).
  10. A slice, `x[a:b:c]` (EXPR-35), is a call of core's operator `slice`
      (GEN-19f).

  | Of a read | Detail |
  | --- | --- |
  | The candidate it calls, by what is read and where | GEN-19a |
  | `getattr_` written with a name that is a constant | GEN-19b |
  | What calls neither: a write, a place given to a `var` parameter, a hook's child, and the language's own forms | GEN-19c |
  | Brackets of a type in condition 7, and a candidate declared for one | GEN-19d |
  | A member or an index read through a `T?` or a `result` | GEN-19e |
  | A slice, `x[a:b:c]`, and a candidate of `slice` | GEN-19f |
  | A member or an index read through the `T?` or the `result` of a type that takes the syntax from a candidate | GEN-19g |

  Accepted illustration of condition 5, a fragment; the parameter names are
  those core's declarations give. Conformance planned:

  ```hgl
  struct Track { points: list<f64> }

  impl const fn getitem_(container: Track, key: i64) -> f64 => container.points[key]

  const fn first(track: Track) -> f64 => track[0]         # the candidate above
  ```

  Accepted illustration and deliberate rejection of condition 6, a fragment,
  with the `Quote` of `examples.index_and_member_reads` ([GEN-19](#rules)).
  Conformance planned:

  ```hgl
  enum Side { buy, sell }

  impl const fn getattr_(value: Side, const name: str) -> bool => convert<str>(value) == name

  const fn bought(side: Side) -> bool => side.buy         # the candidate above

  impl const fn getattr_(value: Quote, const name: str) -> f64 => 0.0   # rejects where declared
  impl const fn getattr_(value: date, const name: str) -> i64 => 0      # rejects where declared
  ```

  - A value of `Side` has no member of its own, so `side.buy` selects the
    program's candidate; `Side.buy` is a qualified name, and calls none
    (GEN-19c).
  - `Quote` is a struct and a `date` has date properties (TYPE-2), and the
    candidate for each rejects where it is declared (GEN-37 proposes the
    code).
  - Whatever candidates are declared, a generic one among them, `quote.bid`
    and `getattr_(quote, "bid")` read the field, and `quote.mid` rejects
    (`member.unknown`).

  GEN-19a. **The candidate a read calls.** Which candidate a read calls
  turns on what is read, an ordinary value or a connection, and, of a
  connection, on whether the read selects a child or computes from the
  whole payload.

  1. The table says which candidate each read calls.

  | Read | Binding |
  | --- | --- |
  | Of an ordinary value, wherever value code runs: a value function, a hook, a test, a constant expression, or a value fixed where a graph is built (FN-3) | The [value candidate](#terms) |
  | An ordinary tuple's position; a field of an `error` | The value candidate, its index or name a constant |
  | Atomic projection of a connection, an element of a `str`, a `bytes` or a window among them (EXPR-7) | The [lifted](#terms) call of the value candidate (FN-6), its result of the type that EXPR-7 gives the read; of a window it is a list's (TYPE-11) |
  | A child of a structural connection by a key or an index that is itself a connection (GEN-21, TIME-10) | The [temporal candidate](#terms), the key its input, or the value candidate lifted (FN-6) where the type declares no temporal one |
  | Structural projection of a connection, in [composition](#terms) (EXPR-7) | The temporal candidate, or the value candidate lifted (FN-6) where the type declares no temporal one; core's selects the child connection and creates no node, but for an index of a list that grows which GEN-21 has followed as a connection is |

  Accepted illustration, complete module:

  ```hgl
  module examples.read_candidates

  struct Quote {
      bid: f64
      ask: f64
  }

  const TABLE: list<i64> = [1, 2, 3]

  const SECOND: i64 = TABLE[1]

  const fn label(pair: tuple<i64, str>) -> str => pair[1]

  fn scaled(price: f64, const weights: list<f64>) -> f64 => price * weights[0]

  fn bid(quote: Quote) -> f64 => quote.bid

  fn whole_bid(quote: atomic<Quote>) -> f64 => quote.bid

  fn price_of(prices: dict<str, f64>, symbol: str) -> f64 => prices[symbol]

  test read_candidates {
      assert SECOND == 2
      assert label((1, "a")) == "a"
      assert eval scaled{weights: [2.0, 3.0]}(price: [1.5]) == [3.0]
      assert eval bid(quote: [Quote(bid: 1.0, ask: 3.0)]) == [1.0]
      assert eval whole_bid(quote: [Quote(bid: 1.0, ask: 3.0)]) == [1.0]
      assert eval price_of(prices: [{"a": 2.0}], symbol: ["a"]) == [2.0]
  }
  ```

  `TABLE[1]`, in a constant expression, `pair[1]`, a tuple's position,
  and `weights[0]`, of a value fixed where the graph is built, read
  ordinary values. `bid` is a structural projection: it selects the
  child `bid` and makes no node. `whole_bid` reads the same member of an
  `atomic<Quote>`, which has no children: an atomic projection, the
  value candidate lifted. In `price_of` the key is itself a connection,
  and an input of the candidate.

  GEN-19b. **`getattr_` written with a constant name.** A loop over a
  struct's fields has each field's name as a constant, and reads the
  field by a written call. That call is the member read.

  1. `getattr_(x, name)` written with a name that is a constant
     (CTRL-15) is the read `x.name` and binds as that read does. One
     exception is of the type and of which fields a generic body may read:
     where `name` is the name of a loop over the fields of a value or over
     `field_names(R)`, or the name that a `name in field_names(R)` branch
     selects, the read has the type that reading that field of `x` gives
     for the struct itself (TYPE-9, EXPR-7), without widening from an
     `R has S` that gives `x.name` another (GEN-59, condition 6;
     TYPE-26e, condition 4). A name written directly without that test, as
     `getattr_(x, "price")` in a loop over the fields, is `x.price` there
     too (GEN-19, condition 3).
  2. Of a structural connection's field it is the structural
     projection.

  Accepted illustration, a fragment, with `Quote` above. Conformance
  planned:

  ```hgl
  const fn total(quote: Quote) -> f64 {
      var sum = 0.0
      for name in quote { sum += getattr_(quote, name) }
      return sum
  }
  ```

  In the [pass](#terms) where `name` is `"bid"`, the call is the read
  `quote.bid`.

  GEN-19c. **What calls neither.** A write calls neither `getitem_` nor
  `getattr_`. Some reads call no candidate either: a hook's child,
  which is an endpoint, and the language's own forms.

  1. An assignment into a place, `row[0] = 1` or `point.x = 1`, calls
     neither: GEN-20 says what it binds.
  2. Nor does a place of the language's own types that holds an
     ordinary value, given to a `var` parameter (FN-15).
  3. A place that a program's candidate reads is read, as GEN-20 says,
     and so is a place in a connection, as GEN-21 says.
  4. An implied member, `.buy`, and a qualified name are no projection.
  5. A native type's properties are all the members it has (NATIVE-6),
     as a struct's fields are (GEN-19, condition 6). A name it does not
     declare rejects (`member.unknown`), by the dot or by the written
     call (GEN-19b), whatever candidates are declared, a generic one
     among them. A candidate of `getattr_` or of `setattr_` declared
     outside core's mandatory module that writes a native type as its
     first parameter's type would never be selected, and rejects where
     it is declared; GEN-37 proposes the code.
  6. A delta that is a type of its own (TYPE-16b) has its properties
     alone (TYPE-16c). A name it does not declare rejects
     (`member.unknown`), by the dot or by the written call (GEN-19b),
     whatever candidates are declared. GEN-51 proposes that a candidate
     declared for one rejects.
  7. The table says which reads are none.

  | Read | Binding |
  | --- | --- |
  | In a hook, a child of a type with children, `parts[i]` or `quote.bid`, a `ref` parameter's child among them (ERR-14, TIME-9, FN-16) | No call: it is an endpoint, and ERR-14 says how its payload is read |
  | A property of a capability (TIME-8), of a native type (NATIVE-6) or of a `delta<T>` (TYPE-16); `.value` and `.error` of a result (ERR-3) or of a capture (ERR-7) | No call: each is the language's own form, and takes no candidate |
  | In an adaptor's body, a member read through the name of an interface it serves or of a channel it calls, `quotes.keys`, `audit.event` or `fix_channel.status` (SVC-10, SVC-52) | No call: each is the language's own form, and takes no candidate |

  Accepted illustration, complete module:

  ```hgl
  module examples.reads_without_a_call

  enum Side { buy, sell }

  struct Quote {
      bid: f64
      ask: f64
  }

  const fn bump(var n: i64) { n += 1 }

  const fn moved(xs: list<i64>) -> list<i64> {
      var next = xs
      next[0] = 0
      bump(next[1])
      return next
  }

  const fn buy_side() -> Side => Side.buy

  const fn is_buy(side: Side) -> bool => side == .buy

  const fn price(prices: dict<str, f64>, key: str) -> f64 {
      let found = get(prices, key)
      if is_ok(found) { return found.value }
      return 0.0
  }

  fn mid(quote: Quote) -> f64 {
      when all_valid(quote) { return (quote.bid + quote.ask) / 2.0 }
  }

  fn stamped(value: f64) -> datetime {
      inject clock
      when modified(value) { return clock.evaluation_time }
  }

  test reads_without_a_call {
      assert moved([5, 6]) == [0, 7]
      assert is_buy(buy_side())
      let prices: dict<str, f64> = {"a": 2.0}
      assert price(prices, "a") == 2.0
      assert eval mid(quote: [Quote(bid: 1.0, ask: 3.0)]) == [2.0]
  }
  ```

  In `moved`, `next[0] = 0` is a write (GEN-20), and `next[1]` is given
  to a `var` parameter as a place. `Side.buy` is a qualified name and
  `.buy` an implied member. `found.value` is the result's own form. In
  the hook of `mid`, `quote.bid` and `quote.ask` are endpoints, each
  read where the sum requires its value. `clock.evaluation_time` is a
  property of a capability. Bounded fragment, with `Handle` of NATIVE-6's
  illustration, which declares `size` alone: `handle.other` rejects
  (`member.unknown`), and so does `getattr_(handle, "other")`, with
  `enum Side { buy, sell }` and
  `impl const fn getattr_<C>(value: C, const name: str) -> Side => .buy`
  declared or not, a candidate that may be declared for its result as
  GEN-49 proposes. Deliberate rejection, a declaration made outside
  core's mandatory module:
  `impl const fn getattr_(value: Handle, const name: str) -> i64 => 0`
  rejects where it is declared, whether or not any read follows
  (condition 5; GEN-37 proposes the code). For a
  `change` that is a `delta<set<str>>`, `change.added` reads the property
  and `change.size` rejects (`member.unknown`, condition 6).

  GEN-19d. **Brackets of the language's own types.** Core's
  candidates read a list, a `str` and a `bytes` by an `i64` index, a
  window as its list, a dictionary by a key of
  its key type and a tuple by a constant position (EXPR-7). These
  brackets are the language's, as a struct's fields are (GEN-19,
  condition 6): the container's type decides what a read binds, and no
  declaration of a program's changes it.

  1. An index read of a type in GEN-19 condition 7 binds core's
     candidate as GEN-19a has it, whatever candidates are declared, a
     generic one among them. That holds of an ordinary value and of a
     connection, structural or atomic, and by brackets or by the
     written call, `getitem_(rows, 0)`. Of a hook's child the read
     calls none (GEN-19c).
  2. A key of a type core's candidate does not take rejects as EXPR-7
     has it (`type.mismatch`): no candidate gives one of these types
     a key of another type. An index or a key of the right
     type rejects or fails as its own rules have it, and this detail
     changes none of them: a tuple's index that is a connection
     (`connection.as_constant`, FN-3), one that is otherwise no
     constant or is outside the tuple (`tuple.index`, EXPR-7), a
     constant index outside a fixed-size list (GEN-33), and what
     fails as the program runs (EXPR-7, ERR-6, GEN-21b).
  3. A candidate of `getitem_` declared outside core's mandatory
     module (UNIT-11) that writes a type in GEN-19 condition 7 as
     its first parameter's type would never be selected, and rejects
     where it is declared, whatever its key's type; so does one
     generic in the element, the key or the size. GEN-38 proposes the
     code. Core's own candidates, which these reads bind (GEN-19,
     condition 4), are core's to declare and do not reject: the same
     declaration made in any other module does.
  4. A candidate whose first parameter's type is a type parameter alone
     is accepted where GEN-4d lets the module declare it, and is none for
     a type in GEN-19 condition 7.
  5. The table has these declarations, each made outside core's
     mandatory module, beside one for a type a program declares.

  | First parameter of a candidate declared outside core's mandatory module | Declaration | What it is |
  | --- | --- | --- |
  | A type in GEN-19 condition 7, with a key core's candidate takes | `impl const fn getitem_(container: list<Row>, key: i64) -> Row`, `impl const fn getitem_(container: str, key: i64) -> str` | Rejects where declared |
  | The same, with a key core's does not take | `impl const fn getitem_(container: list<Row>, key: str) -> Row` | Rejects where declared |
  | The same, generic in its element, key or size | `impl const fn getitem_<T>(container: list<T>, key: i64) -> T` | Rejects where declared |
  | A type parameter alone | `impl const fn getitem_<C>(container: C, key: i64) -> Row` | Proposed: accepted for its result, its own `Row` (GEN-49); none for a type in GEN-19 condition 7 |
  | A type a program declares | `impl const fn getitem_(container: Track, key: i64) -> f64` | Gives `Track` the brackets (GEN-19, condition 5) |

  Accepted illustration and deliberate rejections, a fragment, with
  the `Track` of [GEN-19](#rules) and its candidate. That the generic
  candidate is accepted, for its result, is proposed (GEN-49). Conformance planned:

  ```hgl
  struct Row { qty: i64 }

  impl const fn getitem_(container: list<Row>, key: i64) -> Row => Row(qty: 0)   # rejects where declared
  impl const fn getitem_(container: list<Row>, key: str) -> Row => Row(qty: 0)   # rejects where declared
  impl const fn getitem_<T>(container: list<T>, key: i64) -> T => container[0]   # rejects where declared

  impl const fn getitem_<C>(container: C, key: i64) -> Row => Row(qty: 0)        # proposed: accepted

  const fn first(rows: list<Row>) -> Row => rows[0]                # core's candidate
  const fn named(rows: list<Row>) -> Row => getitem_(rows, 0)      # core's candidate
  const fn count(counts: dict<i64, i64>) -> i64 => counts[0]       # core's candidate, the key 0
  const fn point(track: Track) -> f64 => track[0]                  # the candidate for `Track`
  ```

  `rows[0]` and `getitem_(rows, 0)` read the list's first element, and
  `counts[0]` the entry of the key 0, with the generic candidate
  declared. `rows["a"]` rejects (`type.mismatch`).

  GEN-19e. **Through a `T?` or a `result`.** A null has no member and
  no element, and a failure has neither. So a dot or brackets on the
  `T?` or the `result<T, E>` of a type whose dot or brackets are the
  language's read the T, and no declaration of a program's changes
  that.

  1. A member read of the `T?` or the `result<T, E>` of a type in
     GEN-19 condition 6, a native type or a delta that is a type of its
     own (TYPE-16b), by the dot or by `getattr_`
     with a constant name (GEN-19b), is the member read of the T. An index
     read of the `T?` or the `result<T, E>` of a type in GEN-19
     condition 7, by brackets or by `getitem_` called by name, is the index
     read of the T. Each binds, or calls none, as condition 6, GEN-19c
     and GEN-19d have it for the T, whatever candidates are declared.
  2. E is any type, and the two nest: a `result<list<i64>?, str>`.
     `.value` and `.error` stay the result's own (GEN-19c).
  3. A [read](#terms) of the operand follows ERR-12 and ERR-15. TIME-9
     covers a child selected through a nullable. None of the six types
     with date or clock properties (TYPE-2) has a child, and nor has a
     `str`, a `bytes`, a window or a delta.
     Where `trade` is an ordinary `date?`, `trade.month` reads the date
     and fails with `value.null` on null. In composition, a read of such a
     property, of a delta's, of `is_contiguous` (TYPE-24), or of an element of a `str`,
     a `bytes` or a window, from a connection of the
     `T?` or the `result<T, error>` of one of these types rejects
     (`type.mismatch`, ERR-15), but where a null test has proved the
     binding a T (ERR-12). ERR-5 says where a failure of an E is raised
     and where the read rejects (`result.propagation_type`).
  4. A candidate whose first parameter's type is a type parameter alone
     is none for such a read, as it is none for the T, though it would
     take the operand [whole](#terms) (GEN-5f, GEN-5k).
  5. `getitem_(maybe, 0)` binds as `maybe[0]` does: no candidate of a
     program's takes the operand whole, as condition 4 has it.
  6. A candidate of `getattr_` declared outside core's mandatory module
     that writes the `T?` or the `result<T, E>` of a type in GEN-19
     condition 6 or a native type as its first parameter's type rejects
     where declared, as one that writes the T does (GEN-37 proposes the
     code). So does a candidate of `getitem_` that writes that of a
     type in GEN-19 condition 7 (GEN-38 proposes the code). This
     detail rejects neither for the other's types.

  Accepted illustration, complete module. That its two generic candidates
  are accepted, for their result, is proposed (GEN-49):

  ```hgl
  module examples.reads_through

  struct Quote {
      bid: f64
      ask: f64
  }

  impl const fn getitem_<C>(container: C, key: i64) -> Quote => Quote(bid: 0.0, ask: 0.0)
  impl const fn getattr_<C>(value: C, const name: str) -> Quote => Quote(bid: 0.0, ask: 0.0)

  const fn head(maybe: list<i64>?) -> i64 => maybe[0]

  const fn named(maybe: list<i64>?) -> i64 => getitem_(maybe, 0)

  const fn bid(maybe: Quote?) -> f64 => maybe.bid

  const fn parsed(text: str) -> result<list<i64>, error> {
      if text == "" { return err(error(message: "empty")) }
      return ok([4, 5])
  }

  const fn first(text: str) -> i64 => parsed(text)[0]

  fn live_bid(maybe: Quote?) -> f64 => maybe.bid

  test reads_through {
      let rows: list<i64>? = [7, 8]
      let none: list<i64>? = null
      let quote: Quote? = Quote(bid: 1.0, ask: 3.0)
      assert head(rows) == 7
      assert named(rows) == 7
      assert bid(quote) == 1.0
      assert first("4 5") == 4
      assert raises("value.null") { let lost = head(none) }
      assert raises("value.null") { let lost = named(none) }
      assert eval live_bid(maybe: [Quote(bid: 1.0, ask: 3.0)]) == [1.0]
  }
  ```

  Each read is core's, with the two generic candidates declared:
  `maybe[0]` reads the list's first element and fails on a null,
  `maybe.bid` reads the field, `getitem_(maybe, 0)` reads the same
  element (condition 5), and `parsed(text)[0]` reads the element
  of a success, where `first("")` raises the failure. In `live_bid` the
  member selects the child `bid`, as it does of a `Quote`. Bounded
  fragment, with these declarations: with
  `r` a `result<list<i64>, str>`, `r[0]` reads the list's element in a
  function that gives a `result<i64, str>`, and rejects in one that
  gives an `i64` (`result.propagation_type`, ERR-5).

  Deliberate rejections, a fragment, with `Quote` above and `Row` of
  GEN-19d. Conformance planned:

  ```hgl
  impl const fn getitem_(container: result<list<Row>, error>, key: i64) -> Row => Row(qty: 0)   # rejects where declared
  impl const fn getitem_(container: list<Row>?, key: i64?) -> Row => Row(qty: 0)                # rejects where declared
  impl const fn getattr_(value: result<Quote, error>, const name: str) -> f64 => 0.0            # rejects where declared
  ```

  `impl const fn getitem_(container: list<Row>?, key: i64) -> Row`
  rejects by UNIT-8 as well (`default.order`): its `key`, which may not
  be omitted, follows a parameter that may. The second line above
  passes UNIT-8.

  GEN-19f. **A slice.** `x[a:b:c]` is the call `slice(x, a, b, c)`. What
  is left out in the brackets is left out in the call, by name where it
  must be: `x[::2]` is `slice(x, step: 2)` and `x[:n]` is
  `slice(x, end: n)`.

  1. Core declares `slice` and owns its candidates for a list, a tuple, a
     `str`, a `bytes` and, as its list, a window. A slice of one of
     these binds core's, by brackets or by the written call, whatever
     candidates are declared, and so does one of its `T?` or its
     `result`, read as GEN-19e reads an index.
  2. A candidate of `slice` declared outside core's mandatory module
     that writes one of these types, or the `T?` or the `result` of one,
     as its first parameter's type rejects where it is declared
     (GEN-38 proposes the code). One whose first parameter's type is a
     type parameter alone is accepted where GEN-4d lets the module declare
     it, and is none for these types.
  3. A slice of any other type selects among the program's candidates as
     any call does (GEN-5), and rejects where none admits it
     (`operator.no_candidate`). So a program gives its own type slices as
     it gives it an index, and says itself what a step of 0 is.
  4. The operator's option `closed`, which of the two ends are taken, is
     given by the written call alone: `slice{closed: .both}(xs, 2, 4)`.
     In brackets it has its default. A program's candidate declares it
     as any option of its operator (GEN-6). In a call for a tuple it is a
     compile-time constant, as the ends and the step are, since it
     decides the type too: a connection rejects
     (`connection.as_constant`, EXPR-14), and another value that is none
     (`tuple.index`).
  5. A pack's slice calls nothing (FN-19d). GEN-21h says what a slice of
     a connection is.

  Accepted illustration, a fragment. Conformance planned:

  ```hgl
  impl const fn slice{closed: ClosedEnds = .begin}(
      sequence: Track, begin: i64? = null, end: i64? = null, step: i64 = 1,
  ) -> Track => Track(points: slice{closed: closed}(sequence.points, begin, end, step))

  struct Track { points: list<f64> }

  const fn tail(track: Track) -> Track => track[1:]                # the candidate above
  ```

  Accepted illustration and deliberate rejection, bounded fragment, with
  `p` a `tuple<i64, str>` and `ends` a parameter of type `ClosedEnds`:
  `slice{closed: .both}(p, 0, 1)` is a `tuple<i64, str>`, where `p[0:1]`
  is a `tuple<i64>`, and `slice{closed: ends}(p, 0, 1)` rejects
  (`tuple.index`).

  GEN-19g. **Through the `T?` or the `result` of any other type.** Where
  a candidate gives T the dot or the brackets (GEN-19, condition 5), a
  read of its `T?` or its `result` selects among the candidates too: the
  operand is taken as any operator's is.

  1. `track[0]` for a `Track?` or a `result<Track, E>`, whatever E is, is
     the call `getitem_(track, 0)`, and GEN-5 selects its candidate, by
     brackets and by the written call alike. So it is with a dot that GEN-19e
     does not have, `side.buy` for a `Side?`, with the `Side` of
     [GEN-19](#rules) and its candidate. `.value` and `.error` of a
     `result` select none: they are its own (GEN-19c, ERR-3).
  2. The selected candidate's parameter gives the form the operand takes.
     A `Track` [reads](#terms) it: a null fails with `value.null`
     (ERR-12), and a failure is raised (ERR-15). It reads a
     `result<Track, E>` only where ERR-5 lets that failure be raised: in a
     value function that gives a `result<U, F>`, where E is F, `error` or
     another, and elsewhere where E is `error`. A `Track?` takes of a `result<Track, error>` the value, or null for a
     failure (ERR-15). Its own type, or a type parameter alone, takes it
     [whole](#terms).
  3. Where several admit the read, the steps of GEN-5 rank them in their
     order, over the whole call; this detail adds no preference. R1
     prefers the one that reads fewer `result` operands (GEN-5f), and R4
     one that takes every `T?` operand whole, a type parameter alone
     included, to one that reads any (GEN-5k). So for a `Track?` and the
     key `0`, a candidate for `(C, i64)`, C a type parameter, is selected
     before one for `(Track, i64)`. Two cases differ, and a null `track`
     fails in each:
     - Of candidates for `(Track, i64)` and `(Track?, f64?)`, `track[0]`
       selects the first at R3, which takes `0` as an `i64` (GEN-5h).
     - With `k` a `Key?`, Key a struct, `track[k]` selects the candidate
       for `(Track, Key)` before one for `(C, Key)`: both read `k`, so R4
       prefers neither, and R6 prefers the concrete one (GEN-5n).
  4. A read that no candidate admits rejects as the read of the T does
     (GEN-19, condition 5), but where the operand's failure alone is why
     there is none (`result.propagation_type`; GEN-5, condition 3).
  5. A connection fits as GEN-5d has it. One of a `Track?` or of a
     `result<Track, error>` fits no parameter of type `Track`, so a
     candidate for `Track` admits no read of it, but where a null test
     has proved the binding a `Track` (ERR-12).

  Accepted illustration and deliberate rejection, complete module. That
  its candidates for `result<Tape, error>` and `Reel?` may be declared, a
  project's type inside another, is proposed (GEN-49). Conformance planned:

  ```hgl
  module examples.reads_selected_through

  struct Track { points: list<f64> }

  impl const fn getitem_(container: Track, key: i64) -> f64 => container.points[key]

  struct Tape { points: list<f64> }

  impl const fn getitem_(container: Tape, key: i64) -> f64 => container.points[key]
  impl const fn getitem_(container: result<Tape, error>, key: i64) -> f64 {
      if is_ok(container) { return container.value.points[key] }
      return 0.0
  }

  struct Reel { points: list<f64> }

  impl const fn getitem_(container: Reel?, key: i64?) -> f64 {
      if container == null { return -1.0 }
      return container.points[key]
  }

  const fn track_of(text: str) -> result<Track, error> {
      if text == "" { return err(error(message: "empty")) }
      return ok(Track(points: [4.0, 5.0]))
  }

  const fn tape_of(text: str) -> result<Tape, error> {
      if text == "" { return err(error(message: "empty")) }
      return ok(Tape(points: [6.0, 7.0]))
  }

  const fn reel_of(text: str) -> result<Reel, error> {
      if text == "" { return err(error(message: "empty")) }
      return ok(Reel(points: [8.0, 9.0]))
  }

  const fn head(maybe: Track?) -> f64 => maybe[0]

  const fn named(maybe: Track?) -> f64 => getitem_(maybe, 0)

  const fn track_head(text: str) -> f64 => track_of(text)[0]

  const fn tape_head(text: str) -> f64 => tape_of(text)[0]

  const fn reel_head(text: str) -> f64 => reel_of(text)[0]

  fn live(maybe: Track?) -> f64 {
      # expect-error(operator, "operator.no_candidate")
      return maybe[0]
  }

  test reads_selected_through {
      let track: Track? = Track(points: [1.0, 2.0])
      assert head(track) == 1.0
      assert named(track) == 1.0
      assert raises("value.null") { let lost = head(null) }
      assert track_head("a") == 4.0
      assert tape_head("a") == 6.0
      assert tape_head("") == 0.0
      assert reel_head("a") == 8.0
      assert reel_head("") == -1.0
  }
  ```

  `Track` has a candidate for itself alone, which reads the operand:
  `track_head("")` raises the failure. `Tape` has one for its `result`
  too, which takes the operand whole, and gives 0.0 for a failure. The
  one for a `Reel?` is given null for a failure. In `live` the operand is
  a connection (condition 5).
- **GEN-20.** An assignment into a place, `x[k] = v` or `x.name = v`,
  is a call of `setitem_` or `setattr_`, as a read is a call of
  `getitem_` or `getattr_` (GEN-19). The place may hold an ordinary
  value or a [connection](#terms), or be part of `out`. This rule says
  which call each assignment is, which [candidate](#terms) it selects,
  which assignments reject, and what is read and written back where a
  program's own type gives the syntax.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.assignment_into_place

  struct Line {
      qty: i64
      price: f64
  }

  struct Book {
      rows: list<Line>
  }

  const fn edited(book: Book) -> Book {
      var next = book
      next.rows[0].qty = 1
      return next
  }

  const fn fixed(xs: list<i64>) -> list<i64> {
      # expect-error(name, "binding.immutable")
      xs[0] = 7
      return xs
  }

  test nested {
      assert edited(Book(rows: [Line(qty: 5, price: 1.0)])).rows[0].qty == 1
  }
  ```

  `next.rows[0].qty = 1` is `setattr_(next.rows[0], "qty", 1)`: its
  place is `next.rows[0]`, inside the `var` `next`. `xs[0] = 7` rejects:
  `xs` is a parameter that is not `var`, and is read-only all the way
  down (EXPR-3).

  1. An assignment into a place binds `setitem_` and `setattr_`, as a
     read binds `getitem_` and `getattr_` (GEN-19).
  2. `x = v`, the assignment of a whole binding, binds no identity.
  3. Core declares both identities and owns the candidates of the
     language's own types. A candidate declared for another type gives
     that type the syntax.
  4. A program's candidate is selected as any candidate is (GEN-5), and
     an assignment that none [admits](#terms) rejects
     (`operator.no_candidate`).
     The language's own types keep the narrower codes of EXPR-3 and
     EXPR-7: an assignment to a member of a language type that has none
     asks the program's candidates of `setattr_`, and rejects with
     `member.unknown` where none admits it. A struct's field is assigned
     by core's candidate alone,
     as it is read (GEN-19, condition 6). An `error`'s fields, TYPE-2's
     properties and a `bytes`'s `is_contiguous` (TYPE-24) are read-only
     (GEN-20b). No candidate of
     `setattr_` declared outside core's mandatory module (UNIT-11),
     even a generic one, takes an assignment into a type in GEN-19
     condition 6. One that writes such a type as its first parameter's
     type rejects where it is declared (GEN-37 proposes the code). A
     list's element, a dictionary's entry and a tuple's position are
     assigned by core's candidate alone, as they are read (GEN-19d), and
     an element of a `str`, a `bytes` or a window is read-only
     (GEN-20b): a
     candidate of `setitem_` declared outside core's mandatory module is
     none for them, whatever its key's type, and one that writes a type
     in GEN-19 condition 7 as its first parameter's type rejects where
     it is declared (GEN-38 proposes the code). So does a candidate of
     `setattr_` that writes there a native type (GEN-19c), or the `T?`
     or the `result` of a type in GEN-19 condition 6 or a native type, and one
     of `setitem_` that writes the `T?` or the `result` of a type in
     GEN-19 condition 7, as GEN-19e has it of the read identities.
     Core's own candidates of either identity do not reject.
  5. A place whose root is read-only, a `let`, a parameter that is not
     `var` or an iteration binding, rejects as EXPR-3 has it
     (`binding.immutable`).

  | Of a write into a place | Rejects | Detail |
  | --- | --- | --- |
  | The call an assignment is | | GEN-20a |
  | The candidate it binds, by what the place holds and where it is written, and the places that are never assigned | `binding.immutable` | GEN-20b |
  | A list write whose index would fail, under an [option](#terms) | | GEN-20c |
  | A compound assignment, `x[k] += v` | `operator.no_candidate` | GEN-20d |
  | A place that a program's candidate reads: assigned inside, or given to a `var` parameter | `operator.no_candidate` | GEN-20e |
  | A step that fails | | GEN-20f |
  | A place that may be null: assigned through its `T?`, and never through a `result` | `binding.immutable` | GEN-20g |

  GEN-20a. **The call an assignment is.** Brackets on the left of `=`
  are `setitem_`, and a member there is `setattr_`. The first argument
  is the place assigned into.

  1. `x[k] = v` is `setitem_(x, k, v)`.
  2. `x.name = v` is `setattr_(x, "name", v)`, the member's name given
     as a `str` constant.
  3. Each identity's declaration marks its first parameter `var` (FN-15,
     GEN-6): it is the place that holds what is assigned into, and the
     call assigns that place and gives no result.
  4. Places nest. `book.rows[0].qty = 1` is
     `setattr_(book.rows[0], "qty", 1)`, whose first argument is itself
     a place (FN-15), here of the language's own types.

  Accepted illustration, complete module:

  ```hgl
  module examples.assignment_calls

  struct Point {
      x: f64
      y: f64
  }

  const fn moved(point: Point, rows: list<Point>) -> list<Point> {
      var p = point
      p.x = 1.0
      var next = rows
      next[0] = p
      next[1].y = 2.0
      return next
  }

  test calls {
      let rows = moved(Point(x: 0.0, y: 0.0), [Point(x: 5.0, y: 5.0), Point(x: 6.0, y: 6.0)])
      assert rows[0].x == 1.0
      assert rows[1].y == 2.0
  }
  ```

  `p.x = 1.0` is `setattr_(p, "x", 1.0)` and `next[0] = p` is
  `setitem_(next, 0, p)`. `next[1].y = 2.0` is
  `setattr_(next[1], "y", 2.0)`, whose place `next[1]` is inside the
  place `next` (condition 4).

  GEN-20b. **The candidate an assignment binds.** Core has the
  candidates for the language's own types, and a program may declare
  one for its own. Which one an assignment binds turns on what the place
  holds, an ordinary value, a connection or `out` in a `when`, and on
  where it is written. A few places are never assigned, and reject.

  1. Core declares both identities and owns the candidates of the
     language's own types. The value ones' contract is EXPR-3: a list's
     index (EXPR-7), a dictionary's key, added where the dictionary has
     it not, a tuple's constant position, and a struct's field. GEN-21
     gives the temporal ones'.
  2. A candidate declared for another type gives that type the syntax.
  3. The table says what each assignment is.

  | Assignment into a place | Binding |
  | --- | --- |
  | Of an ordinary value: in a value function, a hook, a source's statements (SOURCE-1), a test, or [composition](#terms) where the place holds one | The [value candidate](#terms), the place its `var` |
  | Of a connection, in composition (EXPR-15) | The [temporal candidate](#terms), the place its `var`, rebound to the connection the candidate leaves it (GEN-21); no storage is created |
  | In `out`, in a `when` (TIME-7), of a shape EXPR-18 admits | The candidate whose first parameter is a `var` `endpoint<T>` (FN-15): the publication TIME-7 gives |
  | A date or clock property (TYPE-2), `is_contiguous` of a `bytes` (TYPE-24), a property of a capability, of a native type or of a `delta<T>`; an element of a `str` or of a `bytes`, and in composition one of a window; a field of an `error`; `.value` and `.error` of a result or a capture; a part of `out` of a `ref` result; in a `when`, a value that a window in `out` holds, at any depth, with any assignment operator | Rejects, as EXPR-3, FN-16 and TYPE-11 have it (`binding.immutable`). A window takes the value that arrives and nothing else. A place that is itself a window, as `out[0] = x` for a list of windows, takes that arrival, and a copy, `var held = out`, is assigned as any value is |

  Accepted illustration, complete module:

  ```hgl
  module examples.assignment_candidates

  const fn changed(xs: list<i64>) -> list<i64> {
      var next = xs
      next[0] = 7
      next = [next[0], 8]
      return next
  }

  const fn keyed(d: dict<str, i64>) -> dict<str, i64> {
      var next = d
      next["b"] = 2
      return next
  }

  const fn paired(t: tuple<i64, str>) -> tuple<i64, str> {
      var next = t
      next[0] = 5
      return next
  }

  fn replaced(prices: list<f64, 2>, by: f64) -> list<f64, 2> {
      var next = prices
      next[1] = by
      return next
  }

  test value_candidates {
      assert changed([1, 2, 3]) == [7, 8]
      let d: dict<str, i64> = {"a": 1}
      assert keyed(d)["b"] == 2
      assert paired((1, "a"))[0] == 5
  }
  ```

  Each place of the value functions holds an ordinary value and binds
  the value candidate: a list's, a dictionary's, whose key `"b"` is
  added, and a tuple's. `next = [next[0], 8]` assigns the whole binding
  and binds no identity. In `replaced` the place is a connection, and
  binds the temporal candidate (GEN-21). Bounded fragments: with `var e`
  an `error`, `e.message = "other"` rejects (`binding.immutable`);
  `next[-1] = 9`, for a list of three, assigns its last element, and
  `next[-1] = "b"` that of a tuple of an `i64` and a `str`. With
  `var text` a `str`, `text[0] = "A"` rejects (`binding.immutable`):
  `text = "A" + text` assigns the whole binding.

  GEN-20c. **A list write that would fail.** Into an ordinary list, a
  write at an index outside the list fails (EXPR-7). GEN-21 says which
  writes into a connection's list fail: a structural list that grows,
  `list<V>`, is extended at or past its end, under the option too, where
  a fixed-size one, `list<V, N>`, fails there. Core's list candidates
  take an option under which a write that would fail does nothing
  instead. A constant index outside a fixed-size list still rejects
  where it is compiled (EXPR-7).

  1. Core's candidates of `setitem_` for a list, the value one and the
     temporal ones, for a structural list and for an atomic one
     (GEN-21), each declare an option (GEN-6) under which an index that
     would fail the write writes nothing instead. GEN-26 proposes the
     option's name, its kind and its values.
  2. The call by name gives it (GEN-21), as it gives any option
     (EXPR-10): the `assignment` production takes no configuration after
     `=`, where a brace is the value assigned (TYPE-5).

  Accepted illustration, bounded fragment, with the option as GEN-26
  proposes it, a `var row` that is a `list<i64>` of two, and `i` an
  `i64`:

  ```hgl
  row[i] = 0
  setitem_{outside: .skip}(row, i, 0)
  ```

  With `i` 5, the first statement fails the write, and the second
  writes nothing and `row` is as it was. With `i` 1 each assigns the
  second element.

  GEN-20d. **A compound assignment.** Take a place that holds an
  ordinary value. Where a program's candidate reads it, `x[k] += v`
  reads it, applies the compound candidate and writes the result back.
  Where it is of the language's own types, the compound candidate is
  given the place itself. In composition, where the place is a
  connection, neither holds: there is no compound candidate, and
  `x[k] += v` is `x[k] = x[k] + v`.

  1. A compound assignment (EXPR-18) into a place of an ordinary value
     that a candidate a program declares reads, `track[0] += 1.0`, or a
     member of a type that takes the dot from one (GEN-19), reads it by
     the identity its read binds,
     `getitem_` or `getattr_`, applies the compound candidate to what it
     read, and writes the result by the matching `setitem_` or
     `setattr_`; a type that declares the read and not the write rejects
     it (`operator.no_candidate`).
  2. The order is EXPR-18's: the key is evaluated once and given to both
     calls, then the configuration, which is the compound candidate's,
     then the right operand; the read, the compound candidate and the
     write follow.
  3. Into a place of the language's own types, other than a connection
     in composition (condition 4), the compound candidate is given the
     place itself (EXPR-18).
  4. In composition, where the place is a connection, no compound
     candidate is selected (EXPR-18): `next[k] += v` is
     `next[k] = next[k] + v`, the candidate that of `+`, the read
     GEN-19's and the write GEN-21's, and `k` evaluated once for both
     (EXPR-18).

  Accepted illustration, complete module:

  ```hgl
  module examples.assignment_compound

  const fn bumped(xs: list<f64>) -> list<f64> {
      var next = xs
      next[0] += 1.5
      return next
  }

  fn stepped(prices: list<f64, 2>, by: f64) -> list<f64, 2> {
      var next = prices
      next[0] += by
      return next
  }

  test compound {
      assert bumped([1.0, 2.0]) == [2.5, 2.0]
  }
  ```

  In `bumped` the place is a list's element, and the compound candidate
  is given it (condition 3). In `stepped` the place is a connection:
  `next[0] += by` is `next[0] = next[0] + by` (condition 4). GEN-20e's
  fragment has the case of condition 1, `next[1] += 1.5` for a `Track`.

  GEN-20e. **A place that a program's candidate reads.** What a
  program's `getitem_` or `getattr_` gives is a value, not a part of the
  container. To assign inside it, or to give it to a `var` parameter,
  the program reads it into a temporary and writes the temporary back.

  1. What GEN-20d says of a compound assignment, read, change and write
     back, holds wherever a place of an ordinary value that a program's
     candidate reads is written through. What a program's candidate
     reads, `shelf[0]` for a `Shelf` that declares `getitem_`, is a
     value and no storage.
  2. So an assignment into a place inside it, `shelf[0][1] = 0.0`, and a
     call that gives it to a `var` parameter, `scale(track[0], 2.0)`,
     read it into a temporary by `getitem_` or `getattr_`, assign into
     the temporary or give it as the place, and write the temporary back
     by the matching `setitem_` or `setattr_`.
  3. Each key is evaluated once, and where such places nest the
     innermost is written back first.
  4. The read follows every argument of the call, the value assigned
     among them, and a call given several such places writes them back
     in the order of its parameters (FN-15). It reads them in that order
     too, whatever order its arguments are written in, so the first read
     to fail in the order of the parameters is the failure of the call.
  5. A type that declares the read and not the write rejects there
     (`operator.no_candidate`).
  6. `shelf[0] = t` reads nothing: it is `setitem_(shelf, 0, t)`.

  Accepted illustration, a fragment; the parameter names of `setitem_`
  are proposed (GEN-27), and those of `getitem_` are core's (GEN-19).
  Conformance planned:

  ```hgl
  struct Track { points: list<f64> }

  impl const fn getitem_(container: Track, key: i64) -> f64 => container.points[key]
  impl const fn setitem_(var container: Track, key: i64, value: f64) {
      container.points[key] = value
  }

  const fn scale(var value: f64, by: f64) { value *= by }
  const fn spread(var low: f64, var high: f64) {
      low -= 1.0
      high += 1.0
  }

  const fn flattened(track: Track) -> Track {
      var next = track
      next[0] = 0.0                  # setitem_(next, 0, 0.0), the candidate above
      next[1] += 1.5                 # getitem_, iadd_, then setitem_
      next.points[2] = 3.0           # core's candidate for a list, its place `next.points`
      scale(next[3], 2.0)            # getitem_(next, 3) into a temporary, the call on it,
                                     # then setitem_(next, 3, the temporary)
      spread(high: next[5], low: next[4])   # reads next[4], then next[5], the
                                            # parameters' order; writes back in it too
      return next
  }

  struct Shelf { tracks: list<Track> }

  impl const fn getitem_(container: Shelf, key: i64) -> Track => container.tracks[key]
  impl const fn setitem_(var container: Shelf, key: i64, value: Track) {
      container.tracks[key] = value
  }

  const fn levelled(shelf: Shelf) -> Shelf {
      var next = shelf
      next[0][1] = 0.0               # getitem_(next, 0) into a temporary, setitem_
                                     # on it, then setitem_(next, 0, the temporary)
      return next
  }
  ```

  Deliberate source rejections: `track[0] = 0.0` for a parameter `track`
  that is not `var` (`binding.immutable`); `next["a"] = 0.0`, a key no
  candidate takes (`operator.no_candidate`); and `next[0][1] = 0.0` for
  a `Shelf` that declares `getitem_` and no `setitem_`
  (`operator.no_candidate`).

  GEN-20f. **A step that fails.** Reading, changing and writing back are
  separate steps. Where one fails, the steps after it are not taken, and
  the steps before it are not undone.

  1. Where the read, the compound candidate, the assignment into the
     temporary or the call fails, the write is not called.
  2. That is no rollback: nothing a step had changed before the failure
     is undone (FN-15), a write already made for an inner place among
     them, and what the place holds after such a failure is unspecified.

  Accepted illustration, bounded fragment, with GEN-20e's declarations
  and `next` a `Track` of four points: in `scale(next[9], 2.0)` the read
  `getitem_(next, 9)` fails, so `scale` is not called and `setitem_` is
  not called. In `spread(high: next[9], low: next[0])` the read of
  `next[0]`, for `low`, is made first and the read of `next[9]` fails:
  nothing is written back, and that failure is the call's.

  GEN-20g. **Through a `T?`.** A place that may be null is assigned
  through as it is read through (GEN-19e). The assignment is the one
  into the T, and a null fails it as the program runs.

  1. An assignment into a field of a place that holds the `T?` of a
     struct, or into an element, an entry or a position of one that
     holds the `T?` of a list, a dictionary or a tuple, is the
     assignment into the T: `o.x = 4` for a `var o: P?`, and
     `n[0] = 9` for a `var n: list<i64>?`. It binds what the T's
     assignment binds (GEN-20b), whatever candidates are declared
     (GEN-20, condition 4), and `setattr_` or `setitem_` called by
     name binds the same.
  2. Where the place holds null, the assignment fails with
     `value.null` as it runs, as the read does (ERR-12). The null is
     found when the place is looked up, once the right side and every
     argument of the call are evaluated (FN-15): `o.x = 8 // by` for a
     null `o` and a `by` of 0 fails with `numeric.division_by_zero`,
     and an assignment whose right side gives `o` a `P` assigns.
     GEN-20f says what the steps before it leave.
  3. Any level of a nested place may be null, a field written `P?` or
     `list<P>?` among them: `o.inner.x = 4` and `o.rows[0].x = 7`. A
     null at any of them fails the assignment.
  4. A compound assignment takes such a place as it takes the T's
     (GEN-20d, EXPR-18), `o.x += 1`, and so does a `var` parameter
     (FN-15), `bump(o.x)`. Each fails the same way on a null.
  5. A `result` is not assigned through. Its `.value` is never
     assigned (GEN-20b), so `r[0] = 9` and `r.x = 9`, for a `var r`
     that is a `result<T, E>`, reject as `r.value[0] = 9` does
     (`binding.immutable`). Each rejects the same way where it is
     given to a `var` parameter.
  6. This detail is of a place that holds an ordinary value: a `var`,
     a `state` or a `cache`, or a place inside one (EXPR-3). GEN-21c
     gives a place in a connection: one in a connection of a `T?` is
     assigned too, and a null fails nothing there.
  7. Conditions 1 and 5 are of the types that condition 1 names. FN-25
     proposes an assignment into a place that holds the `T?` or the
     `result` of a type that takes the syntax from a program's candidate,
     `track[0] = 1.0` for a `var track: Track?`.

  Accepted illustration, complete module:

  ```hgl
  module examples.assignment_through

  struct P {
      x: i64
  }

  struct Holder {
      inner: P?
      rows: list<P>?
  }

  const fn bump(var count: i64) {
      count = count + 1
  }

  const fn set_x(p: P?) -> P? {
      var o: P? = p
      o.x = 4
      return o
  }

  const fn set_first(xs: list<i64>?) -> list<i64>? {
      var n: list<i64>? = xs
      n[0] = 9
      return n
  }

  const fn deep(h: Holder?) -> Holder? {
      var o: Holder? = h
      o.inner.x = 4
      o.rows[0].x += 7
      return o
  }

  const fn bumped(p: P?) -> P? {
      var o: P? = p
      bump(o.x)
      return o
  }

  const fn late(by: i64, p: P?) -> P? {
      var o: P? = p
      o.x = 8 // by
      return o
  }

  const fn filled(p: P?) -> P? {
      var o: P? = p
      o.x = {
          o = P(x: 1)
          4
      }
      return o
  }

  test through {
      assert set_x(P(x: 1)).x == 4
      assert raises("value.null") { let lost = set_x(null) }
      assert set_first([1, 2])[0] == 9
      assert raises("value.null") { let lost = set_first(null) }
      let whole = deep(Holder(inner: P(x: 1), rows: [P(x: 1)]))
      assert whole.inner.x == 4
      assert whole.rows[0].x == 8
      assert raises("value.null") { let lost = deep(Holder(inner: P(x: 1), rows: null)) }
      assert bumped(P(x: 1)).x == 2
      assert raises("value.null") { let lost = bumped(null) }
      assert late(2, P(x: 1)).x == 4
      assert raises("numeric.division_by_zero") { let lost = late(0, null) }
      assert raises("value.null") { let lost = late(2, null) }
      assert filled(null).x == 4
  }
  ```

  `o.x = 4` assigns the field of the `P` that `o` holds, and `o` is a
  `P?` still. `set_x(null)` fails where the assignment runs, as the
  read `o.x` would. `n[0] = 9` is the list's assignment. In `deep`
  three levels may be null, `o`, `o.inner` and `o.rows`: with `rows`
  null the compound assignment fails, after `o.inner.x` is assigned.
  `bump(o.x)` gives the field as a place. In `late` the right side is
  evaluated before the place is looked up, so with `by` 0 the division
  fails first, whatever `p` holds. In `filled` the right side gives
  `o` a `P`, and the place looked up after it holds one:
  `filled(null)` assigns.

  Deliberate rejection, a fragment. Conformance planned:

  ```hgl
  const fn through_result(r: result<list<i64>, error>) -> result<list<i64>, error> {
      var n = r
      n[0] = 9      # rejects: binding.immutable
      return n
  }
  ```

  The read `n[0]` reads the list of a success (GEN-19e). The
  assignment would change the result's value, which nothing assigns.
- **GEN-21.** A [connection](#terms) has no storage to change. In
  [composition](#terms), reading a part of one selects or computes
  another connection, and assigning into one rebinds its place. This
  rule says which [candidate](#terms) such a read or assignment calls,
  and how the place is rebound. A graph's `var` that holds an ordinary
  value is assigned as in [value code](#terms) (GEN-20b). What core's
  candidates do is core's
  [indexing contract](https://github.com/hhenson/hgl_core/blob/main/spec/indexing-and-members.md#rules).

  Accepted illustration, complete module:

  ```hgl
  module examples.composition_places

  struct Quote {
      bid: f64
      ask: f64
  }

  fn mid(quote: Quote) -> f64 => (quote.bid + quote.ask) / 2.0

  fn rebid(quote: Quote, price: f64) -> Quote {
      var next = quote
      next.bid = price
      return next
  }

  fn new_mid(quote: Quote, price: f64) -> f64 => mid(rebid(quote, price))

  test reads_and_writes {
      assert eval mid(quote: [Quote(bid: 1.0, ask: 3.0)]) == [2.0]
      assert eval new_mid(quote: [Quote(bid: 1.0, ask: 3.0)], price: [5.0]) == [4.0]
  }
  ```

  In `mid`, `quote.bid` is `getattr_(quote, "bid")`: it selects the
  child connection, and makes no node. In `rebid`, `next.bid = price` is
  `setattr_(next, "bid", price)`: `next` is rebound to a connection
  whose `bid` is `price`, and `quote` is as it was.

  1. In composition the same four identities bind: a structural
     projection of a connection, and an assignment into one, call the
     identity's [temporal candidate](#terms) (GEN-19, GEN-20), or, for a
     read of a type that declares none, its [value candidate](#terms)
     [lifted](#terms) (FN-6).
  2. An atomic projection is as GEN-19 has it, the lifted call of the
     value candidate, which computes from the whole payload and selects
     no child (EXPR-7).
  3. Where a program's candidate gives a type the syntax (GEN-19,
     GEN-20), the type has it in a graph by a temporal candidate of its
     own, or, for a read, by its value candidate lifted (FN-6). A
     struct's field, a date or clock property and a `bytes`'s
     `is_contiguous` are core's in a graph
     too (GEN-19, condition 6), as are the brackets of a type in
     GEN-19 condition 7 (GEN-19d).

  | In composition | Rejects or fails | Detail |
  | --- | --- | --- |
  | A read of a part of a connection | | GEN-21a |
  | A read that is outside a list, or that fails | `value.index_out_of_range`. Proposed code, GEN-33 | GEN-21b |
  | A write: the candidate rebinds its place | `impl.result` | GEN-21c |
  | What a temporal write candidate is | `parameter.var` | GEN-21d |
  | A place inside a place | | GEN-21e |
  | The candidates an assignment selects among | `operator.no_candidate` | GEN-21f |
  | What core's write candidates leave in the place | As core's IDX-7 has it | GEN-21g |
  | A slice of a connection, `xs[a:b:c]` | `tuple.index`, `connection.as_constant` | GEN-21h |

  GEN-21a. **A read.** A member or an index read of a connection is a
  call of `getattr_` or `getitem_`. For the language's own structural
  types it selects a child connection. A dictionary's key and a list's
  index may themselves be connections; a tuple's position and a member's
  name are constants.

  1. `quote.bid` and `xs[2]` of a connection are
     `getattr_(quote, "bid")` and `getitem_(xs, 2)`; core's candidate
     for a structural type selects the child connection and creates no
     node (EXPR-7).
  2. A key or an index may itself be a connection, `prices[symbol]` or
     `xs[i]`. The candidate takes it as an input. The key of a
     dictionary of K is given as a connection of K or of `atomic<K>`: a
     key is one whole value, which an `atomic<K>` holds (TYPE-9).
  3. Core's candidate for a structural dictionary or list follows the
     child the current key or index selects (TIME-10). A tick of the
     key or index that still selects the same child gives no tick of
     its own, and a publication of that child in the same cycle still
     reaches the reader. A change of the collection can change the
     selection while the key or index is silent. The read is not valid
     while the key or index is not valid or, in a dictionary or a list
     that grows, selects no child. Where no child is selected, here and
     in condition 5, the ordinary reader is not valid and a `ref`
     parameter holds the empty designation (TIME-10).
  4. A list's index below zero counts from the end of the list as it
     then is (EXPR-7): a constant one, of a list that grows, is followed
     as a connection is. A tuple's selects the child at the position it
     counts to, and creates no node.
  5. A read at a constant index a list that grows has not is not valid
     until the list has that position, as a read by a key the dictionary
     has not is until it has the key, and is then the child's.
  6. A dictionary and a list admit a key or an index that is a
     connection. A tuple's position and a member's name stay constants:
     each fixes the type of the read (EXPR-7).
  7. A `str`, a `bytes` and a window have no child to select: `line[i]`
     is an atomic projection (GEN-21, condition 2), and its index may be
     a connection too. The call is made each time the value or the index
     ticks, and what it publishes is as FN-6 and TIME-7 have it.
     A window is given as its list, so nothing is read of it while it is
     not all valid (FN-11, TYPE-11).

  Core's IDX-6 is the contract of these candidates. Accepted
  illustration, complete module:

  ```hgl
  module examples.composition_reads

  struct Quote {
      bid: f64
      ask: f64
  }

  fn bid_of(quote: Quote) -> f64 => quote.bid

  fn price_of(prices: dict<str, f64>, symbol: str) -> f64 => prices[symbol]

  fn second(xs: list<f64, 3>) -> f64 => xs[1]

  fn at(xs: list<f64, 3>, i: i64) -> f64 => xs[i]

  fn last(xs: list<f64>) -> f64 => xs[-1]

  fn first(pair: tuple<f64, str>) -> f64 => pair[0]

  test reads {
      assert eval bid_of(quote: [Quote(bid: 1.0, ask: 3.0)]) == [1.0]
      assert eval price_of(prices: [{"a": 1.0, "b": 2.0}], symbol: ["a", "b"]) == [1.0, 2.0]
      assert eval second(xs: [[1.0, 2.0, 3.0]]) == [2.0]
      assert eval at(xs: [[1.0, 2.0, 3.0]], i: [0, 2]) == [1.0, 3.0]
      assert eval at(xs: [[1.0, 2.0, 3.0]], i: [0, -3, 2, 2]) == [1.0, _, 3.0, _]
      assert eval last(xs: [[1.0, 2.0], delta<list<f64>>(size_modified: 1)]) == [2.0, 1.0]
      assert eval first(pair: [(1.0, "a")]) == [1.0]
  }
  ```

  `prices[symbol]` follows the entry `symbol` names, and moves from
  `"a"` to `"b"` when `symbol` changes (condition 3). `xs[i]` takes `i`
  as an input (condition 2). In `at`, the indices 0 and -3 select the
  same position of a list of three, so the move between them is silent,
  and the move to 2 gives the 3.0 held there once (condition 3). In
  `last`, `size_modified: 1` shrinks the list to one position
  ([TYPE-16e](types-and-values.md#agreed-temporal-shapes)), which moves
  the selection to the first, and that gives the 1.0 it holds
  (condition 4). A tuple's position is a constant (condition 6).
  Conformance planned for the repeated position in `at` and for `last`.

  Accepted illustration of conditions 4 and 7, complete module.
  Conformance planned:

  ```hgl
  module examples.composition_elements

  fn label(price: f64, name: str) -> str => (price, name)[-1]

  fn letter(word: str, i: i64) -> str => word[i]

  fn kept(price: f64) -> rolling_window<f64, 3, 2> {
      when { return price }
  }

  fn newest(price: f64) -> f64 => kept(price)[-1]

  test elements {
      assert eval label(price: [1.0, 2.0], name: ["a", _]) == ["a", _]
      assert eval letter(word: ["ab", "cb", _], i: [-1, _, 0]) == ["b", "b", "c"]
      assert eval newest(price: [1.0, 2.0, 2.0]) == [_, 2.0, 2.0]
  }
  ```

  `label` is the connection `name`, and does not tick with `price`.
  `letter` ticks each time `word` or `i` does, with an equal element
  too. `newest` waits for the two values that the window's minimum asks
  for, and then ticks at each arrival.

  Accepted declaration fragment, bounded (condition 2):

  ```hgl
  struct Pair {
      a: i64
      b: i64
  }

  fn look(held: dict<Pair, i64>, key: atomic<Pair>) -> i64 => held[key]
  ```

  `held[key]` follows the entry that `key` names, as a client follows
  its key ([SVC-37](services-and-adaptors.md#interfaces)).

  GEN-21b. **A read outside a list, and a read that fails.** A list of a
  fixed size has every position it will have, so an index that is a
  connection and is outside it is an error in the cycle; a constant one
  rejects where it is compiled (EXPR-7). A structural list that grows
  has no such error (GEN-21a).
  A value candidate that is lifted fails its node in a cycle where its
  value read fails.

  1. An index that is a connection and is outside a `list<V, N>` fails
     the read in that cycle with `value.index_out_of_range`: the node
     that reads fails, as one in which a failure is raised in a `when`
     does, within whatever `capture` bounds the graph the read stands in
     (ERR-7).
  2. A value candidate lifted, for an atomic connection or for a type
     that declares no temporal candidate, is its value read in each
     cycle, and fails its node where that fails: an index outside the
     list, the `str`, the `bytes` or the window's values, or a key the
     dictionary has not (EXPR-7, ERR-6).

  Accepted illustration, bounded fragment, with `xs` a connection of
  `list<f64, 3>` and `i` one of `i64`: `xs[1]` and `xs[i]` are accepted.
  `xs[3]` rejects where it is compiled (GEN-33, proposed: `list.index`).
  `xs[i]` fails its node in a cycle in which `i` is 3
  (`value.index_out_of_range`). With `xs` an `atomic<list<f64, 3>>`,
  `xs[3]` rejects the same, and `xs[i]` with `i` 3 fails the lifted
  node (condition 2).

  GEN-21c. **A write rebinds its place.** A graph changes nothing in
  place. An assignment into a connection rebinds its place to the
  connection the candidate's `var` parameter denotes where its body
  ends.

  1. `point.x = price`, `row[0] = price` and `book[symbol] = price` are
     `setattr_` and `setitem_`. A temporal candidate marks the parameter
     its [operator](#terms) marks `var` (GEN-6), and that parameter is a
     `var` as any other is (FN-15). The call gives it a place, a graph's
     `var` or a place in one.
  2. In the candidate's body it is a graph's `var` (EXPR-4), which first
     denotes the connection the place denotes. The body assigns it,
     whole or into a place of it, and the connection it denotes where
     the body ends is what the place is rebound to (EXPR-15).
  3. A `return` (FN-7) that stands in no branch selected at runtime ends
     the body where the graph is built: the place is rebound to what the
     parameter denotes there.
  4. A `return` inside a branch of a temporal `if` or `switch`, at any
     depth in it, gives nothing: while that branch is selected the place
     is not valid, whatever the branch assigned before the `return`, and
     while another path is selected the place is what that path leaves
     it, another branch or the statements that follow (CTRL-14).
  5. Nothing is changed in place, and what read the place before keeps
     the connection it had. A body that does not assign it leaves the
     place its connection.
  6. The candidate gives no result, as its operator declares none
     (GEN-6, GEN-20): one that declares a result rejects where it is
     declared (`impl.result`, GEN-6).
  7. A place in a connection of a `T?` is assigned as one in a
     connection of the T is. An assignment into a field of a
     connection of the `T?` of a struct, or into an element, an entry
     or a position of one of the `T?` of a list, a dictionary or a
     tuple, is the assignment into the T: `next.bid = price` for a
     connection `next` of `Quote?`. It binds core's temporal candidate
     for the T, whatever candidates are declared (GEN-20g,
     condition 1), and the place is rebound to a connection of the
     `T?`. Nothing is read through the nullable, as nothing is where a
     child is selected through one (GEN-19e, TIME-9): no cycle fails
     with `value.null`, where value code fails (GEN-20g, condition 2),
     and the place of such an assignment is no place that expects a
     connection of T (ERR-12). GEN-21g says what the place holds where
     the original holds a null.

  Accepted illustration, a fragment; the parameter names of `setitem_`
  are proposed (GEN-27). Conformance planned:

  ```hgl
  struct Track { points: list<f64> }

  impl fn setitem_(var container: Track, key: i64, value: f64) {
      container.points[key] = value                               # `container` is a graph's `var`: rebound
  }

  fn patched(track: Track, at: i64, price: f64) -> Track {
      var next = track
      next[at] = price                                            # the candidate above rebinds `next`
      return next
  }
  ```

  In `patched`, `next[at] = price` calls the candidate with the place
  `next`, which is rebound to the connection `container` denotes where
  the body ends; `track` is as it was. Deliberate rejection:
  `impl fn setitem_(var container: Track, key: i64, value: f64) -> Track`,
  a result its operator does not declare (`impl.result`).

  Accepted illustration of condition 7, complete module:

  ```hgl
  module examples.composition_through

  struct Quote {
      bid: f64
      ask: f64
  }

  fn rebid_through(price: f64, quote: Quote?) -> Quote? {
      var next = quote
      next.bid = price
      return next
  }

  fn bid_through(price: f64, quote: Quote?) -> f64 => rebid_through(price, quote).bid

  test writes_through {
      assert eval rebid_through(price: [5.0], quote: [Quote(bid: 1.0, ask: 3.0)]) == [Quote(bid: 5.0, ask: 3.0)]
      assert eval bid_through(price: [5.0], quote: [null]) == [5.0]
      assert eval rebid_through(price: [], quote: [null]) == [null]
  }
  ```

  `next.bid = price` is `setattr_(next, "bid", price)`, as it is for a
  connection of `Quote`: nothing is read through the nullable, and a
  null that `quote` holds fails nothing. Under that null `next` has
  `bid` from `price` and holds no null, so `bid_through` gives 5.0.
  With `price` not valid as well, `next` holds the null (GEN-21g,
  condition 5).

  GEN-21d. **What a temporal write candidate is.** A temporal candidate
  of `setitem_` or `setattr_` is a graph, the one temporal function that
  marks a parameter `var`. Only core's are native.

  1. It is a graph (FN-2, NATIVE-3): a node has no `var` to rebind, and
     one that marks a parameter `var` rejects (`parameter.var`).
  2. A native one has no body to end: core's alone are native, for the
     language's own types, with the contract core's IDX-7 gives them,
     and a native temporal candidate of `setitem_` or `setattr_` that a
     program declares rejects (`parameter.var`).
  3. This is the one case in which an operator that marks a parameter
     `var` has a temporal candidate (FN-15).

  Deliberate rejections, bounded fragment, with GEN-21c's `Track`: a
  candidate of `setitem_` that marks the parameter and has a `when`, a
  node (`parameter.var`); and, in a program,
  `native impl fn setitem_(var container: Track, key: i64, value: f64)`,
  a native temporal candidate that is not core's (`parameter.var`).

  GEN-21e. **A place inside a place.** Each level of a nested place is a
  connection that a read gives. It is read into a temporary, the
  innermost is assigned, and each level is written back in turn until
  the graph's `var` itself is rebound.

  1. Places nest (GEN-20), and each level is rebound in turn. A place
     inside a graph's `var` is a connection its read gives and no
     storage, so it is given as GEN-20 gives a place that a candidate
     reads: read into a temporary `var`, which the candidate rebinds,
     and written back by the candidate the place's own syntax binds,
     innermost first, until the graph's `var` is rebound.
  2. The order is GEN-20's: each key is evaluated once, in written
     order, then the value assigned, and then each level is read once,
     outermost first, from the temporary of the level before it. Each
     temporary has the type its read gives, and is written back where it
     was read from, at the same key. The write back uses those
     temporaries and keys and reads none again.
  3. A compound assignment into such a place, `book.rows[1].qty += by`,
     evaluates its keys and reads its levels once as well: the read of
     the innermost place from its temporary is the left operand of `+`,
     and the write back is of the same temporaries (EXPR-18).
  4. A key that is a connection may stand at any level.
  5. Where a level read is an entry the dictionary or the list has not,
     core's IDX-7 says what is added.

  Accepted illustration, complete module:

  ```hgl
  module examples.composition_nested_places

  struct Level { qty: f64 }

  struct Book {
      top: Level
      name: str
  }

  fn requoted(book: Book, qty: f64) -> Book {
      var next = book
      next.top.qty = qty
      return next
  }

  fn bumped(book: Book, by: f64) -> Book {
      var next = book
      next.top.qty += by
      return next
  }

  test nested {
      assert eval requoted(book: [Book(top: Level(qty: 1.0), name: "a")], qty: [5.0]) == [Book(top: Level(qty: 5.0), name: "a")]
      assert eval bumped(book: [Book(top: Level(qty: 1.0), name: "a")], by: [2.0]) == [Book(top: Level(qty: 3.0), name: "a")]
  }
  ```

  `next.top.qty = qty` evaluates `qty` and then is `var top = next.top`,
  `top.qty = qty` and `next.top = top`: one read and two writes.

  Accepted illustration, complete module, with the assignment written
  out by hand:

  ```hgl
  module examples.composition_nested_keys

  struct Level { qty: f64 }

  fn requoted(books: dict<str, list<Level>>, symbol: str, at: i64, qty: f64) -> dict<str, list<Level>> {
      var next = books
      next[symbol][at].qty = qty
      return next
  }

  fn by_hand(books: dict<str, list<Level>>, symbol: str, at: i64, qty: f64) -> dict<str, list<Level>> {
      var next = books
      var rows: list<Level> = next[symbol]
      var row: Level = rows[at]
      row.qty = qty
      rows[at] = row
      next[symbol] = rows
      return next
  }
  ```

  `by_hand` is what `requoted` does. The read of `next` at `symbol`
  gives `rows`, a `list<Level>` connection, and `at` selects `row`, a
  `Level`, in it. `row` is written back into the list `rows` at `at`,
  and `rows` into the dictionary `next` at `symbol`: two reads and three
  writes, which leave `next` with that one child from `qty` (EXPR-15).

  GEN-21f. **The candidates an assignment selects among.** An assignment
  into a connection can only be answered by a temporal candidate: a
  connection has no storage for a value candidate to change. A place that
  holds an ordinary value binds the value candidate, in a graph too
  (GEN-20b).

  1. An assignment into a connection selects among the temporal
     candidates alone (GEN-5b).
  2. So a type with no temporal candidate for a write on the way rejects
     (`operator.no_candidate`).
  3. A call written by name, `setitem_(next, symbol, price)`, is the
     assignment `next[symbol] = price` and binds as it does, here and in
     value code: a statement, its first argument a place. Either
     spelling takes the same place (EXPR-3), and what the place holds
     selects the candidate for both: the value candidate for an ordinary
     value, in a graph too, and among the temporal ones for a
     connection.

  Accepted illustration, complete module:

  ```hgl
  module examples.composition_write_candidates

  fn marked(book: dict<str, f64>, symbol: str, price: f64) -> dict<str, f64> {
      var next = book
      next[symbol] = price
      return next
  }

  fn placed(row: list<f64>, at: i64, price: f64) -> list<f64> {
      var next = row
      next[at] = price
      return next
  }

  fn weighted(price: f64) -> f64 {
      var weights = [1.0, 2.0]
      weights[0] = 3.0
      return price * weights[0]
  }

  test value_place {
      assert eval weighted(price: [2.0]) == [6.0]
  }
  ```

  In `marked` and `placed` the place is a connection, and each
  assignment selects core's temporal candidate for its type. In
  `weighted` the place holds an ordinary list, so `weights[0] = 3.0`
  binds core's value candidate, in a graph. Written by name,
  `setitem_(next, symbol, price)` in `marked` and
  `setitem_(weights, 0, 3.0)` in `weighted` are the same assignments and
  bind the same candidates (condition 3). Deliberate rejection, bounded
  fragment: with a `Track` that declares a value candidate of `setitem_`
  and no temporal one, `next[at] = price` for a connection `next` of
  `Track` rejects (`operator.no_candidate`).

  GEN-21g. **What core's write candidates leave in the place.** The
  language says that the place is rebound. What it is rebound to, for
  the language's own types, is core's to say.

  1. Core's IDX-7 gives the contract of core's candidates for a
     structural dictionary and a structural list: what the place holds
     for a key or an index that is a connection, what a key that moves
     or is not valid restores, how a list that grows is extended and
     loses positions, an index counted from the end, the bounds of a
     `list<V, N>`, the failure of a write in its cycle, and what the
     [option](#terms) of GEN-20c does.
  2. Core's IDX-7 gives the write into an atomic connection, which has
     no child to rebind: the output of a node that copies the payload
     with one part changed, or constructs it where the type allows.
  3. Core's IDX-7 gives what a write through an entry the dictionary or
     the list has not adds (GEN-21e, condition 5).
  4. A candidate a program declares leaves its `var` what its body does
     (GEN-21c).
  5. Core's IDX-7 gives the write into a connection of a `T?`
     (GEN-21c, condition 7). A null that the original holds is no
     payload, as a V published after a null is applied as to a V that
     is not valid (TYPE-9). The place is what the original and the
     value assigned hold in the cycle, and holds nothing over from an
     earlier one. It holds a null exactly while the original holds one
     and the child written is not valid: a valid value written under a
     null leaves that child alone valid, and no null. A list or a
     dictionary that holds a null is written as one that has published
     none. While a key or an index that is a connection is not valid
     nothing is written, and the place holds what the original does,
     its null too. An index outside a `list<V, N>?` fails as one
     outside a `list<V, N>` does.

  Accepted illustration, a fragment; the option's name and values are
  proposed (GEN-26). Conformance planned:

  ```hgl
  struct Quote {
      bid: f64
      ask: f64
  }

  fn rebid(quote: atomic<Quote>, price: f64) -> atomic<Quote> {
      var next = quote
      next.bid = price                                            # a node: the payload, its `bid` from `price`
      return next
  }

  fn marked(book: dict<str, f64>, symbol: str, price: f64) -> dict<str, f64> {
      var next = book
      next[symbol] = price                                        # setitem_: `next` is rebound
      return next
  }

  fn placed(row: list<f64>, at: i64, price: f64) -> list<f64> {
      var next = row
      setitem_{outside: .skip}(next, at, price)                   # `next[at] = price`, under the option
      return next
  }
  ```

  As core's IDX-7 has it: for `book` holding `{"a": 1.0}`, `symbol`
  ticking `"a"` then `"b"` and `price` holding `9.0`, `marked` gives
  `{"a": 9.0}` and then `{"a": 1.0, "b": 9.0}`. For `row` holding
  `[1.0, 2.0]`, `price` holding `9.0` and `at` ticking 1, then -2, then
  -3, `placed` gives `[1.0, 9.0]`, `[9.0, 2.0]` and then `[1.0, 2.0]`;
  with `next[at] = price` in its place, the third cycle fails with
  `value.index_out_of_range`. With `at` ticking 5 and then 3, either
  gives six positions and then four. `rebid` gives nothing until `quote`
  and `price` are valid: a `Quote` is not constructed from `bid` alone.
  In GEN-21c's `rebid_through`, where `quote` is a connection of
  `Quote?`, `next` holds in each cycle (condition 5):

  | `quote` holds | `price` holds | `next` holds |
  | --- | --- | --- |
  | `Quote(bid: 1.0, ask: 3.0)` | 5.0 | `bid` 5.0 and `ask` 3.0 |
  | `Quote(bid: 1.0, ask: 3.0)` | Not valid | `ask` 3.0 alone |
  | A null | 5.0 | `bid` 5.0 alone, and no null |
  | A null | Not valid | The null |
  | Not valid | 5.0 | `bid` 5.0 alone |
  | Not valid | Not valid | Not valid |

  So a null that `quote` publishes while `price` holds 5.0 leaves `bid`
  alone valid. Core's chapter carries the full contract and the
  remaining observations.

  GEN-21h. **A slice.** Where the elements a slice takes are known when the
  graph is built, a slice of a connection of a tuple or a fixed-size list is
  those children put together, and makes no node. Any other slice that is
  given a connection, as `x`, an end or the step, is the lifted call of
  `slice` (GEN-19f, FN-6).

  Accepted illustration, complete module. Conformance planned:

  ```hgl
  module examples.composition_slice

  fn last_two(xs: list<i64, 3>) -> list<i64, 2> => xs[-2:]

  fn before(xs: list<i64>, n: i64) -> list<i64> => xs[:n]

  test slice {
      assert eval last_two(xs: [[1, 2, 3], delta<list<i64, 3>>(updated: {0: 9})]) == [[2, 3], _]
      assert eval before(xs: [[1, 2, 3], _], n: [_, 2]) == [_, [1, 2]]
  }
  ```

  `last_two` puts two children together, and does not tick with the first.
  `before` is the lifted call, and waits for its end.

  1. The table says which it is, and when it ticks or is called. It holds of a
     call by name too, where `closed` counts with `a`, `b` and `c` in the
     first two rows.

  | `x` | `a`, `b` and `c` | The slice | When |
  | --- | --- | --- | --- |
  | A connection of a tuple or a `list<V, N>` | Compile-time constants (GEN-8c) | The children taken, as `(x[1], x[2])` or `[x[1], x[2]]` written out (EXPR-8, EXPR-9): a tuple, or a `list<V, M>` | It ticks when one of those children does |
  | A connection of a `list<V, N>` | Ordinary values fixed when the graph is built, not all of them such constants | The children taken, a `list<V>` with no size, as of a loop (EXPR-17) | It ticks when one of those children does |
  | A connection of a `list<V, N>` | One is a connection | The lifted call, of the list whole: a `list<V>` | The call is made when `x`, an end or the step ticks |
  | A connection of a `list<V>`, an `atomic`, a `str`, a `bytes` or a window | Any | The lifted call | The call is made when `x`, an end or the step ticks |
  | An ordinary value of any type but a tuple | One is a connection | The lifted call | The call is made when an end or the step ticks |

  2. **Of a tuple.** A tuple's are compile-time constants there too, an
     ordinary tuple's among them: a connection rejects
     (`connection.as_constant`), and another value that is none
     (`tuple.index`).
  3. **Through a `T?`.** The first two rows select through a `T?` as an index
     does (TIME-9). The lifted call takes no connection of a `T?` or a
     `result` (`type.mismatch`, ERR-12, ERR-15).
  4. **What the call waits for.** `x` is supplied as FN-11 says.
     - In brackets, a begin, an end or a step that is written as a connection
       of a type with no `?` must be valid before the call is made, whatever
       `x` is: neither the parameter's default nor its null stands in for it.
       So `xs[:n]` waits for an `n: i64`, and `"abc"[m:n]` for both of its
       ends.
     - An end of `i64?` that is not valid is a null, the row's own end, as
       FN-11 has it, and `xs[:not_null(n)]` is the form that waits.
     - A step of `i64?` rejects (`type.mismatch`, ERR-12).
  5. **By name.** `slice` called by name and lifted follows FN-11 alone, which
     has the last two of condition 4 as well. So it and the brackets can be
     two nodes (FN-3). A temporal candidate of a program's own type says
     itself what it waits for.
  6. **A step of 0**, where the slice is core's (GEN-19f, condition 1), fails
     with `numeric.out_of_range` (EXPR-35): in the second row the graph as it
     is built, and where the call is lifted the node in that cycle. For any
     other type its candidate decides.
  7. **No child taken.** Where a slice of the first two rows takes no child,
     it is what is written out with no entry, `()` or an empty list of `x`'s
     element type, wired as a constant (FN-3). It is valid, and publishes
     once, when the graph starts, whatever `x` holds.
  8. **What the call publishes** is as FN-6 and TIME-7 have it: an equal `str`
     is a tick, and an empty list after an empty list is none.

  Accepted illustration, complete module. Conformance planned:

  ```hgl
  module examples.composition_slices

  fn turned(price: f64, name: str) -> tuple<str, f64> => (price, name)[::-1]

  fn every(xs: list<i64>, by: i64) -> list<i64> => xs[::by]

  fn before_any(xs: list<i64>, n: i64? = null) -> list<i64> => xs[:n]

  fn between(m: i64, n: i64) -> str => "abc"[m:n]

  fn none_left(row: tuple<i64>) -> tuple<> => row[1:]

  fn nothing(xs: list<i64>) -> list<i64> => xs[:0]

  test slices {
      assert eval turned(price: [1.0], name: ["a"]) == [("a", 1.0)]
      assert eval every(xs: [[1, 2, 3], _], by: [_, 2]) == [_, [1, 3]]
      assert eval before_any(xs: [[1, 2, 3], _, _], n: [_, _, 2]) == [[1, 2, 3], _, [1, 2]]
      assert eval before_any(xs: [[1, 2, 3]]) == [[1, 2, 3]]
      assert eval between(m: [1, _], n: [_, 2]) == [_, "b"]
      assert eval none_left(row: [_, (1,)]) == [(), _]
      assert eval nothing(xs: [[1], [2]]) == [[], _]
  }
  ```

  - `every` waits for the step, and `between` for both of its ends.
    `before_any`, whose end may be null, does not wait.
  - `none_left` takes no child, and is `()` from the start.
  - `nothing` is called twice, and its second empty list is no tick.

  Bounded fragment, with `xs` a connection of `list<i64>`: `[xs[1], xs[2]]`
  ticks with those two children alone, where the call that is `xs[1:3]` is
  made each time the list ticks.

  Deliberate rejection, bounded:
  `fn f(xs: list<i64, 3>) -> list<i64> => xs[:2]`, whose slice is a
  `list<i64, 2>` (`type.mismatch`), as the loop `[for i in 0..<2: xs[i]]` is
  there.
- **GEN-22.** Proposed: the rejection of a candidate that declares a
  fixed parameter where its operator declares a pack (GEN-6a,
  condition 1) has the code `impl.pack`, in the category `operator`.
  Its primary location is the candidate parameter's name.
- **GEN-23.** Proposed: three rejections of a candidate share the code
  `impl.parameter`, in the category `operator`: of one that writes for a
  parameter a type that is not the one its operator gives it (GEN-6b,
  condition 1); of one that leaves out a `const` or a `var` its
  operator states (GEN-6c, condition 1); and of one that does not
  declare a parameter that it must take by its name: a type parameter of
  that name (GEN-6k, condition 2), or, where the operator's declaration
  determines no kind, a type or a value parameter of it (GEN-6k,
  condition 6). The primary location of the first two is the candidate
  parameter's name, and of the third the candidate's name; its message
  names the parameter that is missing.
- **GEN-24.** Proposed: three rejections of a test of a requirement
  share the code `requires.cycle`, in the category `constraint`: of one
  that comes to a repeat with a negation on the way (GEN-16e,
  condition 1); of one where a requirement tested on the way to a repeat
  holds with the candidate left out and does not hold with it counted
  (GEN-16f, condition 2); and of one where a requirement tested on the
  way to a repeat through `field_types` holds with the repeat left out
  and does not hold with it counted (GEN-10g, condition 2). Each is only
  where the answer of the test needs the repeat (GEN-15b). The primary
  location of each is the call or the requirement that began the whole
  test.
- **GEN-25.** Proposed: a modifier stands before a type argument of an
  operator requirement (GEN-16g) and nowhere else: before an argument of
  a constraint predicate, `associative(var f)`, or before what is no
  type, a category or a set, it rejects.
- **GEN-26.** Proposed: of the option that core's candidates of
  `setitem_` for a list declare (GEN-20c, condition 1), its name,
  `outside`, its kind (GEN-6), and its values, `.fail`, the default, and
  `.skip`, which core's declaration settles.
- **GEN-27.** Proposed: the parameter names of `setitem_` and of
  `setattr_` that an illustration of GEN-20 or of GEN-21 writes, which
  core's declarations settle.
- **GEN-28.** Proposed: the rejection of a type pack's name written as a
  type argument outside an [expansion](#terms) (GEN-10d, condition 5)
  has the code `pack.unexpanded`, in the category `type`. Its primary
  location is the name.
- **GEN-29.** Proposed: a call, or a function or an [operator](#terms)
  given with its [generic arguments](#terms), may write an
  [expansion](#terms) among them, to give the callee's type pack the
  types of the caller's.

  1. Among the generic arguments of a call, or of a function or an
     operator given with them, an expansion is written for the callee's
     type pack alone: each [generic parameter](#terms) the callee
     declares before its pack takes one argument that is no expansion,
     and an expansion that stands for a parameter that is no type pack
     rejects where it is written (`generic.argument_count`), at its
     `...`.
  2. Such a list writes the callee's pack whole (GEN-8), the expansion's
     types among whatever others the list writes for it, whatever number
     the caller's pack holds: where that is none and the list writes no
     other, the callee's pack is empty and is not left to the arguments.

  GEN-29a. **Judged where the caller is declared.** Such a call is
  checked once, in the caller's body, for every pack the caller may be
  given, and no [instance](#terms) checks it again.

  1. The call is judged where the body is declared (GEN-7, D1), and its
     expansion gives an instance nothing more to judge.
  2. The caller's pack stands there for types, and for a number of them,
     of which the `requires` and its cardinality say all that is known,
     as a type parameter stands for a type, and what the callee asks of
     its pack holds for every such pack or the call rejects there.
  3. The arguments the call writes out for the callee's pack, a pack
     given with `...` aside (FN-19; GEN-7, I6), are as many as the
     callee's pack holds, the types the list writes for it beside the
     expansion counted with the caller's, for every pack the caller's
     `requires` and cardinality together admit: an argument beyond the
     least number the callee's pack may so hold rejects, at that
     argument, and fewer than the greatest reject at the call's closing
     parenthesis (`pack.cardinality`).
  4. The only facts read for this check are the caller's declared
     cardinality and a positive conjunct equating `tuple<...Us>` with an
     explicitly written tuple (GEN-3); any other `requires`
     [condition](#terms), an `each` included, supplies no pack number or
     element types here.
  5. A call that no pack makes right rejects there too (GEN-7,
     condition 5). A pack given with `...` whose type pack is the one
     the list expands gives as many arguments as the expansion writes
     types, whatever the pack holds: `f<...Us>(1, ...xs)` with
     `xs: ...Us` gives the callee's pack one more than it holds, and
     rejects (`pack.cardinality`), at `1` where `Us` may hold none
     (condition 3).

  Proposed illustration, bounded fragment:

  ```hgl
  const fn echo<...Ts>(value: tuple<...Ts>) -> tuple<...Ts> => value
  const fn f<...Ts>(items: ...Ts) -> i64 => 1

  const fn relay<...Us>(xs: tuple<...Us>) -> i64 {
      let same = echo<...Us>(xs)
      return 1
  }
  ```

  `echo<...Us>(xs)` is admitted, `xs` being the tuple of the callee's
  pack. `f<...Us>(1)` in that body rejects where `relay` is declared, at
  `1`, whatever a call of `relay` gives: a `Us` may hold none. In a
  `relay` that states `requires tuple<...Us> == tuple<i64, str>`, every
  `Us` is `i64` and `str`, whatever its cardinality alone admits, and
  `f<...Us>(1, "a")` is admitted. In a
  `const fn pass<...Us>(xs: ...Us) -> i64`, `f<...Us>(...xs)` is
  admitted and `f<...Us>(1, ...xs)` rejects where `pass` is declared,
  at `1` (condition 5). In a `pass` that declares `...Us{1:*}`, a `Us`
  holds at least one, so `1` fits, and the rejection is at `...xs`.
- **GEN-30.** Proposed: what follows the `...` of an [expansion](#terms)
  may be a pattern, a type that names the pack. The expansion is then
  that pattern once for each type the pack holds: for a `Ts` of `i64`
  and `str`, `tuple<...list<Ts>>` is `tuple<list<i64>, list<str>>`.

  1. What follows the `...` is a pattern, as `endpoint<As>` is in a
     parameter's `...endpoint<As>` (FN-8): a type that names one type
     pack of the declaration, once or more, where a type is written in
     it, and the expansion is the pattern once for each type the pack
     holds, that type where the name is.
  2. A pack that an expansion written inside the pattern names is that
     expansion's and none of the pattern's, so `...tuple<...Ts>` names
     none.
  3. The pattern's pack is the first it names, in the order the pattern
     is written, whatever order the packs are declared in, and the name
     of another pack after it in the pattern stands as it does outside
     an expansion and rejects as there: `tuple<...Pair<As, Bs>>` at `Bs`
     (`pack.unexpanded`), in a declaration of `<...Bs, ...As>` too.
  4. An expansion among type arguments whose pattern names no type pack
     of the declaration, `tuple<...i64>` or `tuple<...tuple<...Ts>>`,
     rejects (`pack.undeclared`), at its `...`.
- **GEN-31.** Proposed: a type that writes an [expansion](#terms) is
  matched as any other type is, and the match binds a pack that nothing has
  resolved: `tuple<bool, ...Ts>` matched with `tuple<bool, i64, str>`
  binds `Ts` to `i64` and `str`, and `tuple<...list<Ts>>` matched with
  `tuple<list<i64>, list<str>>` binds it to the same.

  1. A type that writes an expansion is matched part for part as any
     other is (GEN-2), with the type a place expects of a result, with
     the value a field is given in a construction, and with an argument,
     and the match binds an unresolved pack through its expansion.
  2. The other arguments of the expansion's list, an expansion of a
     resolved pack counted as the types it holds, are matched from the
     front and from the back, and the pack is the types between them, in
     their order, each matched with the pattern where the expansion has
     one.
  3. Two expansions of unresolved packs in one list fix no split and
     bind neither, `tuple<...As, ...Bs>`, and a call that nothing else
     resolves them for rejects (`generic.unresolved`, GEN-8).
- **GEN-32.** Proposed: an [expansion](#terms) among type arguments
  gives a pack's types and none of its keys: for `kwargs: ...{Ks}` given
  `size: 2, side: "bid"`, `tuple<...Ks>` is `tuple<i64, str>`. A
  [named pack](#terms) or a function type gives a pack names for its
  keys, and an entry with no name keeps its position as its key.

  1. An expansion among type arguments gives the pack's types in the
     pack's order and none of its keys (GEN-17), so of a pack that holds
     its entries under names, a named pack's (FN-8) or a function's
     parameters, it is the types alone.
  2. Binding a pack through an expansion decides its types, and so their
     number, in order, and no key.
  3. A named pack, `...{Ks}` (FN-8), or a function type, `fn(...{Ps})`
     (GEN-17), of the declaration gives the pack its keys, whether it is
     matched before the expansion or after it (GEN-2).
  4. Matched after, it is checked against the types the expansion
     decided, as against a pack the call writes (GEN-8): a named pack
     given an entry more or fewer rejects (`pack.cardinality`), one
     given an entry of another type rejects (`type.mismatch`), and a
     function whose parameters are not of those types, in that order,
     does not fit the function type (FN-17). Of a named pack that shares a
     function's type pack, the names are tested first
     ([FN-8e](functions-and-phases.md#rules), conditions 2 and 3): one that
     is missing rejects with `argument.missing`, and one that the function
     has not with `argument.unknown`, neither with `pack.cardinality`.
  5. An entry that neither gives a name keeps its position as its key
     (GEN-17).
  6. The form in braces, `...{Ks}`, which gives each entry under its
     name where names are taken, in a named pack and in a function type
     (FN-8, GEN-17), is no type argument, since none is given by name:
     `tuple<...{Ks}>` rejects where it is parsed
     (`syntax.expected_token`).

  Proposed illustration, deliberate rejections, bounded fragment, with
  `const fn first(a: i64, b: i64) -> bool => a < b` and
  `const fn paired<...Ks>(pair: tuple<...Ks>, f: const fn(...{Ks}) -> bool, kwargs: ...{Ks}) -> bool => f(...kwargs)`:
  `paired((1, 2), first, a: 1)` gives no `b` (`argument.missing`), and
  `paired((1, 2), first, a: 1, b: 2, c: 3)` rejects at `c`
  (`argument.unknown`, condition 4). Conformance planned.
- **GEN-33.** Proposed: the rejection of a constant index outside a
  `list<V, N>`, or outside the payload of an `atomic<list<V, N>>`, read
  (EXPR-7) or assigned (EXPR-7; GEN-20c; core's IDX-7), whatever
  [option](#terms) the call gives, has the code `list.index`, in the
  category `type`. Its primary location is the index.
- **GEN-34.** Proposed: a [membership](#terms) may give alternatives for
  how an argument's type relates to its parameter's,
  `As[arg] in {Ps[arg], list<Ps[arg], N>}`. Where nothing else has
  resolved the parameter's type, the alternatives supply candidate
  types for it, and the call takes its one best interpretation.

  1. Where nothing else has resolved a parameter's type, a membership
     that gives alternatives for how its argument's type relates to it,
     `As[arg] in {Ps[arg], list<Ps[arg], N>}`, standing as a positive
     conjunct or as the body of an `each` that does (GEN-10), supplies
     candidate types for that parameter.
  2. Alternatives are compared as GEN-12 compares
     [candidates](#terms), with a
     structure more specific than a bare variable.
  3. Alternatives are tested against the argument, known parameter and
     result types (GEN-2, FN-17), and shared bindings across the call.
  4. Where a more specific choice contradicts those types, the next
     most specific compatible choice is considered.
  5. A matching alternative that gives no binding supplies no type by
     itself. An alternative that names more than one unresolved type
     supplies none (GEN-3c). While it could still fit the argument, the
     membership supplies nothing. A generic value parameter that is
     unresolved, the `N` of `list<Ps[arg], N>`, is not counted: the
     alternative supplies the type, and the rest of the `requires`
     binds the value or leaves it unresolved.
  6. The call must have a unique best compatible interpretation.
  7. Equally specific or incomparable best interpretations with
     different bindings or whole and member choices are ambiguous,
     regardless of declaration order. Such a membership supplies
     nothing: the parameter stays unresolved (`generic.unresolved`; of
     an operator, `operator.no_candidate`, GEN-3c), and the report
     names the alternatives.
  8. Given a type that names a generic parameter of the declaration the
     call stands in, an alternative supplies a type only where no more
     specific alternative fits a type that parameter may stand for
     (GEN-7).

  Proposed illustration, bounded fragment, for the membership above: a
  `list<i64, 2>` argument first supplies `i64` for `Ps[arg]`. If a
  known type excludes that choice, the bare alternative can supply
  `list<i64, 2>` instead. An `i64` fits only the bare alternative.
  Under `A in {dict<P, Q>}` a `dict<i64, str>` supplies neither `P` nor
  `Q`, and under `A in {dict<P, Q>} && Q == str` the equality binds `Q`
  and the alternative then supplies `P`, whichever is written first
  (condition 5). Under `A in {P, list<P, N>}` with nothing else to
  bind `N`, a `list<i64, 2>` supplies `i64` for `P`, and `N` stays
  unresolved (`generic.unresolved`): a size is not counted, and the
  membership does not bind it. Under
  `A in {dict<P, str>, dict<i64, P>}` a `dict<i64, str>` fits both
  alike, and `P` stays unresolved (condition 7). In a body whose own
  parameter is `V`, under `S in {P, list<P, 2>}`: an `x: V` of which
  nothing is stated supplies nothing, since `V` may be a
  `list<i64, 2>`; an `x: list<V, 2>` supplies `V`; and where the body
  states `requires V in {i64, f64}`, an `x: V` supplies `V`, no listed
  type being a list (condition 8).
- **GEN-35.** Proposed: the types GEN-34 resolves are what a function
  given bare is resolved by, an [operator](#terms) or a generic function
  given with no types written (FN-17).

  1. The types so resolved are those the call's other arguments give the
     parameters of a function given bare (FN-17): they select an
     operator's [candidate](#terms), and a generic function takes its
     [generic arguments](#terms) from them.
  2. An alternative that names `strip_null(Ps[arg])` supplies no type
     where `Ps[arg]` is not resolved (GEN-3d), so a function given bare,
     an operator or a generic function, resolves through the
     alternatives that remain (FN-17).
- **GEN-36.** Proposed: in a `requires`, `a != b` is `!(a == b)`, and
  binds nothing.
- **GEN-37.** Proposed: the rejection of a candidate of `getattr_` or of
  `setattr_`, declared outside core's mandatory module, that writes a
  type in GEN-19 condition 6 or a native type, or the `T?` or the
  `result` of one, as its first parameter's type (GEN-19, condition 6; GEN-19c;
  GEN-19e; GEN-20, condition 4) has the code
  `impl.member`, in the category `operator`. Its primary location is
  that parameter's type. Core's own candidates for these types never
  have it.
- **GEN-38.** Proposed: the rejection of a candidate of `getitem_` or of
  `setitem_`, declared outside core's mandatory module, that writes a
  type in GEN-19 condition 7, or of `slice` that writes one of those but
  a dictionary, or the `T?` or the `result` of one, as
  its first parameter's type (GEN-19d; GEN-19e; GEN-19f; GEN-20, condition 4)
  has the code `impl.index`, in the category `operator`. Its primary
  location is that parameter's type. Core's own candidates for these
  types never have it.
- **GEN-39.** A `dispatch` is a name with a signature whose
  implementation is chosen while the program runs, by the struct that
  the value of its first parameter has. An [operator](#terms) chooses
  where a call is compiled, by the types that the call is written with.
  This rule says what a dispatch declares, which
  [candidates](#terms) it has, how one is chosen, and what a call does.

  Accepted illustration, complete module:

  ```hgl
  module examples.dispatch_worth

  abstract struct Instrument { id: str }

  struct Share : Instrument {}

  abstract struct Derivative : Instrument { strike: f64 }

  struct Option : Derivative {}

  struct Future : Derivative {}

  dispatch worth(what: atomic<Instrument>, spot: f64) -> f64 {
      return spot
  }

  impl fn worth(what: atomic<Derivative>, spot: f64) -> f64 => spot - what.strike

  fn book(what: atomic<Instrument>, spot: f64) -> f64 => worth(what, spot)

  test chosen {
      assert eval book(
          what: [Share(id: "a"), _, Option(id: "b", strike: 2.0)], spot: [5.0, 6.0, _]
      ) == [5.0, 6.0, 4.0]
  }
  ```

  `book` does not know which instrument it is given. A `Share` has no
  candidate and takes the block. In the third cycle an `Option` comes,
  and the candidate for its parent `Derivative` takes the place of the
  block in that cycle.

  | Case | Rejects or fails with | Sub-rule |
  | --- | --- | --- |
  | The declaration, its selector and its block | `dispatch.selector` | GEN-39a |
  | The candidates | `impl.parameter`, `impl.default`, `impl.role` | GEN-39b |
  | Which candidate a struct takes | `operator.ambiguous` | GEN-39c |
  | What must be covered | `impl.missing` | GEN-39d |
  | What a call does while the program runs | | GEN-39e |
  | A struct that the program does not know | `impl.unmatched` | GEN-39f |
  | A call again on a part | `dispatch.recursive`, `graph.instance_limit` | GEN-39g |

  GEN-42 gives these codes, but `operator.ambiguous` (GEN-5) and
  `impl.parameter`, which GEN-23 proposes.

  GEN-39a. **The declaration.** A dispatch is declared as a graph is,
  with `dispatch` in place of `fn`, and may leave the body out. It has at
  least one parameter, and the first is its *selector*.

  1. The selector's type is `atomic<S>`, for an abstract struct S: a whole
     value carries the struct that it is, and a connection of S itself
     leaves nothing to choose while the program runs, since its struct is
     settled where the graph is built (TIME-9a). Any other type rejects
     at the selector's name (`dispatch.selector`). For S itself the message
     advises `atomic<S>`. What is to be chosen by any other, the `atomic` of
     a concrete struct, an `atomic<S?>`, an `i64`, a type parameter or a
     pack, is an operator. A `const`, a `var` or a `ref` on the selector
     rejects there with the same code, and so does a dispatch with no
     parameter, at its own name.
  2. The body, where it is written, is the *default block*. It is a graph
     or a node, as a function's body is, and it takes the selector as
     `atomic<S>`.
  3. The other parameters, the configuration (FN-18), the generic
     parameters, the `requires` and the result are those of a graph
     function. There may be any number of other parameters, and no result.
  4. A dispatch is private unless it is exported (UNIT-3). It is
     imported, called and given as a function (FN-17) as a graph function
     of its signature is. So a call of it in a value function or a
     runtime body rejects (`call.role`). A call is matched against the
     declaration alone: its generic arguments, what it may leave out and
     the type of its result are settled there, whichever candidate the
     struct takes. A connection of S itself, or of a struct that inherits
     from it, rejects as in any call (`type.mismatch`, EXPR-5). A graph
     that holds one of a `Share` gives it on whole by a node,
     `fn whole(held: Share) -> atomic<Share> { when all_valid(held) { return held } }`.
     An ordinary value is wired whole, as the `atomic` of its type (GEN-5d).
  5. A module or a named test (TST-1) declares it. Its name is bound as
     a function's is, and no other declaration takes that name (UNIT-5).

  Deliberate rejections, bounded fragment, with the structs of
  `examples.dispatch_worth` ([GEN-39](#rules)), each at the name `what`
  (`dispatch.selector`): `dispatch a(what: Instrument) -> f64`,
  `dispatch b(what: atomic<Share>) -> f64`,
  `dispatch c(what: atomic<Instrument?>) -> f64` and
  `dispatch d<T>(what: atomic<T>) -> f64`. Conformance planned.

  GEN-39b. **The candidates.** An `impl fn` that names a dispatch
  (GEN-4a) is a candidate of it. What GEN-4b to GEN-4d and GEN-6 say of an
  operator's candidate holds of it, but for the selector, and for GEN-6f,
  since a call is matched against the declaration (GEN-39a, condition 4).

  1. A candidate takes the selector as the `atomic` of a struct that
     inherits from S, concrete or abstract: `atomic<Option>`,
     `atomic<Derivative>`.
  2. Or as `atomic<T>`, for a type parameter T that its `requires` bounds: by
     `T is Derivative` (GEN-3e), with one such struct written out, its
     generic arguments with it, or by `T in {Share, Option}`, with such
     structs alone. That stands alone, or as one of the parts that `&&`
     joins, beside a requirement of an operator on T, say. In an `||` or
     under a `!` it bounds nothing: in place of
     `T is Derivative || T is Share` one writes two candidates.
  3. S itself is the default block's. A candidate that takes the
     selector as `atomic<S>`, or as `atomic<T>` where nothing so bounds T,
     rejects (`impl.default`), beside a block and without one. One with
     `T is S` is such a candidate, also with `!(T == S)` beside it, since
     no value is of the type S itself. It would cover every
     struct, and so switch off what GEN-39d asks for, from any module.
  4. Any other type rejects (`impl.parameter`): `any`, a type with a
     `?`, the `atomic` of a struct that does not inherit from S, and each
     type without the `atomic`, a plain `Option` or T.
  5. An `impl const fn` rejects (`impl.role`), whatever it takes the
     selector as. A value function asks `what is Option` (EXPR-34).
  6. Its options are those that the dispatch declares, since a call does not
     know which candidate it gets. One that declares another rejects
     (`impl.parameter`). An option that is a generic value parameter chooses,
     by the `requires` of the candidates (GEN-6e), and no other does. A
     candidate that leaves such an option out is for every value of it. The
     default of an option that chooses is the dispatch's. A candidate that
     writes one rejects (`impl.parameter`).
  7. For the same reason it asks no more of any other parameter than the
     dispatch does. One that states a `const` which the dispatch does not, or
     takes a nullable parameter as required, rejects (`impl.parameter`). So
     does one whose `requires` reads a function that it is given,
     `associative(f)` (GEN-18), unless the `requires` of the dispatch states
     the same. To choose by a law, the dispatch declares an option whose
     default reads it (GEN-18a).
  8. Each of these rejects where the candidate is declared, whether or not
     anything calls the dispatch.

  Accepted declaration fragment, and deliberate rejections, bounded, with
  the structs of `examples.dispatch_worth` ([GEN-39](#rules)). Conformance
  planned:

  ```hgl
  dispatch label(what: atomic<Instrument>) -> str { return what.id }

  impl fn label(what: atomic<Derivative>) -> str => "derivative"

  impl fn label<T>(what: atomic<T>) -> str requires T in {Share, Future} => "listed"

  # expect-error(operator, "impl.default")
  impl fn label(what: atomic<Instrument>) -> str => "all"

  # expect-error(operator, "impl.default")
  impl fn label<T>(what: atomic<T>) -> str requires T is Instrument => "all"

  # expect-error(operator, "impl.default")
  impl fn label<T>(what: atomic<T>) -> str requires T is Instrument && !(T == Instrument) => "all"

  # expect-error(operator, "impl.default")
  impl fn label<T>(what: atomic<T>) -> str requires T is Derivative || T is Share => "either"

  # expect-error(operator, "impl.parameter")
  impl fn label(what: any) -> str => "any"

  # expect-error(operator, "impl.parameter")
  impl fn label(what: Option) -> str => "by child"

  # expect-error(operator, "impl.role")
  impl const fn label(what: Option) -> str => "value"

  dispatch quoted<const live: bool = true>(
      what: atomic<Instrument>, spot: f64, floor: f64? = null
  ) -> f64? {
      return spot
  }

  impl fn quoted<const live: bool>(what: atomic<Option>, spot: f64, floor: f64?) -> f64
      requires live => spot

  # expect-error(operator, "impl.parameter")
  impl fn quoted<const live: bool = false>(what: atomic<Share>, spot: f64, floor: f64?) -> f64
      requires live => spot

  # expect-error(operator, "impl.parameter")
  impl fn quoted(what: atomic<Future>, spot: f64, floor: f64?, digits: i64 = 2) -> f64 => spot

  # expect-error(operator, "impl.parameter")
  impl fn quoted(what: atomic<Future>, const spot: f64, floor: f64?) -> f64 => spot

  # expect-error(operator, "impl.parameter")
  impl fn quoted(what: atomic<Future>, spot: f64, floor: f64) -> f64 => floor
  ```

  The candidate of `quoted` for an `Option` gives an `f64`, and a call still
  gives the `f64?` that the dispatch declares. The last four write a default
  for an option that chooses, declare an option of their own, and ask for a
  constant and for a floor, which a call need not give.

  GEN-39c. **Which candidate a struct takes.** The struct is a concrete
  one, C. The choice is made for C, and for the generic arguments of the
  call.

  1. A candidate takes C where the type inside the `atomic` that it writes is
     C or a parent of C at any depth, or a type parameter that C may be, and
     where it is for the generic arguments of the call: those that it writes
     in place of the dispatch's generic parameters (GEN-6b), and those that
     its `requires` admits.
  2. One that takes C as its own type goes before one that takes it as a
     parent: C itself before a type parameter, and a type parameter
     before each parent.
  3. Of two parents the nearer goes first: the one that inherits from the
     other. Of two that write the same generic struct, the one that writes an
     argument goes before one that has a type parameter there (GEN-5n).
  4. Where no candidate takes C, the default block does.
  5. Only the selector's type ranks. A `requires`, or a type written for
     another generic parameter, says only whether the candidate takes C.
  6. Where two candidates are left, the choice is ambiguous
     (`operator.ambiguous`): two parents of which neither inherits from
     the other, one generic struct where each writes an argument that the
     other does not, or one type, or a type parameter, written twice, where
     both are for the generic arguments of the call. It rejects where GEN-39d
     judges the dispatch, beside a block too.
  7. What a call *can choose* is settled where the program is compiled.
     Where its argument is the `atomic` of a concrete struct, that is what
     this struct takes. Where it is that of an abstract one, it is each
     candidate that a struct of the program (GEN-39d, condition 1) inheriting
     from it takes, and the block, where there is one. The block is among them
     also where each of these structs has a candidate, since it takes a struct
     that the program does not know (GEN-39f).

  Of the `label` that [GEN-39b](#rules) declares, a `Share` and a `Future`
  take the candidate with a list, a `Future` though another takes its
  parent. An `Option` takes the candidate for `Derivative`. Any other
  instrument takes the block. With a `struct Listed<A> : Instrument`, a
  candidate for `Listed<i64>` goes before one for `Listed<A>`.

  GEN-39d. **What must be covered.** A dispatch without a default block
  covers every struct that the program could give it. Where one has no
  candidate, the program is rejected where it is compiled.

  1. The structs are the concrete ones that inherit from S in the modules
     of the program, exported or not: the module that is run or tested, and
     those it imports, at any depth. A generic one counts with each set of
     generic arguments that the program uses. Whether a value of one is ever
     made does not matter.
  2. Each takes a candidate by GEN-39c. The program rejects for those that
     take none (`impl.missing`), in one report that names the dispatch, the
     generic arguments that it is judged for, where it has any, and each of
     these structs. So a struct that some module adds later rejects the
     program until a candidate takes it.
  3. With a block none is missing.
  4. A dispatch is judged where the program calls it, for each set of
     generic arguments by itself, an option that is a generic value parameter
     among them. What a call gives to a `const` parameter, in the
     configuration or as a function makes no difference: a `requires` names
     no `const` parameter, and reads of a function only what the dispatch
     itself states (GEN-39b, condition 7).
  5. The program calls what is called, at any depth, by the function that
     its run statement takes (UNIT-14), or that an `eval` or a `run` of a
     test takes, and in the body of each adaptor that is bound for it
     (SVC-11, item 7). A function given as an argument (FN-17) counts as
     called where it is given, a dispatch among them, and so does a dispatch
     that the `eval` or the `run` takes itself. A call counts in all that a
     call of a dispatch can choose (GEN-39c, condition 7), and in each
     branch that is checked, that of an ordinary `if` too which wiring would
     leave out. A branch that CTRL-16 does not compose is not checked.
     The report is at the name of that function or dispatch, or of the
     adaptor in its `bind`.
  6. So a library can leave the candidates for the structs that a module
     of another project declares to that project's modules (GEN-4d), and
     still run the tests that do not call the dispatch. An application
     declares no candidate (UNIT-14): a struct that needs one of its own
     stands in a module.
  7. A struct that a named test declares is one of that test's programs
     alone. A candidate that a test declares counts in every test of its
     module (TST-1).

  Accepted illustration and deliberate rejection, complete module.
  Conformance planned:

  ```hgl
  module examples.dispatch_covered

  abstract struct Instrument { id: str }

  struct Share : Instrument {}

  dispatch fee(what: atomic<Instrument>, spot: f64) -> f64

  impl fn fee(what: atomic<Share>, spot: f64) -> f64 => spot / 100.0

  dispatch uncalled(what: atomic<Instrument>) -> str

  fn charged(what: atomic<Instrument>, spot: f64) -> f64 => fee(what, spot)

  fn charged_if(what: atomic<Instrument>, spot: f64, const on: bool) -> f64 {
      if on { return fee(what, spot) }
      return spot
  }

  fn charged_all(whats: dict<str, atomic<Instrument>>, spots: dict<str, f64>) -> dict<str, f64> =>
      map(charged, whats, spots)

  test covered {
      assert eval charged(what: [Share(id: "a")], spot: [100.0]) == [1.0]
  }

  test one_more {
      struct Bond : Instrument { rate: f64 }
      # expect-error(operator, "impl.missing")
      assert eval charged(what: [Share(id: "a")], spot: [100.0]) == [1.0]
      # expect-error(operator, "impl.missing")
      assert eval charged_if{on: false}(what: [Share(id: "a")], spot: [100.0]) == [100.0]
      # expect-error(operator, "impl.missing")
      assert eval charged_all(whats: [{"x": Share(id: "a")}], spots: [{"x": 100.0}]) == [{"x": 1.0}]
  }
  ```

  In `covered` the only instrument is a `Share`. `one_more` declares a
  `Bond`, which no candidate of `fee` takes. Nothing calls `uncalled`, so
  it is not judged. `charged_if` rejects with `on: false` too: wiring would
  leave the call of `fee` out, but its branch is checked. `charged_all` gives
  `charged` to `map`, which counts as a call of it.

  Accepted illustration and deliberate rejection, complete module, a
  dispatch with a generic parameter of its own. Conformance planned:

  ```hgl
  module examples.dispatch_generic

  abstract struct Instrument { id: str }

  struct Share : Instrument {}

  dispatch quote<T>(what: atomic<Instrument>) -> T

  impl fn quote(what: atomic<Share>) -> f64 => 1.0

  impl fn quote(what: atomic<Share>) -> i64 => 1

  fn number(what: atomic<Instrument>) -> f64 => quote(what)

  fn count(what: atomic<Instrument>) -> i64 => quote(what)

  fn text(what: atomic<Instrument>) -> str => quote(what)

  test quoted {
      assert eval number(what: [Share(id: "a")]) == [1.0]
      assert eval count(what: [Share(id: "a")]) == [1]
  }

  test no_text {
      # expect-error(operator, "impl.missing")
      assert eval text(what: [Share(id: "a")]) == ["1"]
  }
  ```

  Both candidates take a `Share`, each for a T of its own, so no call is
  ambiguous. None is for a `str`: the report names `quote`, that T and
  `Share`. Bounded fragment, with the structs of
  `examples.dispatch_generic` ([GEN-39d](#rules)): for
  `dispatch pair<T>(what: atomic<Instrument>, v: T) -> str`, the candidates
  `pair(what: atomic<Share>, v: i64)` and
  `pair<T>(what: atomic<Share>, v: T)` are both for an `i64`, and a call with
  one is ambiguous (`operator.ambiguous`), where an operator selects the first
  (GEN-5n). A `requires !(T == i64)` on the second parts them.

  GEN-39e. **What a call does.** Where the selector's argument is the
  `atomic` of an abstract struct, the call is a temporal `switch` (CTRL-2,
  CTRL-13) whose selector is the candidate, or the block, that the struct of
  the argument's value takes. Where the argument is the `atomic` of a
  concrete struct, the call is a plain one.

  1. While the choice stays the same, the graph that it started goes on
     with its state: when the value changes, and also when its struct does,
     as from an `Option` to a `Future` that both take the candidate for
     `Derivative`. A candidate with a type parameter is another choice for
     each struct.
  2. Another choice stops that graph and starts its own fresh, in the same
     cycle, with its inputs as they stand (CTRL-2). The result is that of
     the new graph, and is not valid until it gives one (CTRL-13).
  3. While the selector has no value, no graph runs, and the result is not
     valid. When the value returns, the graph starts fresh.
  4. The graph has the selector as the type that its candidate writes: the
     same connection, no copy.
  5. A plain call, one on a round aside (GEN-39g), is of the candidate, or
     the block, that the concrete struct takes. Nothing is chosen while the
     program runs: its graph starts with the graph that calls it, before the
     selector has a value, and keeps its state when the value is lost.
  6. Two calls that choose while the program runs have a graph each, equal
     ones too, as two `switch`es have (FN-3).
  7. Wiring evaluates the graphs that a call can choose (GEN-39c, condition
     7) once for each call, before the run, as the cases of a `switch` (FN-3),
     but for a call on a round (GEN-39g, condition 6). The order among them is
     not defined, since they may stand in several modules. Where two of them
     put a value under one key of `global_state` there (FN-9), either may be
     the one that stays.

  Accepted illustration, complete module. Conformance planned:

  ```hgl
  module examples.dispatch_state

  abstract struct Instrument { id: str }

  struct Share : Instrument {}

  abstract struct Derivative : Instrument { strike: f64 }

  struct Option : Derivative {}

  struct Future : Derivative {}

  dispatch runs(what: atomic<Instrument>, spot: f64) -> i64 {
      state count: i64 = 0
      when valid(spot) {
          count += 1
          return count
      }
  }

  impl fn runs(what: atomic<Derivative>, spot: f64) -> i64 {
      state count: i64 = 10
      when valid(spot) {
          count += 1
          return count
      }
  }

  fn any_kind(what: atomic<Instrument>, spot: f64) -> i64 => runs(what, spot)

  fn a_share(what: atomic<Share>, spot: f64) -> i64 => runs(what, spot)

  test state_goes_on {
      let a = Share(id: "a")
      let b = Share(id: "b")
      let c = Option(id: "c", strike: 1.0)
      let d = Future(id: "d", strike: 2.0)
      assert eval any_kind(what: [a, _, b, c, d, a], spot: [1.0, 2.0, _, _, _, _]) == [
          1, 2, 3, 11, 12, 1,
      ]
  }

  test before_a_value {
      let a = Share(id: "a")
      assert eval any_kind(what: [_, a], spot: [1.0, 2.0]) == [_, 1]
      assert eval a_share(what: [_, a], spot: [1.0, 2.0]) == [1, 2]
  }
  ```

  In `state_goes_on` the block counts on from `a` to `b`. The `Option`
  starts the candidate, which counts on when a `Future` follows. The last
  `Share` starts the block again, from nothing. In `before_a_value`
  nothing runs for `any_kind` until there is an instrument, and `a_share`
  counts from the first cycle.

  GEN-39f. **A struct that the program does not know.** GEN-39d leaves out
  only a struct that the program does not know, as a value from another
  process may have one: no module of the program declares it, or it is a
  generic one with generic arguments that the program does not use (GEN-13c).

  1. With a block, the block takes it.
  2. Without one, the call fails in that cycle (`impl.unmatched`), and the
     message names the dispatch and the struct. It is a failure as any
     other: it ends the run, or the part that a `capture` holds (ERR-7).
  3. An author who wants a failure while the program runs for a struct
     that it does know, in place of a rejection, writes a block that
     raises.

  Accepted declaration fragment, bounded, with the structs of
  `examples.dispatch_worth` ([GEN-39](#rules)): a block that raises. The
  node reads an `err` as its `f64` (ERR-5). Conformance planned:

  ```hgl
  errors { "priced.no_price" }

  const fn no_price(id: str) -> result<f64, error> =>
      err(error(message: "no price for this kind", code: "priced.no_price"))

  dispatch priced(what: atomic<Instrument>, spot: f64) -> f64 {
      when valid(what) { return no_price(what.id) }
  }
  ```

  GEN-39g. **A call again on a part.** A candidate may call its own dispatch
  on a part of its selector: an option on the instrument under it, a basket on
  each of its legs. A value is finite, so this ends. Any other way back
  rejects.

  Accepted illustration, bounded fragment, a named test in the module
  `examples.dispatch_parts` ([GEN-39g](#rules)). Conformance planned:

  ```hgl
  test again {
      let option = Option(id: "b", strike: 2.0, on: Share(id: "a"))
      assert eval book(what: [option], spot: [5.0]) == [3.0]
  }
  ```

  The candidate for an `Option` gives
  `worth(not_null(what.on), spot) - what.strike`: it calls `worth` again on
  `what.on`, a part of its own selector. That part is a `Share`, which
  takes the block: 5.0, less the strike.

  1. **A part.** A part of the selector is a field, an entry or a position of
     it, at any depth. A key or an index may be a connection. It is a part
     also:
     - Through a `let`, a null test or `not_null`
     - As the value that a `for` over the selector or over a part gives
       (CTRL-15)
     - As the child of a part that core's `map` gives its function (CTRL-7)
  2. **Where calls lead.** Calls lead from a graph, a candidate or a block to
     those that it calls, and a call of a dispatch to all that it can choose
     (GEN-39c, condition 7).
     - So it leads to the block too, which a struct that the program does not
       know takes.
     - A call counts in the branches that GEN-39d, condition 5, counts.
     - A function given as an argument counts as called where it is given.
  3. **What is allowed on a round.** A call of a dispatch that leads back to
     where it stands is *on a round*.
     - It must stand in the body of a candidate or a block, a branch, a loop,
       a `capture` and an anonymous function there among it, and its selector
       must be a part of that one's own.
     - Any other on a round rejects where the program is compiled, at the call
       (`dispatch.recursive`): it could go round for ever within one cycle.
     - So does one in an ordinary `if` that would end it,
       `worth{depth: depth - 1}(what, spot)`: the same selector takes the same
       candidate, and nothing but the condition ends that.
     - A dispatch given as a function shows no selector there, so on a round
       it rejects too. An anonymous function that calls it on a part, as that
       of the `map` in `examples.dispatch_basket` ([GEN-39g](#rules)), shows
       one.
  4. A call on a round is always a `switch` of GEN-39e, with a concrete struct
     too.
  5. A call of a dispatch is none of those that FN-3 counts to find a graph
     that always calls itself.
  6. **What is laid out.** For each call that leads into a round from outside
     it, wiring lays out all that this call and those on the round can choose,
     a block among it, once for each set of generic arguments, ordinary
     arguments and functions that they give. Two calls from outside share no
     layout.
     - A call on a part that gives on what it was given adds nothing to lay
       out. One that changes them on the way,
       `worth{depth: depth - 1}(what.on)`, adds a layout each time.
     - An implementation bounds their number, and wiring fails where they pass
       the bound, at the call that passes it (`graph.instance_limit`). An
       ordinary `if` can end them (CTRL-1).
     - So the bound is for calls on a part, and for a `mesh` (GEN-40): any
       other call on a round has rejected by condition 3.
     - The bound of FN-3 on graph calls inside one another counts afresh in
       each layout.
     - Generic arguments that change without end reject where the program is
       compiled (`generic.instance_limit`, GEN-13d).
  7. **The type of a part.** A part that is given on is an `atomic` itself.
     - **A field.** Read from an `atomic`, as the selector is, `on: Share` is
       an `atomic<Share>` (EXPR-7), as `on: atomic<Share>` is, and
       `on: atomic<Instrument?>` is an `atomic` once `not_null` has taken its
       `?` off.
     - **An entry or a position** has the type that its collection holds, as
       the table has it.

     | The field that holds them | One of them |
     | --- | --- |
     | `legs: dict<str, atomic<Instrument>>` | Is given on as it stands, also in a basket that is an instrument itself (TYPE-6), as in `examples.options` ([GEN-39g](#rules)) |
     | `legs: atomic<dict<str, Instrument>>` | Is an `Instrument`, which the call rejects (`type.mismatch`) |
     | `legs: atomic<dict<str, Leg>>` | Is a `Leg`, whose fields have the types that they declare: an `of: atomic<Instrument?>` is given on, as in `examples.dispatch_basket` ([GEN-39g](#rules)), and an `on: Share` is rejected |

  Accepted illustration, complete module. Conformance planned:

  ```hgl
  module examples.dispatch_parts

  abstract struct Instrument { id: str }

  struct Share : Instrument {}

  struct Option : Instrument {
      strike: f64
      on: atomic<Instrument?> = null
  }

  struct Warrant : Instrument { on: atomic<Share> }

  dispatch worth(what: atomic<Instrument>, spot: f64) -> f64 {
      return spot
  }

  fn share_worth(leg: atomic<Share>, spot: f64) -> f64 => worth(leg, spot)

  impl fn worth(what: atomic<Option>, spot: f64) -> f64 =>
      worth(not_null(what.on), spot) - what.strike

  impl fn worth(what: atomic<Warrant>, spot: f64) -> f64 => share_worth(what.on, spot) / 10.0

  fn book(what: atomic<Instrument>, spot: f64) -> f64 => worth(what, spot)

  test parts {
      let share = Share(id: "a")
      let option = Option(id: "b", strike: 2.0, on: share)
      let on_option = Option(id: "c", strike: 1.0, on: option)
      let warrant = Warrant(id: "d", on: share)
      assert eval book(what: [on_option], spot: [5.0, 6.0]) == [2.0, 3.0]
      assert eval book(what: [warrant], spot: [5.0]) == [0.5]
  }
  ```

  `on_option` is worth what the option under it is, 5.0 less 2.0, less its own
  strike. The call of `worth` in `share_worth` stands in no candidate and is
  accepted: a `Share` takes the block, which calls nothing, so no round leads
  through it.

  Deliberate rejection, bounded fragment, a named test in the module
  `examples.dispatch_parts` ([GEN-39g](#rules)). Conformance planned:

  ```hgl
  test by_helper {
      struct Future : Instrument { on: atomic<Instrument?> = null }
      # expect-error(operator, "dispatch.recursive")
      fn leg_worth(leg: atomic<Instrument>, spot: f64) -> f64 => worth(leg, spot)
      impl fn worth(what: atomic<Future>, spot: f64) -> f64 => leg_worth(not_null(what.on), spot)
      assert eval book(what: [Future(id: "e", on: Share(id: "a"))], spot: [5.0]) == [5.0]
  }
  ```

  The call of `worth` in `leg_worth` is on a round and stands in no candidate:
  somebody could give `leg_worth` the future itself.

  Deliberate rejection, bounded fragment, a named test in the module
  `examples.dispatch_covered` ([GEN-39d](#rules)), whose one instrument is a
  `Share`. Conformance planned:

  ```hgl
  test by_block {
      # expect-error(operator, "dispatch.recursive")
      dispatch named(what: atomic<Instrument>) -> str => named(what)
      impl fn named(what: atomic<Share>) -> str => what.id
      fn shown(what: atomic<Instrument>) -> str => named(what)
      assert eval shown(what: [Share(id: "a")]) == ["a"]
  }
  ```

  Each struct of the program has a candidate, and the block is on a round
  still: one that the program does not know takes the block, which would call
  itself without end.

  Accepted illustration, complete module, a basket of instruments that is one
  itself. Conformance planned:

  ```hgl
  module examples.dispatch_basket

  abstract struct Instrument { id: str }

  struct Share : Instrument {}

  struct Option : Instrument {
      strike: f64
      on: atomic<Instrument?> = null
  }

  struct Leg {
      qty: f64
      of: atomic<Instrument?> = null
  }

  struct Basket : Instrument { legs: atomic<dict<str, Leg>> }

  const fn ids(legs: dict<str, Leg>) -> dict<str, bool> {
      var held: dict<str, bool> = {:}
      for key, leg in legs { held[key] = true }
      return held
  }

  dispatch worth(what: atomic<Instrument>, spot: f64) -> f64 {
      return spot
  }

  impl fn worth(what: atomic<Option>, spot: f64) -> f64 =>
      worth(not_null(what.on), spot) - what.strike

  impl fn worth(what: atomic<Basket>, spot: f64) -> f64 {
      let each = map(
          fn(key: str, held: bool) =>
              worth(not_null(what.legs[key].of), spot) * what.legs[key].qty,
          ids(what.legs)
      )
      return reduce(add_, each, 0.0)
  }

  fn book(what: atomic<Instrument>, spot: f64) -> f64 => worth(what, spot)

  test basket {
      let share = Share(id: "a")
      let option = Option(id: "b", strike: 2.0, on: share)
      let legs = {"a": Leg(qty: 2.0, of: share), "b": Leg(qty: 1.0, of: option)}
      let basket = Basket(id: "c", legs: legs)
      assert eval book(what: [option, basket], spot: [5.0, _]) == [3.0, 13.0]
  }
  ```

  The option is worth 5.0 less its strike. The basket holds two of the share
  and one of that option, 10.0 and 3.0. `what.legs[key]` is a `Leg`, as the
  dictionary holds, and its `of` is a part, whichever key the `map` gives.

  Accepted illustration, two complete modules, one of which adds an
  option and a basket of its own to a library's instruments. Conformance
  planned:

  ```hgl
  module examples.instruments

  export abstract struct Instrument { id: str }

  export struct Share : Instrument {}

  export dispatch worth(what: atomic<Instrument>, spot: f64) -> f64

  impl fn worth(what: atomic<Share>, spot: f64) -> f64 => spot

  export fn book(what: atomic<Instrument>, spot: f64) -> f64 => worth(what, spot)

  test shares {
      assert eval book(what: [Share(id: "a")], spot: [5.0]) == [5.0]
  }
  ```

  ```hgl
  module examples.options

  use examples.instruments as lib
  use examples.instruments::{worth}

  struct Option : lib::Instrument {
      strike: f64
      on: atomic<lib::Instrument?> = null
  }

  struct Basket : lib::Instrument { legs: dict<str, atomic<lib::Instrument>> }

  impl fn worth(what: atomic<Option>, spot: f64) -> f64 =>
      worth(not_null(what.on), spot) - what.strike

  impl fn worth(what: atomic<Basket>, spot: f64) -> f64 {
      let each = map(fn(leg: atomic<lib::Instrument>) => worth(leg, spot), what.legs)
      return reduce(add_, each, 0.0)
  }

  test from_outside {
      let share = lib::Share(id: "a")
      let option = Option(id: "b", strike: 2.0, on: share)
      let basket = Basket(id: "c", legs: {"a": share, "b": option})
      assert eval lib::book(what: [option, basket], spot: [5.0, _]) == [3.0, 8.0]
  }
  ```

  - `examples.instruments` knows of no option and no basket: to it an
    `atomic<Instrument>` is one whole value.
  - In the program of `from_outside` its `book` takes the candidates of
    `examples.options` too (GEN-39d), and they go back into `worth` on a part,
    whichever module declares the struct that the part has.
  - An `Option` may hold a `Basket`, since `on` names their common parent
    inside an `atomic` (TYPE-6).
  - `what.legs` is the dictionary that the field declares (EXPR-7), and each
    `leg` that the `map` gives is a part: the basket is worth 5.0 and 3.0.
- **GEN-40.** A `mesh` (MESH-1) chooses an implementation for the
  key of each member as a `dispatch` does for the struct of its selector. It
  has a default block or none, and an `impl fn` that names it is a candidate
  of it. The parameter of a candidate has `key_parts` only in a set's element
  or a dictionary's key, and that of a dispatch has none. GEN-39b, GEN-39c,
  GEN-39d and GEN-39f hold of a mesh, its key in place of the selector, but
  for what the table says.

  | | `dispatch` | `mesh` |
  | --- | --- | --- |
  | Chosen by | The first of its parameters | Its one parameter, the key |
  | Of a type | The `atomic` of an abstract struct | Of any key: one atomic argument with no `?`, whose value type is one that a set is written with (SVC-42), with the parts of a key or without, `atomic<Instrument> with key {type, .id}` (TYPE-25) |
  | Chosen when | The struct of the selector changes | The member is made: a key never changes |
  | Where the key is not the `atomic` of an abstract struct | Rejects | Its type chooses nothing, and generic arguments still do, by the conditions of this rule |
  | A struct that the program does not know, and no block | The call fails | The member fails as it is made. No `capture` in it holds that, and the run ends |
  | A call again | GEN-39g | An implementation may ask by any key (MESH-3). A call of a mesh ends the search of GEN-39g, condition 2 |

  Its instances, by generic arguments, options and path (MESH-9), have the
  bound of GEN-39g, condition 6, and the same code, `graph.instance_limit`,
  at the ask that passes the bound.

  Two values of one key ask for one member. The member has the value that
  asked first, for as long as it lives (TYPE-25, condition 4), and that
  value's struct chooses its candidate. Where two ask first in one cycle,
  as two members of a `map` may, one of them counts, and which is not
  said. A candidate writes the key as an `atomic` alone, and does not
  repeat the parts. With no `type` among them, a `Share` and an `Option`
  of one `id` are one member, priced as the one that asked first. So a
  mesh whose key names parts but not `type`, and that has a candidate for
  a struct below its key's, is warned of (`mesh.key_struct`), at the key.

  Where the key is not the `atomic` of an abstract struct, each candidate takes
  it as the mesh declares it, without the key's parts (TYPE-25, condition
  7), and is for the generic arguments that it writes or that its `requires`
  admits: of `mesh quote<T>(id: str) -> result<T, error>` there may be one
  for `f64` and one for `i64`. An option in braces, as `rate` of
  `mesh price{rate: f64 = 0.01}(id: str) -> result<f64, error>`, makes
  instances and chooses nothing (GEN-39b, condition 6).

  1. One candidate at most is for each set of generic arguments that the
     program calls the mesh with. A set that two are for rejects
     (`operator.ambiguous`), beside a block too, as one for `f64` and one with
     `T in {f64, i64}` do for the `f64`.
  2. Without a block, a set that has none, as a `str` for the T of `quote`,
     rejects (`impl.missing`), and the report names it. So a library can leave
     to a module of another project a set that names a type of that
     project's own (GEN-4d). Both are judged as in GEN-39d.
  3. A block takes each set that has none. A candidate beside it that
     restricts nothing is the block's, and rejects where it is declared
     (`impl.default`), at its name.

  But for `dispatch.selector` and `dispatch.recursive`, the codes of GEN-42
  hold of a mesh too, each at the same place: `impl.default`, `impl.role` for
  an `impl const fn` that names a mesh, `impl.missing`, and `impl.unmatched`
  for a member whose key holds a struct that the program does not know, where
  there is no block. That member fails as it is made.

  Accepted illustration, bounded fragment, with the structs of
  `examples.dispatch_worth` ([GEN-39](#rules)), whose `strike` is an `f64`
  and so no part of a key (TYPE-1), and a
  `subscribe spot_of(id: str) -> f64`:

  ```hgl
  mesh price(what: atomic<Instrument> with key {type, .id}) -> result<f64, error> {
      return ok(spot_of(what.id))
  }

  impl fn price(what: atomic<Derivative>) -> result<f64, error> =>
      ok(spot_of(what.id) - what.strike)
  ```

  The member for a `Share` runs the block, and the member for an `Option`
  the candidate. Conformance planned.
- **GEN-41.** Of two candidates of an operator that take an
  argument as a parent of its struct, R6 (GEN-5n) prefers the nearer: the
  struct that inherits from the other is the more specific, alone and
  inside a type, as in `atomic<Flat>` and `atomic<Shape>`. Two parents of
  which neither inherits from the other stay equal. R5 goes first, so a
  candidate for the struct itself still wins. A call that another
  parameter would decide if the two parents were equal can change too.

  Accepted illustration, complete module:

  ```hgl
  module examples.nearest_parent

  abstract struct Shape { name: str }

  abstract struct Flat : Shape { sides: i64 }

  struct Square : Flat {}

  struct Round : Shape {}

  operator kind<T>(value: T) -> str

  impl const fn kind(value: Shape) -> str => "shape"
  impl const fn kind(value: Flat) -> str => "flat"

  test nearest {
      assert kind(Round(name: "a")) == "shape"
      assert kind(Square(name: "b", sides: 4)) == "flat"
  }
  ```

  Both candidates take a `Square` as a parent of it, and `Flat` inherits
  from `Shape`.

  Since unrelated parents are equal, three or more candidates can outrank
  one another in a circle, each at another parameter. Outranking that is
  part of a circle prefers nobody: R6 discards no candidate for it. Where
  the steps leave more than one, the call is ambiguous
  (`operator.ambiguous`, GEN-5), in whatever order the candidates are
  declared.

  Deliberate rejection, complete module. Conformance planned:

  ```hgl
  module examples.parent_circle

  abstract struct XFar {}
  abstract struct XNear : XFar {}
  abstract struct XOther {}
  struct X : XNear, XOther {}

  abstract struct YFar {}
  abstract struct YNear : YFar {}
  abstract struct YOther {}
  struct Y : YNear, YOther {}

  abstract struct ZFar {}
  abstract struct ZNear : ZFar {}
  abstract struct ZOther {}
  struct Z : ZNear, ZOther {}

  operator placed<A, B, C>(a: A, b: B, c: C) -> str

  impl const fn placed(a: XNear, b: YOther, c: ZFar) -> str => "first"
  impl const fn placed(a: XFar, b: YNear, c: ZOther) -> str => "second"
  impl const fn placed(a: XOther, b: YFar, c: ZNear) -> str => "third"

  test circle {
      # expect-error(operator, "operator.ambiguous")
      assert placed(X(), Y(), Z()) == "first"
  }
  ```

  Each candidate widens all three arguments, so R5 leaves them all. The
  first outranks the second at `a`, the second the third at `b`, and the
  third the first at `c`; at the other two parameters each pair is equal.
  R6 discards none, and no later step parts them.

  A parent written out goes before one with a generic parameter in it
  (GEN-5n, condition 1), also where that one is the nearer. Bounded
  fragment, with the `Shape` of `examples.nearest_parent`
  ([GEN-41](#rules)): with `abstract struct Sided<A> : Shape { sides: A }`
  and `struct Tile : Sided<i64> {}`, a `Tile` selects a candidate for
  `Shape` before one for `Sided<A>`. GEN-39c orders two parents in the same
  way but for that: a dispatch takes the nearer there too.
- **GEN-42.** The codes of GEN-39, each of category
  `operator` but the last two, which are execution codes.

  | Code | Where |
  | --- | --- |
  | `dispatch.selector` | GEN-39a, condition 1; the selector's name, or the dispatch's where it has no parameter |
  | `impl.default` | GEN-39b, condition 3; the candidate parameter's name |
  | `impl.role` | GEN-39b, condition 5; the candidate's name |
  | `impl.missing` | GEN-39d, condition 2; the name of the function or the dispatch that the run statement, the `eval` or the `run` takes, or of the adaptor in its `bind` |
  | `dispatch.recursive` | GEN-39g, condition 3; the call's name |
  | `impl.unmatched` | GEN-39f, condition 2 |
  | `graph.instance_limit` | GEN-39g, condition 6; the call that passes the bound, as the graph is built |

  GEN-39b, conditions 4, 6 and 7, have the code that GEN-23 proposes,
  `impl.parameter`.
- **GEN-43.** A program defines the comparison of its type with a
  candidate of `compare_`, the call that `<=>` is (EXPR-11), and with
  nothing else. `eq_`, `ne_`, `lt_`, `le_`, `gt_` and `ge_` are closed:
  their candidates are core's.

  1. An `impl` of one of the six, declared outside core's mandatory module
     (UNIT-11), rejects where it is declared: a value and a temporal
     candidate, a native one and one of a test too, whatever its parameter
     types and options are, a generic one included. The report names
     `compare_`. GEN-46 proposes the code.
  2. No other operator is closed so. GEN-19 and GEN-20 close `getattr_`,
     `setattr_`, `getitem_`, `setitem_` and `slice` for some types alone,
     and GEN-4d says who may declare a candidate of any operator.
  3. The six are ordinary operators otherwise: called by their signs
     (EXPR-19) or by name, given where a function is expected (FN-17), and
     named in a `requires` (GEN-16).

  Accepted illustration, complete module; core's
  [OPS-3](https://github.com/hhenson/hgl_core/blob/main/spec/scalar-operators.md#contract)
  declares `CmpResult` and its members. Conformance planned:

  ```hgl
  module examples.closed_comparisons

  struct Version {
      major: i64
      minor: i64
  }

  impl const fn compare_(lhs: Version, rhs: Version) -> CmpResult =>
      if lhs.major == rhs.major { lhs.minor <=> rhs.minor } else { lhs.major <=> rhs.major }

  const fn least<T>(a: T, b: T) -> T requires lt_(T, T) -> bool =>
      if b < a { b } else { a }

  const fn holds<T>(f: const fn(T, T) -> bool, a: T, b: T) -> bool => f(a, b)

  test closed_comparisons {
      let old = Version(major: 1, minor: 9)
      let new = Version(major: 2, minor: 0)
      assert old < new
      assert old != new
      assert ge_(new, old)
      assert holds(lt_, old, new)
      assert least(new, old) == old
  }
  ```

  The one candidate gives a `Version` all seven comparisons. Deliberate
  rejections, bounded fragment with the `Version` of
  `examples.closed_comparisons` ([GEN-43](#rules)), each where it is
  declared (condition 1; GEN-46 proposes the code):

  ```hgl
  impl const fn lt_(lhs: Version, rhs: Version) -> bool => lhs.major < rhs.major
  impl fn eq_(lhs: Version, rhs: Version) -> bool => lhs.major == rhs.major
  impl const fn ne_<T>(lhs: list<T>, rhs: list<T>) -> bool => true
  native impl const fn gt_(lhs: Version, rhs: Version) -> bool
  ```
- **GEN-44.** A candidate of `compare_` can state in its declaration that
  its type has no order. GEN-45 proposes how it is written. Then `<`, `<=`,
  `>` and `>=` of that type reject, by sign, by name and as a function
  given; `==`, `!=` and `<=>` are not affected.

  1. The statement is read from the declaration alone. The body of a
     candidate, one that gives `.unordered` for some values among them,
     never says that its type has no order.
  2. It is of the type, and not of a call: neither the options that a
     comparison gives nor the place where it stands changes it.
  3. A `requires` asks for an order with `lt_(T, T) -> bool`, or with
     another of the four that the body uses. It does not hold of a type
     with no order (GEN-16). `eq_(T, T) -> bool` and
     `compare_(T, T) -> CmpResult` ask for none.

  GEN-44a. **The order test.** Each candidate of `lt_`, `le_`, `gt_` and
  `ge_` is tested on its own at A6 (GEN-5), for a call and for a
  requirement alike.

  1. L and R are the types of the two operands, each found in three steps,
     in this order, for a value and for a temporal candidate alike. The
     candidate's widenings, its making a success and its wiring into an
     `atomic` (GEN-5d) are no part of them: two `Firm`s stay `Firm`s at a
     candidate for their parent.

     - *Own type.* The table gives it, whether the operand is a connection
       or not.
     - *Read.* Where the candidate reads a T of that type, it is T.
     - *Plain form.* In what is then left, each `atomic<S>` is its S and
       each window the list it reads as, at the depths at which GEN-5d has
       lifting pass them. A type with neither stays as it is.

     | Operand | Own type |
     | --- | --- |
     | A constructor | The struct that it names, with the generic arguments it resolves to at the candidate: `Ring(size: 1, item: 5)` is a `Ring<i64>` |
     | A tuple or a collection written out | The type that its entries' own types give it, and the parameter's where they give none: `(a,)` is a `tuple<atomic<Firm>>` for a connection `a` of an `atomic<Firm>`, and its plain form a `tuple<Firm>` |
     | A number or a `.member`, which has no type of its own | The parameter's type |
     | What is written as a conversion | The type converted to |
     | Any other expression | Its type |
     | In a requirement, or of an operator given as a function | The type that the requirement writes, or that the function type gives the parameter |

  2. The candidates of `compare_` that take L and R are found, temporal and
     value candidates together, wherever the comparison stands, GEN-16b
     aside. For each, in this order:

     - The types of its two parameters are put in the plain form as they are
       declared, before any generic parameter is bound: `dict<str, atomic<T>>`
       is `dict<str, T>`.
     - L and R are taken by these, as a requirement `compare_(L, R)` with no
       option takes types (GEN-16c, GEN-16h), and bind its generic
       parameters (GEN-11): T is `Firm` for a `dict<str, Firm>`.
     - Its `requires` is tested with these generic arguments, and with no
       others. A repeat (GEN-16d) is the same candidate with the same types
       in the plain form.

     Of those that take L and R and whose `requires` holds, R5 and R6, on
     the same plain forms, leave the most specific, and no other step ranks
     them. GEN-48 proposes what the others say of the type.
  3. The test holds where each of those left has an order: it states
     nothing, or states a requirement that its order rests on (GEN-45),
     which holds with the generic arguments bound. It fails where one
     states that it has none, or a requirement that does not hold. So a
     type with a value and a temporal candidate has no order where either
     has none. Where none is left, the test holds, and whether the
     comparison has a candidate is for its other conditions.
  4. The test follows the operator's `requires` and the candidate's own,
     joined to them by `&&` (GEN-15b, condition 5), and is no part of
     either. It has no negation of its own. GEN-47 proposes what a repeat
     of it gives.
  5. It is a condition on a type: at R3 a candidate that fails it is not
     compared (GEN-5j).

  GEN-44b. **What a comparison with no order rejects with.** GEN-46
  proposes the code.

  1. A call of one of the four, or one given as a function (FN-17d), that
     is left with no candidate has that code where at least one candidate
     passes A1 to A5 and every condition of A6 but the order test, whatever
     excludes the others, A2 among it.
  2. Where none does, it has the code that GEN-5, condition 3, gives:
     GEN-5b's where A2 gives one, or else ERR-5's where a `result` operand
     gives it, and else `operator.no_candidate`, as for
     an option that no candidate declares.
  3. In a generic body, a use whose candidate a call of the declaration
     decides is D2's (GEN-7b, condition 1), also where its operands name no
     generic parameter and an option does. Where the `requires` makes no
     candidate known, the order test among the reasons, the code is
     `operator.no_candidate`. Every other use is judged where the body is
     declared, as outside a generic body (GEN-7, D1).
  4. A requirement that fails for the order test is one that does not hold,
     and has no code of its own (GEN-16, condition 3).

  Proposed illustration, complete module, in the form of GEN-45; core's
  [OPS-3](https://github.com/hhenson/hgl_core/blob/main/spec/scalar-operators.md#contract)
  declares `CmpResult` and its members.
  Conformance planned:

  ```hgl
  module examples.order_test

  abstract struct Party { id: i64 }

  struct Person : Party {}

  struct Firm : Party {}

  impl const fn compare_(a: Party, b: Party) -> CmpResult => a.id <=> b.id

  impl const fn compare_{ordered: false}(a: Firm, b: Firm) -> CmpResult =>
      if a.id == b.id { .equivalent } else { .unordered }

  struct Lot { size: i64 }

  impl const fn compare_(a: Lot, b: Lot) -> CmpResult => a.size <=> b.size

  impl fn compare_{ordered: false}(a: Lot, b: Lot) -> CmpResult => a.size <=> b.size

  impl const fn compare_{ordered: false}(a: dict<str, Firm>, b: dict<str, Firm>) -> CmpResult =>
      if len(a) == len(b) { .equivalent } else { .unordered }

  impl const fn compare_{ordered: false}(a: tuple<Firm>, b: tuple<Firm>) -> CmpResult => a[0] <=> b[0]

  impl const fn compare_<T>(a: dict<str, T>, b: dict<str, T>) -> CmpResult
      requires T in {Lot} => len(a) <=> len(b)

  impl fn compare_<T>{ordered: false}(a: dict<str, atomic<T>>, b: dict<str, atomic<T>>) -> CmpResult
      requires T in {Lot} => len(a) <=> len(b)

  struct Ring<T> {
      size: i64
      item: T
  }

  impl const fn compare_<T>{ordered: false}(a: Ring<T>, b: Ring<T>) -> CmpResult
      requires T in {str} && lt_(Ring<T>, Ring<T>) -> bool => a.size <=> b.size

  struct Crate<T> {
      size: i64
      item: T
  }

  impl const fn compare_<T>{ordered: false, strict: bool = false}(a: Crate<T>, b: Crate<T>) -> CmpResult =>
      if a.size == b.size { .equivalent } else { .unordered }

  impl const fn compare_(a: Crate<i64>, b: Crate<i64>) -> CmpResult => a.size <=> b.size

  test order_test {
      assert Person(id: 1) < Person(id: 2)
      let low: Party = Firm(id: 1)
      let high: Party = Firm(id: 2)
      assert low < high
      assert Lot(size: 1) != Lot(size: 2)
      assert Ring(size: 1, item: 5) < Ring(size: 2, item: 5)
      assert Crate(size: 1, item: 5) < Crate(size: 2, item: 5)
      assert (Crate(size: 1, item: 5) <=>{strict: true} Crate(size: 2, item: 5)) == CmpResult.unordered
  }
  ```

  Core's candidate for a struct by its fields
  ([OPS-14](https://github.com/hhenson/hgl_core/blob/main/spec/scalar-operators.md#contract))
  takes a `Person` as the type it is, so R5 leaves it before the one for a
  `Party`, and it states nothing. `low` and `high` are of the type `Party`,
  which the `let` writes, and the candidate for a `Party` states nothing
  either. For a `Ring<i64>` the `T in {str}` does not hold, so the answer
  does not need the repeat (GEN-15b, condition 2), and core's candidate
  answers alone. A `Crate<i64>` has the order that its own candidate gives
  it. The `<=>` with `strict` selects the generic one, the only one with that
  option, and changes nothing of that (GEN-48).

  Deliberate rejections with `examples.order_test`
  ([GEN-44b](#rules)): each function is a declaration put in the module
  before its test, and each other row an expression put in the test.

  | Written | Rejects with |
  | --- | --- |
  | `Firm(id: 1) < Firm(id: 2)` | The code GEN-46 proposes, `operator.unordered`: the candidate for a `Firm` is the most specific, also where a candidate of `<` would take both as a `Party` |
  | `Lot(size: 1) < Lot(size: 2)` | The same: the temporal candidate states it, though value code never selects that one |
  | `fn lower(a: Lot, b: Lot) -> bool => a < b` | The same |
  | `fn later(a: atomic<Firm>, b: atomic<Firm>) -> bool => a < b` | The same, for a `Firm` |
  | `fn books(a: dict<str, atomic<Firm>>, b: dict<str, atomic<Firm>>) -> bool => a < b` | The same, for a `dict<str, Firm>` |
  | `fn pairs(a: atomic<Firm>, b: atomic<Firm>) -> bool => (a,) < (b,)` | The same, for a `tuple<Firm>` |
  | `fn lots(a: dict<str, atomic<Lot>>, b: dict<str, atomic<Lot>>) -> bool => a < b` | The same, for a `dict<str, Lot>`: both generic candidates take it with T a `Lot`, neither is the more specific, and the temporal one states it |
  | `const fn firms<T>(a: T, b: T) -> bool requires T in {Firm} => a < b` | `operator.no_candidate`, where it is declared (condition 3) |
  | `const fn firm<T>(a: Firm, b: Firm, c: T) -> bool => a < b` | The code GEN-46 proposes, `operator.unordered`, where it is declared (condition 3) |
  | `Ring(size: 1, item: "a") < Ring(size: 2, item: "a")` | The code GEN-24 proposes, `requires.cycle`: the candidate for a `Ring<str>` requires the order that it says the type has not. Left out, the order holds, and counted it does not (GEN-16f, GEN-47) |
  | `Crate(size: 1, item: "a") < Crate(size: 2, item: "a")` | The code GEN-46 proposes, `operator.unordered`: the generic candidate is the most specific |
- **GEN-45.** Proposed: a candidate of `compare_` states what the order of its
  type rests on with an entry `ordered` in the braces after its name and
  generic parameters, the `order_statement` of the
  [function grammar](functions-and-phases.md#grammar).

  | Written | The type has an order |
  | --- | --- |
  | Nothing | Always |
  | `ordered: false` | Never |
  | `ordered: requires lt_(T, T) -> bool` | For the generic arguments with which the requirement holds |

  In `examples.no_order` ([GEN-45](#rules)) the candidate for an `Account`
  has `ordered: false`. An `Account` has an equality and no order: `==` of
  two is accepted, and `<` rejects (GEN-46).

  1. **No parameter.** The entry declares no parameter and no option: the body
     reads no `ordered` by it, and neither a call nor a requirement gives one.
     `ordered: true` is no form of the grammar.
  2. **After `requires`** stands what a `requires` clause admits, of the
     candidate's generic parameters.
     - It binds none, and is tested against the candidates that the
       candidate's own `requires` is (GEN-16b).
     - It is no condition on the candidate: where it does not hold, `==`, `!=`
       and `<=>` of the type stay, and the order test alone fails (GEN-44a).
  3. **A type with parts.** So a candidate for a type with parts asks
     `compare_` of them in its `requires`, and their order in this entry. One
     that asks `lt_` in its `requires` instead takes the equality with the
     order.
  4. **Where it stands.** The entry stands in a candidate of `compare_`, value
     or temporal, native too, and once. In any other declaration, or a second
     time, it rejects (GEN-46). It is no general way to fix a configuration
     parameter: no other operator reads one from a declaration.
  5. **Options beside it.** A candidate with the entry may declare options
     (GEN-6e), beside it in the braces, among its parameters or as generic
     value parameters. The order is of the type and not of a call (GEN-44,
     condition 2), so no option decides it:
     - Each has a default, and neither the candidate's `requires` nor the
       entry names one.
     - A generic parameter that the types of the operands bind is no option
       here.
     - A candidate that fails this rejects, at its `ordered` (GEN-46).
     - So the order test, which gives no option, finds the candidate for every
       type that it takes with one.
  6. **A native candidate.** Its implementation repeats the entry, as it does
     the rest of the signature. One that differs from its declaration in it
     matches none (`native.signature`, NATIVE-2). The language reads the
     declaration's.

  Proposed illustration, complete module; core's
  [OPS-3](https://github.com/hhenson/hgl_core/blob/main/spec/scalar-operators.md#contract)
  declares `CmpResult` and its members. Conformance planned:

  ```hgl
  module examples.no_order

  struct Account {
      number: i64
      owner: str
  }

  impl const fn compare_{ordered: false}(a: Account, b: Account) -> CmpResult =>
      if a.number == b.number { .equivalent } else { .unordered }

  struct Box<T> { item: T }

  impl const fn compare_<T>{ordered: requires lt_(T, T) -> bool}(a: Box<T>, b: Box<T>) -> CmpResult
      requires compare_(T, T) -> CmpResult => a.item <=> b.item

  struct Tree<V> {
      value: V
      children: atomic<list<Tree<V>>> = []
  }

  impl const fn compare_<V>{ordered: requires lt_(V, V) -> bool && lt_(list<Tree<V>>, list<Tree<V>>) -> bool}(
      a: Tree<V>,
      b: Tree<V>,
  ) -> CmpResult
      requires compare_(V, V) -> CmpResult => a.value <=> b.value

  impl const fn compare_<V>{ordered: requires lt_(Tree<V>, Tree<V>) -> bool}(
      a: list<Tree<V>>,
      b: list<Tree<V>>,
  ) -> CmpResult
      requires compare_(Tree<V>, Tree<V>) -> CmpResult => len(a) <=> len(b)

  struct Reading { value: f64 }

  impl const fn compare_{ordered: false, within: f64 = 0.0}(a: Reading, b: Reading) -> CmpResult =>
      if a.value - b.value <= within && b.value - a.value <= within { .equivalent } else { .unordered }

  const fn least<T>(a: T, b: T) -> T requires lt_(T, T) -> bool =>
      if b < a { b } else { a }

  const fn same<T>(a: T, b: T) -> bool requires eq_(T, T) -> bool => a == b

  const fn holds<T>(f: const fn(T, T) -> bool, a: T, b: T) -> bool => f(a, b)

  test no_order {
      let first = Account(number: 1, owner: "a")
      let again = Account(number: 1, owner: "b")
      let other = Account(number: 2, owner: "a")
      assert first == again
      assert first != other
      assert (first <=> other) == CmpResult.unordered
      assert same(first, again)
      assert holds(eq_, first, again)
      assert same(Box(item: first), Box(item: again))
      assert Box(item: 1) < Box(item: 2)
      assert Tree(value: 1) < Tree(value: 2)
      assert Tree(value: first) == Tree(value: again)
      assert Reading(value: 1.0) != Reading(value: 1.25)
      assert (Reading(value: 1.0) <=>{within: 0.5} Reading(value: 1.25)) == CmpResult.equivalent
      assert least(2, 1) == 1
  }
  ```

  A `Tree<i64>` holds a list of itself. Its order asks that of an `i64`,
  which holds, and that of the list, which asks that of the `Tree<i64>`
  again: that repeat holds (GEN-47). A `Tree<Account>` has no
  order, as its `value` has none, and keeps its `==`.

  Deliberate rejections, each an expression put in the test of
  `examples.no_order` ([GEN-45](#rules)), with its `first` and `other`:

  | Expression | Rejects with |
  | --- | --- |
  | `first < other`, `ge_(first, other)` | The code GEN-46 proposes: `operator.unordered` |
  | `holds(lt_, first, other)` | The same, at `lt_` |
  | `Box(item: first) < Box(item: other)` | The same |
  | `Tree(value: first) < Tree(value: other)` | The same |
  | `Reading(value: 1.0) < Reading(value: 2.0)` | The same |
  | `first <{exact: true} other` | `operator.no_candidate`: no candidate declares `exact` (GEN-44b, condition 2) |
  | `least(first, other)` | `requires.unmet` (GEN-16) |

  A body of the first candidate that gives `.less` for some values changes
  none of them. Deliberate rejections, each a declaration put in
  `examples.no_order` ([GEN-45](#rules)), in place of the candidate for an
  `Account` where it is one:

  | Declaration | Rejects with |
  | --- | --- |
  | `impl const fn add_{ordered: false}(a: Account, b: Account) -> Account => a` | The code GEN-46 proposes: `parameter.configuration` |
  | `const fn plain{ordered: false}(a: i64) -> i64 => a` | The same |
  | `impl const fn compare_{ordered: false, exact: bool}(a: Account, b: Account) -> CmpResult => .unordered` | The same: `exact` has no default (condition 5) |
  | `impl const fn compare_<const exact: bool = false>{ordered: false}(a: Account, b: Account) -> CmpResult requires exact => .unordered` | The same: the `requires` names the option `exact` |
  | `impl const fn compare_<const exact: bool = false>{ordered: requires exact}(a: Account, b: Account) -> CmpResult => .unordered` | The same: the entry names it |
  | `impl const fn compare_{ordered: false, ordered: false}(a: Account, b: Account) -> CmpResult => .unordered` | The same, at the second `ordered` |
  | `impl const fn compare_{ordered: true}(a: Account, b: Account) -> CmpResult => .equivalent` | `syntax.expected_token` |
- **GEN-46.** Proposed: the codes of GEN-43 to GEN-45.

  | Code | Category | Where |
  | --- | --- | --- |
  | `impl.closed` | `operator` | GEN-43, condition 1; the candidate's name. It goes before any other fault of the candidate against its operator (GEN-6), and after `application.implementation` (UNIT-16) |
  | `operator.unordered` | `operator` | GEN-44b, condition 1; the operator's symbol or name, where it is called or given. The report names, once each, every candidate of `compare_` that GEN-44a, condition 3, finds with no order for a candidate that GEN-44b, condition 1, counts, and the requirement that does not hold where it states one |
  | `parameter.configuration` | `function-kind` | GEN-45, conditions 4 and 5; the `ordered`, the second where there are two |
- **GEN-47.** Proposed: the order test of two types (GEN-44a) can come back
  to the order test of the same L and R, for whichever of the four
  operators. What the repeat gives turns on the way there.

  1. Through order tests and the requirements that candidates state for
     their order alone, with no `!` on the way, it holds, as a repeat
     through `field_types` does (GEN-10g). So a struct that holds itself and
     has the order of its fields has one where its other fields do: the
     `Tree<i64>` of `examples.no_order` ([GEN-45](#rules)).
  2. Through the `requires` of a candidate of `compare_` that asks one of
     the four, it does not hold, and that candidate is left out (GEN-16d).
     GEN-16f says when the program then rejects: the `Ring<str>` of
     `examples.order_test` ([GEN-44b](#rules)).
  3. With a `!` on the way, GEN-16e applies.
- **GEN-48.** Proposed: a candidate of `compare_` that takes the two types
  and is not among the most specific that the order test leaves (GEN-44a,
  condition 2) says nothing of their order, also where a `<=>` with an option
  selects it. The more specific declaration has said what the order is, for
  every call: the `Crate<i64>` of `examples.order_test`
  ([GEN-44b](#rules)).
- **GEN-49.** Proposed: which types of a candidate's signature let its
  library or project declare it (GEN-4d). An *own type* here is a struct, an
  enum or a native type that this library declares, or this project, its
  libraries included.

  1. An own type counts wherever it stands in the type of a parameter that
     its operator declares, or in the candidate's result: `Bond`,
     `list<Bond>`, `atomic<Bond>`. The result counts so that a type can have
     its own `convert`.
  2. A type parameter in such a place counts where the candidate's
     `requires` holds it to own types: by `T == Bond`, by
     `T is Instrument`, or by `T in {Bond, list<Bond>}`, with an own type in
     each type written there. That stands alone or as one of the parts that
     `&&` joins. In an `||` or under a `!` it holds T to nothing: in place of
     `T == Bond || T == Fund` one writes `T in {Bond, Fund}`.
  3. Nothing else counts: no other type parameter and no type pack, no
     constant, and no [option](#terms), also where the type of the option is
     an own type.

  Proposed illustration, complete module, of another project than
  `examples.price_rule` ([GEN-4d](#rules)). Conformance planned:

  ```hgl
  module examples.fund_prices

  use examples.price_rule::{price}

  struct Fund { units: f64 }

  struct Cash { face: f64 }

  struct Coin { face: f64 }

  struct Note { face: f64 }

  abstract struct Contract { strike: f64 }

  struct Future : Contract {}

  struct Isin { code: str }

  enum Rating { high, low }

  impl const fn price(what: Fund) -> f64 => what.units

  impl const fn price(what: list<Fund>) -> f64 {
      var total = 0.0
      for fund in what { total += fund.units }
      return total
  }

  impl const fn price<T>(what: T) -> f64 requires T == Cash => 1.0

  impl const fn price<T>(what: T) -> f64 requires T in {Coin, Note} => 2.0

  impl const fn price<T>(what: T) -> f64 requires T is Contract => what.strike

  impl const fn convert(value: str) -> Isin => Isin(code: value)

  test own_types {
      assert price(Fund(units: 2.0)) == 2.0
      assert price([Fund(units: 2.0), Fund(units: 3.0)]) == 5.0
      assert price(Cash(face: 9.0)) == 1.0
      assert price(Note(face: 9.0)) == 2.0
      assert price(Future(strike: 4.0)) == 4.0
      assert convert<Isin>("a").code == "a"
  }
  ```

  Proposed illustration, deliberate rejections, bounded fragment, in that
  module, each where it is declared:

  ```hgl
  impl const fn price<T>(what: T) -> f64 => 0.0
  impl const fn price<T>(what: T) -> f64 requires T is Contract || T == f64 => 0.0
  impl const fn price<T>(what: T) -> f64 requires T in {Fund, f64} => 0.0
  impl const fn add_{as_of: Rating = .high}(lhs: f64, rhs: f64) -> f64 => lhs
  ```

  The first holds T to nothing, and the second does not hold it to a
  `Contract`. The third lists an `f64`, which is core's. The fourth names
  `Rating` in an option alone: it would still be a candidate for the `+` of
  two `f64`.
- **GEN-50.** Proposed: the rejection of a candidate that GEN-4d does not
  let its library or project declare has the code `impl.foreign`, in the
  category `operator`. Its primary location is the candidate's name.

  1. The report names the operator, the library or project that declares it,
     and what would make it right: a type of one's own around the value, or
     a function or an operator with a name of its own.
  2. Where `application.implementation` (UNIT-16), `impl.closed` (GEN-46),
     `impl.member` (GEN-37, GEN-51) or
     `impl.index` (GEN-38) applies too, that one is reported and `impl.foreign` is not:
     each rejects whichever project the types are of.
  3. `impl.foreign` goes before any other fault of the candidate against its
     operator (GEN-6), its dispatch (GEN-39b) or its mesh (GEN-40), and is
     then the one reported.
- **GEN-51.** Proposed: a candidate of `getattr_` or of `setattr_`,
  declared outside core's mandatory module, that writes a delta that is a
  type of its own (TYPE-16b), or the `T?` or the `result` of one, as its
  first parameter's type rejects where it is declared, with the code
  `impl.member` at that type.

  1. So does a generic one, `delta<list<T>>`. One that writes `delta<T>`,
     T a type parameter alone, does not reject by this rule, and is none
     for such a delta (GEN-19c).
  2. A `delta<X>` that is another type, as `delta<f64>` is `f64`
     (TYPE-16a), is judged as that type.

  Proposed illustration, a deliberate rejection, a fragment. Conformance
  planned:

  ```hgl
  impl const fn getattr_(value: delta<set<str>>, const name: str) -> i64 => 0   # rejects where declared
  ```
- **GEN-52.** A [candidate](#terms) that is declared `final` admits no more
  refined one from outside. So a library can call its operator for types that
  it does not know, and no other library changes what the call means.

  1. The word stands before the `impl` of a value, a temporal or a native
     candidate: `final impl const fn len<T>(values: list<T>) -> i64`. GEN-53
     proposes the rest of its syntax.
  2. No candidate of the same operator that another library or project declares
     may take a call which the `final` one accepts: neither a narrower one nor
     one that only overlaps it. Where its module sees the `final` one, it
     rejects where it is declared, also where GEN-4d would admit it, and the
     report says that the library's candidate is `final`. For a module that
     does not see it, GEN-54 proposes what rejects instead. GEN-54 proposes
     too when a module sees a candidate, GEN-55 how overlap is judged, and
     GEN-56 the code and the place of each report.
  3. The library or the project that declares the `final` candidate may still
     declare narrower ones. What counts is the library or the project, as in
     GEN-4d, conditions 2 and 3, and not the module.
  4. Where neither of two candidates is `final`, this rule adds no
     restriction, and GEN-4d alone decides.

  Accepted illustration, complete module, of a library of its own.
  Conformance planned:

  ```hgl
  module examples.final_library

  export operator count<T>(what: T) -> i64

  final impl const fn count<T>(what: list<T>) -> i64 {
      var total = 0
      for item in what { total += 1 }
      return total
  }

  impl const fn count<T, const N: i64>(what: list<T, N>) -> i64 => N

  export operator worth<T>(what: T) -> f64

  impl const fn worth<T>(what: list<T>) -> f64 => 0.0

  export operator blend<A, B>(a: A, b: B) -> str

  final impl const fn blend<B>(a: i64, b: B) -> str => "counted"

  export const fn last<T>(items: list<T>) -> T => items[count(items) - 1]
  ```

  The second candidate of `count` refines the `final` one, and is of the same
  library (condition 3).

  Accepted illustration, complete module, of a project that does not hold the
  library of `examples.final_library` ([GEN-52](#rules)). Conformance planned:

  ```hgl
  module examples.final_outside

  use examples.final_library::{count, worth, last}

  struct Bond {
      face: f64
      live: bool
  }

  struct Book { bonds: list<Bond> }

  const fn live_count(bonds: list<Bond>) -> i64 {
      var total = 0
      for bond in bonds {
          if bond.live { total += 1 }
      }
      return total
  }

  impl const fn count(what: Book) -> i64 => live_count(what.bonds)

  impl const fn worth(what: list<Bond>) -> f64 {
      var total = 0.0
      for bond in what { total += bond.face }
      return total
  }

  test outside {
      let bonds = [Bond(face: 1.0, live: true), Bond(face: 2.0, live: false)]
      assert count(bonds) == 2
      assert count(Book(bonds: bonds)) == 1
      assert worth(bonds) == 3.0
      assert last(bonds).face == 2.0
  }
  ```

  The `worth` for `list<Bond>` refines a candidate that is not `final`
  (condition 4).

  Deliberate rejections, a fragment of that project, with the `Bond` and the
  `live_count` of `examples.final_outside` and the `count` and the `blend` of
  `examples.final_library` ([GEN-52](#rules)). Each rejects where it is
  declared (condition 2; GEN-56 proposes the code). Conformance planned:

  ```hgl
  impl const fn count(what: list<Bond>) -> i64 => live_count(what)
  impl const fn blend<A>(a: A, b: Bond) -> str => "bond"
  ```

  This `count` would change what `last` gives, in a library that knows no
  `Bond`. A function with a name of its own, `live_count`, and a struct around
  the value, `Book`, do not. Of the two `blend`, each is the more specific at
  one parameter, and both take an `i64` with a `Bond`.

  The same holds of `len`, which core's
  [COLL-1](https://github.com/hhenson/hgl_core/blob/main/spec/collection-operations.md#rules)
  declares, where its candidate for a list is `final`. Deliberate rejection
  then, a fragment with the `Bond` of `examples.final_outside`
  ([GEN-52](#rules)):

  ```hgl
  impl const fn len(bonds: list<Bond>) -> i64 => 0   # rejects where declared
  ```
- **GEN-53.** Proposed: the `final` of GEN-52 stands directly before `impl`,
  and is a word of the language there alone (LEX-10).

  1. Of a native candidate it follows `native`: `native final impl const fn`.
     A native implementation repeats it, and one that differs from its
     declaration in it matches none (`native.signature`, NATIVE-2).
  2. It reads the same of a candidate of a `dispatch` and of a `mesh`. A
     `final` one for `atomic<Derivative>` lets no other library declare one for
     a struct that inherits from `Derivative` and for generic arguments that
     both are for (GEN-55, condition 8). A default block is no candidate, and
     takes no `final`.
  3. Anywhere else it is an ordinary name. An operator, a `dispatch`, a
     `mesh` and a function that is no candidate take no `final`.

  Proposed illustration, complete module. Conformance planned:

  ```hgl
  module examples.final_word

  operator doubled<T>(value: T) -> T

  final impl const fn doubled(value: i64) -> i64 => value * 2

  final impl fn doubled(value: f64) -> f64 => value * 2.0

  const fn final(count: i64) -> i64 => count

  test word {
      assert doubled(final(2)) == 4
  }
  ```

  Proposed illustration, a declaration fragment with the `doubled` of
  `examples.final_word` ([GEN-53](#rules)):

  ```hgl
  native final impl const fn doubled(value: str) -> str
  ```
- **GEN-54.** Proposed: which of two candidates rejects, where F is `final` and
  C is a candidate of the same operator, `dispatch` or `mesh` that overlaps it
  (GEN-55) and is outside. C is *outside* where its module does not count with
  the library or the project that declares F (GEN-52, condition 3).

  1. A module *sees* a candidate whose module it imports, directly or through
     others, and each of core's mandatory module (UNIT-11).
  2. Where C's module sees F, C rejects, as GEN-52, condition 2, has it.
  3. Where F's module sees C, F rejects, and C does not: F cannot be `final`
     beside a C that was there before. So a library declares no `final` candidate beside a
     general one of another library that takes the same calls.
  4. Where neither sees the other, each program that holds both modules
     (GEN-39d, condition 1) rejects where it is compiled, and neither
     declaration does by itself.
  5. What a test declares counts with its module, and is compared in the tests
     of that module alone, where it is a candidate (TST-1). So a `final` one
     that a test declares never rejects one in a module that imports the
     test's.

  Proposed illustration, a deliberate rejection, a fragment of a library other
  than that of `examples.final_library` ([GEN-52](#rules)), whose `worth` it
  imports. Conformance planned:

  ```hgl
  struct Share { price: f64 }

  final impl const fn worth(what: list<Share>) -> f64 => 1.0   # rejects where declared
  ```

  The `worth` of `examples.final_library` for every list takes a `list<Share>`
  too (condition 3). Without `final` the candidate is accepted.
- **GEN-55.** Proposed: two candidates *overlap* unless their declarations show
  them apart. They show it at one parameter that the operator declares, where
  the two types are apart as condition 4 has it. An argument that takes its
  type from its place may still fit both (GEN-57).

  1. The two types are taken in their plain form (GEN-44a, condition 1), which
     keeps each `?` and each `result`, and compared part by part. At each part,
     the whole type first, these steps are taken in this order:
     - Where both take `null`, as a type with a `?` and a `result` of one do,
       or both are a `result`, one argument fits both: `null`, or an `err`. So
       `i64?` and `str?` overlap.
     - Else each is taken without its `?`, and a `result` as its T, and
       condition 4 compares what is left. So `list<Bond>?` and
       `atomic<list<Bond>>` overlap `list<T>`.
  2. A type parameter stands for every type, and each place where it is written
     is judged by itself. A `requires` of its candidate narrows it only by
     `T == X`, `T is S`, `T in {X, Y}` or a category (GEN-3a), alone or as one
     of the parts that `&&` joins. One so narrowed is compared as
     each type that it can be, and is apart from another only where each of
     these is.
  3. Nothing else in a `requires`, on either side, shows two apart: no
     requirement of an operator, no law, no condition on a value, and nothing
     in an `||` or under a `!`. Conditions that cannot be compared so leave the
     two overlapping.
  4. Two types at a part are *apart* only where the table says so. Any other
     two overlap, whether or not an argument is known that fits both. So a type parameter that nothing narrows
     (condition 2), `any`, `signal`, `endpoint`, and a `delta` that is of a
     type parameter or is a type of its own (TYPE-16) are apart from no type: a
     `signal` takes a connection of `i64` (TYPE-12), and a `delta` a tuple
     (TYPE-16d). Each element, position, generic argument and field that a row
     names is a part, and begins at condition 1. Types are compared, and not
     what each call gives: GEN-57 settles an argument that can be of two types
     that are apart. In the table a *known* size is one that the type writes
     as a constant. A size variable is none, since it can be 0 and any other
     size (TYPE-10).

     | The two | Apart |
     | --- | --- |
     | Two of different kinds. The kinds are: a scalar other than `any`, `Type`, `error`, an enum, a struct, a native type, a list, a set, a dictionary, a tuple, a function type | Yes |
     | Two scalars, neither of them `any` | Where they differ, but for `i64` and `f64`: `1` fits both |
     | Two native types | Where they are of two declarations, or the types at one generic argument are apart (NATIVE-8) |
     | Two enums | Where no member of one has the name of a member of the other. `.buy` fits two that have a `buy` |
     | Two lists | Where both have known sizes, and these differ; or where either has a known size other than 0, and the element types are apart. `[]` fits two that can both be empty |
     | Two tuples, neither with a type pack | Where their lengths differ, or the types at one position are apart |
     | A struct, and one it inherits from | Where the types at one generic argument are apart |
     | An abstract struct, and a concrete one that does not inherit from it | Yes |
     | Two other concrete structs, or one generic struct twice | Where a field that either must be given is no field of the other, or has types in the two that are apart. `{face: 1.0}` fits two that ask for a `face` of `f64` alone (TYPE-5a) |

     So two sets, two dictionaries, two function types, and two abstract
     structs of which neither inherits from the other are never apart: `{,}`
     fits two sets and `{:}` two dictionaries, and a struct may inherit from
     both structs.

  5. A parameter shows nothing apart where a call may leave it out of both:
     where each candidate has a default for it, its own or the operator's, or
     it is a pack that may be empty in both. Any other two packs are compared
     by the type of their entries.
  6. The result shows nothing apart, since a call need not ask for one:
     `let x = convert("a")`. So an operator whose calls choose by the result,
     as `convert` does, is left without `final` where other libraries are to
     add results. GEN-4d still holds there.
  7. An [option](#terms), a `ref` or other mark, and whether a candidate is a
     value or a temporal one show nothing apart.
  8. *Of a `dispatch` and of a `mesh`* a call is matched against the
     declaration, which settles its generic arguments before a candidate is
     chosen (GEN-39c, GEN-40). So conditions 1 and 4 to 6 do not hold.
     The two are apart in two cases alone, and conditions 2 and 3 say what each is for:
     - For one generic parameter of the declaration, no type or value is one
       that both are for. A `final` candidate of
       `mesh quote<T>(id: str) -> result<T, error>` for `f64` and one for a
       `Bond` are apart. So are, of
       `dispatch quote<T>(x: atomic<Instrument>) -> T`, a `final` one for
       `atomic<Derivative>` and `f64`, and one for a child of `Derivative` and
       `str`. One with `T in enum` and one for an enum overlap.
     - No struct can be taken by both selectors, or by both keys. This is of a
       `dispatch`, and of a mesh whose key is the `atomic` of an abstract
       struct. Two abstract structs can have a struct in common, whether or not
       one is declared. Any other key chooses nothing (GEN-40), and shows
       nothing apart.

  Proposed illustration. Each row has a `final` candidate of an operator, of
  another library, that C's module sees. That library declares
  `export native type Series<T>` (NATIVE-8). C's module declares
  `struct Bond { face: f64 }` and `struct Note { text: str }`. Two types in
  brackets are those of two parameters. No parameter has a default.
  Conformance planned:

  | The `final` candidate takes | C takes | C |
  | --- | --- | --- |
  | `list<T>` | `list<Bond>`, `list<Bond, 2>` or `list<Bond>?` | Rejects |
  | `list<T>` | `Bond` or `dict<str, Bond>` | Accepted |
  | `list<T>` | T, with `T in {Bond, Note}` | Accepted (condition 2) |
  | `list<T>` | T, with `T in {Bond, list<Bond>}` | Rejects |
  | `list<str>` | `list<Bond>` | Rejects: `[]` fits both |
  | `list<str, 2>` | `list<Bond, 2>` | Accepted |
  | `list<str, N>` | `list<Bond>` | Rejects: N can be 0, and `[]` fits both |
  | (`list<i64, N>`, T) | (`list<i64, 2>`, `Bond`) | Rejects: N can be 2 |
  | `list<str?, 2>` | `list<Bond?, 2>` | Rejects: `[null, null]` fits both |
  | `i64?` | `Bond?` | Rejects: `null` fits both |
  | `Series<T>` | `Series<Bond>` | Rejects |
  | `Series<str>` | `Series<Bond>` | Accepted |
  | `dict<K, V>` | `Bond` | Accepted: `{face: 1.0}` stays a dictionary (GEN-57) |
  | `dict<K, V>` | `Bond`, and is `final` too | Accepted likewise |
  | T | `Bond` | Rejects, as every C outside does |
  | T, with `T in enum` | `Bond` | Accepted |
  | T, with `add_(T, T) -> T` | `Bond`, which has no `+` | Rejects (condition 3) |
  | (`i64`, T) | (T, `Bond`) or (`f64`, `Bond`) | Rejects |
  | (`i64`, T) | (`str`, `Bond`) | Accepted: a call that fits both stays the first's (GEN-57) |
  | (`delta<tuple<i64, i64>>`, T) | (`tuple<i64?, i64?>`, `Bond`) | Rejects: both take that tuple (TYPE-16d) |
  | (`signal`, T) | (`i64`, `Bond`) | Rejects: both take a connection of `i64` |
  | (T, T) | (`Bond`, `str`) | Rejects (condition 2) |
  | `...str` | `...Bond` | Rejects: a call may give neither an entry (condition 5) |
- **GEN-56.** Proposed: a rejection by GEN-54 has the code `impl.final`, in
  the category `operator`.

  1. Where a declaration rejects, its primary location is the name of the
     candidate that rejects: C, or F where F rejects for a C that its module
     sees.
     Where a program rejects (GEN-54, condition 4), the two candidates have one
     report, also where both are `final`. Its primary location is an import of
     the module that is run or tested, or of the application: the first, in
     [file order](errors-and-diagnostics.md#rules) (ERR-22), that with
     those before it brings in the modules of both.
  2. The report names the operator, the `final` candidate, and the library or
     project that declares it. It says what to do: a function with a name of
     its own, or a struct around the value. Where F rejects, it names C and
     the library or project that declares it, and says to leave out `final`.
     Where a program rejects, it names both candidates and the library or
     project of each, and says to import one of the two modules alone.
  3. Where C or F has another fault against its operator (GEN-6), its `dispatch`
     (GEN-39b) or its `mesh` (GEN-40), or `application.implementation`
     (UNIT-16), `impl.foreign` (GEN-50), `impl.closed` (GEN-46), `impl.member`
     (GEN-37, GEN-51) or `impl.index` (GEN-38) applies, that one is
     reported, and `impl.final` is not for these two.
  4. What GEN-43, GEN-37 and GEN-38 say holds as it is, whether or not core
     declares its candidates `final`. Where core's candidates of the six
     comparisons are `final`, a candidate that GEN-43 rejects can be a case of
     GEN-52 too. GEN-43 and `impl.closed` stay all the same: they reject each
     such candidate, and the report names `compare_`. The other two are no case
     of GEN-52: beside them a candidate whose first parameter is a type
     parameter alone may stand (GEN-19d, condition 4), which a `final` one for
     a list would reject.

  Proposed illustration, a deliberate rejection, four complete modules, each of
  a library or a project of its own. Conformance planned:

  ```hgl
  module examples.final_joined

  export operator joined<A, B>(a: A, b: B) -> str
  ```

  ```hgl
  module examples.final_left

  use examples.final_joined::{joined}

  export struct Left { id: i64 }

  final impl const fn joined<B>(a: Left, b: B) -> str => "left"
  ```

  ```hgl
  module examples.final_right

  use examples.final_joined::{joined}

  export struct Right { id: i64 }

  final impl const fn joined<A>(a: A, b: Right) -> str => "right"
  ```

  ```hgl
  module examples.final_program

  use examples.final_joined::{joined}
  use examples.final_left::{Left}
  # expect-error(operator, "impl.final")
  use examples.final_right::{Right}

  test left { assert joined(Left(id: 1), 2) == "left" }
  ```

  Both candidates take a `Left` with a `Right`, and neither library sees the
  other. The second of the two imports brings in both (condition 1).

  Of condition 3: the `worth` for a `list<Share>` of [GEN-54](#rules), written
  `-> i64 => 1`, rejects with `impl.result` alone.
- **GEN-57.** Proposed: a call that a `final` candidate F *holds* goes to F or
  to another candidate of F's own library or project, and never to one that is
  outside (GEN-54). GEN-55 shows two candidates apart by their types, and some
  arguments can be of either type.

  1. *Who holds the call.* This is settled first, before the names of a pack
     are checked (GEN-5, condition 5) and before A1. The call is tried for each
     `final` candidate F by itself, as though no candidate outside F were
     declared. The names of the pack are checked first, and the options taken
     out of them are those of the candidates that are left (FN-8e, condition
     6). F holds the call where these names pass and A1 to A6 admit F. A trial
     that fails reports nothing.
  2. *Two that are outside each other.* Where the module of one that holds the
     call sees another that does (GEN-54, condition 1), and is outside it, the
     one that sees holds it no more. This is judged at once of all that hold
     the call by condition 1. Where two that are outside each other are still
     left, the call is ambiguous: it rejects at the operator
     (`operator.ambiguous`), and GEN-5 is not applied. R5 does not choose
     between them.
  3. *Where one is left*, or several that are not outside each other, each
     candidate outside them takes no part in the call, and its options are none
     of the operator's. GEN-5 is applied to the other candidates: its condition
     5, A1 to A6, and R1 to R8. So a narrower candidate of F's own library can
     still be selected.
  4. *Where none holds it*, GEN-5 is applied to all the candidates, and the
     options of each count: a name that is both an option of one and a parameter
     of the function given is the option's (FN-8e, condition 6).
  5. So the order of the candidates makes no difference. What GEN-55 shows
     apart can meet in an argument that takes its type from its place:
     - A literal in braces. `{face: 1.0}` is a `Bond`, and with a `str` named
       `face` a `dict<str, f64>` (TYPE-5a, EXPR-9).
     - A call whose result its place asks for (GEN-2, GEN-5c). `parsed("a")` is
       an `i64` for one candidate and a `str` for another.
  6. An outside candidate is called with a spelling that fits it alone. One for
     a struct takes the struct's name, `Bond(face: 1.0)`, and where the struct
     has no name (TYPE-27) a local declared with its type,
     `let what: struct{face: f64} = {face: 1.0}`. One for a dictionary takes a
     key that is no field's name, `{"face": 1.0}`, since a field is written
     without quotes (TYPE-5a). A call writes its result,
     `parsed<str>("a")`. So a struct around a dictionary stays possible beside
     a `final` candidate for every dictionary (GEN-56, condition 2).
  7. This is of operators. A call of a `dispatch` or of a `mesh` is matched
     against the declaration (GEN-55, condition 8).

  Proposed illustration, two complete modules, each of a library of its own.
  Conformance planned:

  ```hgl
  module examples.final_entries

  export operator entries<T>(what: T) -> str

  final impl const fn entries<K, V>(what: dict<K, V>) -> str => "dictionary"

  export struct Amount { face: f64 }

  export struct Price { amount: Amount }

  export operator priced<T>(what: T) -> str

  final impl const fn priced(what: Price) -> str => "price"
  ```

  ```hgl
  module examples.final_braces

  use examples.final_entries::{entries, priced}

  struct Bond { face: f64 }

  impl const fn entries(what: Bond) -> str => "bond"

  impl const fn priced(what: dict<str, Bond>) -> str => "bonds"

  test struct_outside {
      let face = "a"
      assert entries({face: 1.0}) == "dictionary"
      assert entries(Bond(face: 1.0)) == "bond"
  }

  test dictionary_outside {
      let amount = "a"
      assert priced({amount: {face: 1.0}}) == "price"
      assert priced({"amount": {face: 1.0}}) == "bonds"
  }
  ```

  The first call of each test gives the same without the outside candidate. In
  the second test `{face: 1.0}` is an `Amount` for the one and a `Bond` for the
  other.

  Proposed illustration, two complete modules, a library and a project that
  does not hold it. Conformance planned:

  ```hgl
  module examples.final_readings

  export operator parsed<T>(text: str) -> T

  impl const fn parsed(text: str) -> i64 => 7
  impl const fn parsed(text: str) -> str => text

  export operator pick<A, B>(a: A, b: B) -> str

  final impl const fn pick(a: i64, b: any) -> str => "library"

  export operator sample<T, ...Ks>(
      tag: T, f: const fn(...{Ks}) -> bool, kwargs: ...{Ks},
  ) -> bool

  final impl const fn sample<...Ks>(
      tag: i64, f: const fn(...{Ks}) -> bool, kwargs: ...{Ks},
  ) -> bool => f(...kwargs)
  ```

  ```hgl
  module examples.final_calls

  use examples.final_readings::{parsed, pick, sample}

  struct Bond { face: f64 }

  const fn first(a: i64, b: i64) -> bool => a < b

  impl const fn pick(a: str, b: Bond) -> str => "project"

  impl const fn sample<const a: i64 = 0, ...Ks>(
      tag: Bond, f: const fn(...{Ks}) -> bool, kwargs: ...{Ks},
  ) -> bool => f(...kwargs)

  test nested_call {
      let bond = Bond(face: 1.0)
      assert pick(parsed("a"), bond) == "library"
      assert pick(parsed<str>("a"), bond) == "project"
  }

  test outside_option {
      assert sample(0, first, a: 1, b: 2)
  }

  const fn option_taken() -> bool {
      # expect-error(type, "argument.missing")
      return sample(Bond(face: 1.0), first, a: 1, b: 2)
  }
  ```

  The `final` candidate holds `pick(parsed("a"), bond)`, with an `i64`. So the
  other takes no part, though it would take `bond` as the type it is (R5). In
  `sample(0, first, a: 1, b: 2)` the library's candidate is tried with no option
  `a`: the pack has the names `a` and `b` of `first`, and the candidate holds
  the call. It does not hold the call for a `Bond`. There `a` is the option of
  the project's candidate, and the pack lacks the `a` of `first` (condition 4).

  With the project's `pick` written `final` too, both hold
  `pick(parsed("a"), bond)`. The project's module sees the library's, so the
  result is the same (condition 2). Deliberate rejection, described: a
  third module, of the library that declares the first candidate (GEN-4d),
  declares `pick`, and the modules of the two candidates each import it and do
  not see each other. A program that holds both rejects that call
  (`operator.ambiguous`). Without `final` on the second, it gives `"library"`.
- **GEN-58.** Proposed: what a call of an [operator](#terms) reports where
  it admits no candidate, and more than one would be admitted, or one by
  more than one choice of the operands to take the T of (ERR-15), if ERR-5
  let the failure of each `result` operand be raised. The order test and A2
  go first, as in GEN-5, condition 3.

  1. R1 to R8 rank those candidates, and ERR-15 chooses among the choices
     of one, as if the failures could be raised. Where that leaves one
     candidate and one choice, the call reports what a direct call of that
     candidate would: `result.propagation_type` at each operand read
     against ERR-5, and at no other.
  2. Where it leaves more than one candidate, or more than one choice of
     one candidate, the call is ambiguous: `operator.ambiguous` at the
     operator, and no other error.
  3. Where it leaves none, since R3 discards each of them for a candidate
     that its conditions alone exclude (GEN-5i), the failure type is not the
     reason: `operator.no_candidate` at the operator, and no other error.

  Proposed illustration, deliberate rejections, complete module.
  Conformance planned:

  ```hgl
  module examples.selection_failure_types

  operator sum3<A, B, C>(a: A, b: B, c: C) -> str

  impl const fn sum3(a: i64, b: i64, c: result<i64, error>) -> str => "reads two"
  impl const fn sum3(a: result<i64, error>, b: result<i64, error>, c: i64) -> str => "reads one"

  const fn one_left(r: result<i64, error>) -> result<str, str> {
      return ok(sum3(
          r,
          r,
          # expect-error(type, "result.propagation_type")
          r,
      ))
  }

  operator either_one<X, Y>(left: X, right: Y) -> i64

  impl const fn either_one(left: i64, right: result<i64, error>) -> i64 => left
  impl const fn either_one(left: result<i64, error>, right: i64) -> i64 => right

  const fn two_candidates(r: result<i64, error>) -> result<i64, str> {
      # expect-error(operator, "operator.ambiguous")
      return ok(either_one(r, r))
  }

  operator read_one<X, Y>(left: X, right: Y) -> i64

  impl const fn read_one<T, U>(left: T, right: U) -> i64
      requires (T in {result<i64, error>} && U in {i64})
            || (T in {i64} && U in {result<i64, error>}) => 0

  const fn two_choices(r: result<i64, error>) -> result<i64, str> {
      # expect-error(operator, "operator.ambiguous")
      return ok(read_one(r, r))
  }

  operator nth<R, N>(r: R, n: N) -> i64

  impl const fn nth<const fast: bool = false>(r: i64, n: i64) -> i64 requires fast == true => n
  impl const fn nth(r: i64, n: f64) -> i64 => r
  impl const fn nth(r: i64, n: f64?) -> i64 => r

  const fn none_left(r: result<i64, str>) -> i64 {
      # expect-error(operator, "operator.no_candidate")
      return nth(r, 1)
  }
  ```

  In `one_left` R1 would select the second candidate of `sum3`, which takes
  the T of the third operand alone: the one error is at the third `r`. In
  `two_candidates` each candidate takes the T of one operand, and neither
  outranks the other. In `two_choices` the one candidate could take the T of
  either operand. Each of these two has its one error at the operator. In
  `none_left` the second and the third candidate of `nth` take `1` as an
  `f64`, and the first, which its option alone excludes, discards both at R3.
- **GEN-59.** `R has S`, a struct that has the fields of another, holds
  where the type R is a struct and each field of the struct type S is, by
  its name, a field of R. It is a relation of a `requires` (GEN-3). R need
  not inherit from S or name it: `R is S` (GEN-3e) asks that.

  1. **S.** It is a concrete or an abstract struct with its generic
     arguments, or fields written in its place,
     `struct{price: f64, qty: f64}`: each a name once (`field.duplicate`)
     and a type, with no default, no `...` and no loop (TYPE-27,
     condition 6). Of an S that is no struct, as of an R
     that is none, the relation does not hold, and it rejects nothing. An
     S with no field holds of every struct.
  2. **The fields.** Those that a struct has from its parents are its own,
     in R and in S. R may have more, and its order is free. A default
     counts for nothing: a field of S that has one is still asked of R.
  3. **Their types.** The field of R has the type that S gives (GEN-13c),
     or is a T where S says `T?`. There is no other widening and no
     conversion: an `i64` is not taken for an `f64`, a `T?` for a T, a
     `Round` for a `Shape`, nor a `list<T>` for a `list<T?>`.
  4. **R.** It is taken as written, as the T of GEN-3e, condition 2, is: a
     `Fill?` or an `atomic<Fill>` is no struct. It stays the whole type: a
     result of R has every field that the argument had.
  5. **It binds nothing**, as `T is S` does not (GEN-3e, condition 4). A
     generic parameter that S names is resolved by the call, an argument,
     the place or another conjunct, and else rejects
     (`generic.unresolved`, GEN-2).
  6. **What it states in the body**, where the whole `requires` cannot
     hold unless it does (GEN-3e, condition 5, an `each` included):
     - R is a struct, and each field of S is read of an R with the type
       that S gives. That is its type in each [instance](#terms) too, but
       in a branch that a test of a type selects (condition 9): a field
       that S has as `f64?` is read as an `f64?` also where R has an
       `f64`, which is [widened](#terms).
     - In a loop over the fields of an R, `for name, v in row` (CTRL-15),
       `v` and the read `getattr_(row, name)` by the loop's name have in
       each pass the type that reading that field of `row` gives for R
       itself, without any widening from `R has S` (GEN-19b, condition 1):
       over an ordinary struct, the field's ordinary value type (so a
       field declared `atomic<V>` is read as V, TYPE-9, TYPE-12, FRAME-7),
       and over a connection, the connection that projection gives
       (EXPR-7). The same holds of a read `getattr_(row, name)` by the
       name of a loop over `field_names(R)` or of a branch that
       `name in field_names(R)` selects, and of the reads that a `...row`
       makes (TYPE-26e, condition 4). That holds of every field of R,
       those that S states and those that S has not alike, so in a loop
       over the fields neither `v` nor `getattr_(row, name)` is widened by
       S and both match what an `each` over `field_types(R)` makes known
       for that read (GEN-10h; GEN-16c, condition 5, for an `atomic` field
       in a value call). `row.price` and `getattr_(row, "price")` (outside
       such a name test) have the type that S gives in that loop too.
     - Any other read of a field that S has not, as `row.venue` or
       `getattr_(row, "venue")`, rejects where the body is declared
       (`member.unknown`, GEN-7a), unless another term states that field;
       the reads of the previous bullet are none of these (GEN-19b,
       condition 1; TYPE-26e, condition 4). So does an assignment into a
       field that this relation alone states: it states reads.
     - Where several such terms state one field, the types are one, or one
       is the T of the others' `T?`, and the read is the T. Where they
       differ otherwise none of them states the field.
     - An R is no S: it is not given where an S is expected
       (`type.mismatch`).
     - It makes `R has U` known for each U of which `S has U` holds
       (GEN-7c). `T is S` makes `T has U` known for the same U.
  7. **It admits and does not rank**, as every `requires` (GEN-5). Two
     [candidates](#terms) alike but for the fields that they ask for are
     ambiguous for a struct that has both (`operator.ambiguous`).
  8. **The report** of a call or an application that it rejects names the
     function or the struct and the requirement, and each field that is
     missing, or that has another type, with the type that R has and the
     one that S gives. It names R where R is no struct.
  9. **As a test.** `R has S` stands in an expression too, at the tier of a
     comparison (EXPR-1), and is a compile-time `bool`.
     - Its left is one of the four that EXPR-34 has as the T of `T is S`:
       a type parameter, a struct's name with its generic arguments, a
       pack's member, `Ps[k]`, or the type of a struct's field, `R[name]`
       (TYPE-26b); or it is the name of an enum or of a native type. Each
       is read as an expression of that form is, and names a type. Of an
       enum or a native type, which is no struct, the test is false
       (condition 1).
     - The grammar takes any additive expression there (EXPR-1). One that
       is none of these, as `1`, `a + b` or a call, and one of their
       form that names no type, as the name of a value, rejects as a type
       error at that operand (`type.not_a_type`).
     - Any other type, `i64` or `Fill?`, is the left in a `requires` alone.
       In an expression it is no operand of the grammar, and rejects in
       parsing (`syntax.expected_token`). A type parameter may stand for
       it, and the test is then false.
     - An `if` on it composes the branch that it selects, in a loop over
       the keys of a pack too, `if Ps[k] has Priced` (CTRL-16).
     - In a branch that a test of a type selects in an instance, by
       `T has S` or by `T is S` (EXPR-34), the branch is checked as written
       with the instance's types (GEN-7j, condition 2). There, and there
       alone, condition 6 does not hold: each field of R is read, and
       assigned, with the type that the struct itself gives it, one that
       the `requires` states too. That holds to the end of the outermost
       such branch, after an `if` nested in it too. Condition 6 holds again
       after that branch.
     - Its negation is `!(R has S)`, here and in a `requires`.
     - In the header of an `if` one with fields written out stands in
       parentheses (CTRL-9): `if (R has struct{price: f64}) { ... }`.
  10. **The word** `has` is reserved nowhere. Its position alone makes it
      this relation: it directly follows a complete operand on its line,
      whatever that operand is. Condition 9 then judges the operand, so
      `1 has Priced` is the relation, and rejects. A line break
      that is ignored inside parentheses, brackets, an angle-bracketed list
      or a list's braces (LEX-5), or continued by `\` (LEX-26), begins no
      line for this, as for `in` (EXPR-21): `(R` and then a line
      `has Priced)` is the test. `has(d, key)` is a call of core's
      function. A parameter may be named `has`, and a declaration outside
      core's mandatory module may not, as of any prelude name (UNIT-12).

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.requires_fields

  abstract struct Priced {
      price: f64
      qty: f64
  }

  struct Fill {
      venue: str
      qty: f64
      price: f64
  }

  struct Spot : Priced { at: str }

  struct Bare { price: f64 }

  struct Loose {
      price: f64?
      qty: f64
  }

  struct Whole {
      price: i64
      qty: f64
  }

  struct Pair {
      price: f64
      price_right: f64
  }

  struct Keyed<K> { venue: K }

  struct Venue { name: str }

  struct Routed {
      price: f64
      routed_from: atomic<Venue?> = null
  }

  struct OnlyRouted {
      routed_from: atomic<Venue?> = null
  }

  enum Side { buy, sell }

  const fn notional<R>(rows: list<R>) -> f64 requires R has Priced {
      var sum = 0.0
      for row in rows { sum += row.price * row.qty }
      return sum
  }

  const fn slip<R>(row: R) -> f64 requires R has struct{price: f64, price_right: f64} => row.price_right - row.price

  const fn kept<R>(row: R) -> R requires R has Priced => row

  const fn price_or_zero<R>(row: R) -> f64 requires R has struct{price: f64?} {
      let price = row.price
      if price == null { return 0.0 }
      return price
  }

  const fn relay<R>(rows: list<R>) -> f64 requires R has Priced => notional(rows)

  const fn parent_relay<R>(rows: list<R>) -> f64 requires R is Priced => notional(rows)

  const fn venue_of<R, K>(row: R) -> K requires R has Keyed<K> => row.venue

  const fn price_if_any<T>(x: T) -> f64 {
      if T has Priced { return x.price }
      return 0.0
  }

  const fn priced_sum<...Ts>(items: ...Ts) -> f64 {
      var sum = 0.0
      for k in arg_keys(Ts) {
          if Ts[k] has Priced { sum += items[k].price }
      }
      return sum
  }

  operator form<T>(value: T) -> str

  impl const fn form(value: f64) -> str => "f64"
  impl const fn form(value: f64?) -> str => "f64?"
  impl const fn form(value: Venue?) -> str => "Venue?"

  const fn forms<R>(row: R) -> str requires R has struct{price: f64?} {
      var inside = "none"
      if R has Priced { inside = form(row.price) }
      return inside + ", " + form(row.price)
  }

  const fn number<T>(x: T) -> str requires T in {f64, i64} => "number"

  const fn loop_forms<R>(row: R) -> str
      requires R has struct{price: f64?} && each F in field_types(R) { F in {f64, i64} }
  {
      var out = ""
      for name, v in row { out += number(v) + ", " }
      return out + form(row.price)
  }

  const fn loop_reads<R>(row: R) -> str
      requires R has struct{price: f64?} && each F in field_types(R) { F == f64 }
  {
      var out = ""
      for name, v in row { out += form(v) + " " + form(getattr_(row, name)) + ", " }
      return out + form(getattr_(row, "price"))
  }

  const fn loop_ordinary<R>(row: R) -> tuple<str, bool>
      requires R has struct{price: f64?} && each F in field_types(R) { form(F) -> str }
  {
      var out = ""
      var same = true
      for name, v in row {
          out += form(v) + " " + form(getattr_(row, name)) + ", "
          same = same && type(v) == type(getattr_(row, name))
          if name == "routed_from" {
              let expected: Venue? = null
              same = same && type(v) == type(expected)
          }
      }
      return (out + form(row.price), same)
  }

  const fn routed_value<R>(row: R) -> tuple<Venue?, bool>
      requires R has struct{routed_from: atomic<Venue?>} && each F in field_types(R) { F == atomic<Venue?> }
  {
      var out: Venue? = null
      var same = true
      let expected: Venue? = null
      for name, v in row {
          let x: Venue? = v
          let y: Venue? = getattr_(row, name)
          same = same && y == x && type(v) == type(expected) && type(getattr_(row, name)) == type(expected)
          out = x
      }
      return (out, same)
  }

  const fn loop_refused<R>(row: R) -> str
      requires R has struct{price: f64?} && each F in field_types(R) { F in {f64, i64} }
  {
      var out = ""
      for name in row {
          out += number(getattr_(row, name))
          # expect-error(constraint, "requires.unmet")
          out += number(row.price)
      }
      return out
  }

  const fn enum_left() -> bool => Side has Priced

  const fn forms_is<R>(row: R) -> str requires R has struct{price: f64?} {
      var inside = "none"
      if R is Fill { inside = form(row.price) }
      return inside + ", " + form(row.price)
  }

  const fn forms_nested<R>(row: R) -> str requires R has struct{price: f64?} {
      var inside = "none"
      if R is Fill {
          if R has Priced { inside = "priced" }
          inside = form(row.price)
      }
      return inside + ", " + form(row.price)
  }

  const fn repriced_fill<R>(row: R) -> R requires R has Priced {
      var next = row
      if R is Fill { next.price = 2.0 }
      return next
  }

  const fn split_line<T>(x: T) -> bool => (T
      has Priced)

  const fn unpriced<T>(x: T) -> bool requires !(T has Priced) => true

  const fn listed(limits: dict<str, i64>, name: str) -> bool => has(limits, name)

  const fn flagged(has: bool) -> bool => !has

  operator sized<T>(value: T) -> str

  impl const fn sized<T>(value: T) -> str requires T has struct{price: f64} => "price"
  impl const fn sized<T>(value: T) -> str requires T has struct{qty: f64} => "qty"

  const fn literal_left() -> bool {
      # expect-error(type, "type.not_a_type")
      return 1 has Priced
  }

  const fn value_left(fill: Fill) -> bool {
      # expect-error(type, "type.not_a_type")
      return fill has Priced
  }

  # expect-error(constraint, "requires.unmet")
  const fn bare_relay<R>(rows: list<R>) -> f64 => notional(rows)

  # expect-error(name, "member.unknown")
  const fn other_field<R>(row: R) -> str requires R has Priced => row.venue

  const fn repriced<R>(row: R) -> R requires R has Priced {
      var next = row
      # expect-error(name, "member.unknown")
      next.price = 2.0
      return next
  }

  # expect-error(type, "type.mismatch")
  const fn as_parent<R>(row: R) -> Priced requires R has Priced => row

  test fields {
      let fill = Fill(venue: "x", qty: 2.0, price: 1.5)
      let spot = Spot(price: 2.0, qty: 1.0, at: "noon")
      assert notional([fill, fill]) == 6.0
      assert notional([spot]) == 2.0
      assert slip(Pair(price: 1.0, price_right: 1.5)) == 0.5
      assert kept(fill).venue == "x"
      assert price_or_zero(fill) == 1.5
      assert price_or_zero(Loose(price: null, qty: 1.0)) == 0.0
      assert relay([fill]) == 3.0
      assert parent_relay([spot]) == 2.0
      let venue: str = venue_of(fill)
      assert venue == "x"
      assert price_if_any(fill) == 1.5
      assert price_if_any(7) == 0.0
      assert priced_sum(fill, 7, Bare(price: 9.0), spot) == 3.5
      assert forms(fill) == "f64, f64?"
      assert forms(Loose(price: 1.0, qty: 1.0)) == "none, f64?"
      assert loop_forms(Bare(price: 1.0)) == "number, f64?"
      assert loop_reads(Pair(price: 1.0, price_right: 1.5)) == "f64 f64, f64 f64, f64?"
      assert loop_ordinary(Routed(price: 1.5)) == ("f64 f64, Venue? Venue?, f64?", true)
      assert routed_value(OnlyRouted(routed_from: Venue(name: "x"))) == (Venue(name: "x"), true)
      assert !enum_left()
      assert forms_is(fill) == "f64, f64?"
      assert forms_is(Bare(price: 1.0)) == "none, f64?"
      assert forms_nested(fill) == "f64, f64?"
      assert repriced_fill(fill).price == 2.0
      assert repriced_fill(Spot(price: 1.0, qty: 1.0, at: "noon")).price == 1.0
      assert split_line(fill)
      assert !split_line(7)
      assert unpriced(7)
      assert listed({"a": 1}, "a")
      assert flagged(has: false)
      assert sized(Bare(price: 1.0)) == "price"
  }

  test missing_field {
      # expect-error(constraint, "requires.unmet")
      assert notional([Bare(price: 1.0)]) == 1.0
  }

  test nullable_field {
      # expect-error(constraint, "requires.unmet")
      assert notional([Loose(price: 1.0, qty: 1.0)]) == 1.0
  }

  test other_number {
      # expect-error(constraint, "requires.unmet")
      assert notional([Whole(price: 1, qty: 1.0)]) == 1.0
  }

  test has_them {
      # expect-error(constraint, "requires.unmet")
      assert unpriced(Fill(venue: "x", qty: 2.0, price: 1.5))
  }

  test open_argument {
      # expect-error(type, "generic.unresolved")
      let venue = venue_of(Fill(venue: "x", qty: 2.0, price: 1.5))
  }

  test both_fit {
      # expect-error(operator, "operator.ambiguous")
      assert sized(Fill(venue: "x", qty: 2.0, price: 1.5)) == "price"
  }
  ```

  A `Fill` names no `Priced` and has its two fields, in another order and
  with a third, which `kept` gives back. A `Spot` has them from its
  parent. In `price_or_zero` the price is an `f64?`, the `Fill`'s too
  (condition 6). `relay` states what `notional` asks, and so does
  `parent_relay`. The place gives `venue_of` its K, which the relation
  does not (condition 5). The reports of the first three rejections in
  tests name `notional` and `R has Priced`, and then `qty`, which a `Bare`
  has not; `price`, an `f64?` where an `f64` is asked; and `price`, an
  `i64` where an `f64` is. `other_field` reads a field that its `requires`
  does not state, though a `Fill` has it, and `repriced` assigns one that
  it states for reads alone. In `literal_left` and `value_left` the left
  of the test is no type (condition 9). All reject in compilation.

  `priced_sum` loops over the keys of its pack, `arg_keys(Ts)`
  ([GEN-17](#rules)). It has a pass for each of its four arguments, and composes the
  read in the first and the last: 1.5 and 2.0. An `i64` is no struct, and
  a `Bare` has no `qty`. In `forms` the price of a `Fill` is its own `f64`
  inside the branch and the `f64?` of the `requires` after it, and so in
  `forms_is`, whose test is an `is`. In `loop_forms` the `v` of the loop is
  the `f64` that a `Bare` has, which `number` takes, and `row.price` the
  `f64?` of the `requires` (condition 6). In `loop_reads` the `v`
  and the read by the loop's name are `f64` for `price`, which the `has`
  states, and for `price_right`, which it does not. The read by a literal
  name is the `f64?` of `row.price`. In `loop_ordinary`, `Routed` is an
  ordinary struct, so for `routed_from` both `v` and `getattr_(row, name)`
  have its ordinary value type `Venue?` (TYPE-9, TYPE-12, TYPE-18), not
  `atomic<Venue?>`, while `row.price` stays `f64?`. In `routed_value`,
  `each F in field_types(R) { F == atomic<Venue?> }` binds the declared type,
  and D1 to D4 project it onto `Venue?` for the ordinary reads `v` and
  `getattr_(row, name)` (GEN-10h, condition 1), so both bind directly to
  `Venue?` with no operator call and match `type(expected)`. `loop_refused` rejects where it is
  declared, at `row.price` alone: `number` takes no `f64?`. `enum_left` is false: `Side` is a
  type and no struct (condition 9). In `forms_nested` the read after the
  inner `if` is still in the outer branch, and is an `f64`. `repriced_fill` may assign in such a
  branch what `repriced` may not outside one: a `Spot` keeps the 1.0 that
  it has (condition 9). The `has` of `listed` is core's function, a name of the
  prelude ([UNIT-11](units-and-names.md#rules)) that core's
  [collection contract](https://github.com/hhenson/hgl_core/blob/main/spec/collection-operations.md#scope-and-api)
  declares. The `has` of `flagged` is its parameter, which hides that
  function in its body. Deliberate rejection, bounded fragment: the
  declaration `const fn has(x: i64) -> bool => x > 0` in this module takes a
  prelude name (`name.duplicate`, UNIT-12). Conformance planned.

  Codes, each with its primary location:

  - `field.duplicate`: two fields written after `has struct` that share a
    name; the later name.
  - `member.unknown`: in a generic body, a read or an assignment that condition 6
    rejects; the name.
  - `type.not_a_type`: in an expression, a left of `has` that names no type
    (condition 9); that operand.

A symbol is the call of a core identity, and a chain of `&&` or of `||`
one call: EXPR-19 and EXPR-20 say which. GEN-19 to GEN-21 say which
projections are candidate calls.

Accepted illustration, complete module:

```hgl
module examples.generic

fn same<T>(left: T, right: T) -> T => left
```

Both arguments require the same resolved source type. Deliberate rejection:
an `impl fn missing` without an operator `missing` in scope. Conformance planned.

Accepted illustration, complete module, a category and a tuple of any
length (GEN-3, GEN-10):

```hgl
module examples.categories

struct Point {
    x: f64
    y: f64
}

struct Label {
    text: str
}

operator shown<T>(value: T) -> str
impl const fn shown<T>(value: T) -> str requires T in struct => "a struct"
impl const fn shown(value: Point) -> str => "a point"
impl const fn shown<...Ts>(value: tuple<...Ts>) -> str => "a tuple"

test selection {
    assert shown(Label(text: "a")) == "a struct"
    assert shown(Point(x: 1.0, y: 2.0)) == "a point"
    assert shown((1, "a")) == "a tuple"
}
```

A `Label` selects the candidate for any concrete struct. A `Point` selects the
candidate that names it: a concrete type outranks a variable (GEN-5). A
tuple selects the candidate whose `tuple<...Ts>` binds `Ts` to `i64` and
`str`. Deliberate rejection: `shown(1)`, an `i64`, which is no struct and
no tuple (`operator.no_candidate`). Conformance planned.

Accepted illustration, complete module (GEN-5).

```hgl
module examples.tuple_specificity

operator p<T>(value: T) -> str
impl const fn p<...Ts>(value: tuple<...Ts>) -> str => "pack"
impl const fn p<A, B>(value: tuple<A, B>) -> str => "pair"

test pair { assert p((1, "a")) == "pair" }
test pack { assert p((1, "a", true)) == "pack" }
```

`p((1, "a"))` selects the fixed-length pattern and returns `"pair"`.
`p((1, "a", true))` selects the pack and returns `"pack"`. Conformance
planned.

Candidates that tie (GEN-6): with `operator amb<A, B>(a: A, b: B) -> i64`
and its candidates `impl const fn amb<B>(a: i64, b: B) -> i64` and
`impl const fn amb<A>(a: A, b: i64) -> i64` declared, each candidate
is reported with a warning (`operator.candidates_tie`), since a call
given two `i64` matches them equally, and `amb(1, 1)` rejects
(`operator.ambiguous`). `amb(1, "a")` and `amb("a", 1)` select one each.
A third candidate, `impl const fn amb(a: i64, b: i64) -> i64`, takes
`amb(1, 1)` and ends the warning.

Accepted declaration fragments and deliberate rejections, one row for
each entry of GEN-7. Each rejection is a source rejection, made where
the program is compiled, with the code its row states; a code marked
proposed is not yet agreed. "Below" is a fragment of this section; the
declarations of one row stand together.

| Entry | Program | Observation |
| --- | --- | --- |
| D1 | `const fn keep<T>(a: T) -> i64 => a` | Rejects where it is declared (`type.mismatch`): a `T` is no `i64`, though every call may give one |
| D2 | `less` and `wrap`, below; `ratio_in`, below, whose call names `z` in an option alone | `less` with no `requires` rejects where it is declared (`operator.no_candidate`), and so does `ratio_in` with none |
| D3 | `const fn bounded<T>(a: T) -> T requires T in {i64, f64} => a` and `const fn relay<U>(a: U) -> U => bounded(a)`. And `const fn one_only<const X: f64>(v: f64) -> f64 requires X == 1.0 => v` and `const fn outer<const Y: f64>(v: f64) -> f64 => one_only<Y>(v)` | `relay` rejects where it is declared (`requires.unmet`), though each call gives an `i64`. With `requires U in {i64, f64}`, or `requires U == i64`, it is accepted. `outer` rejects where it is declared too (`requires.unmet`), though each call gives 1.0; with `requires Y == 1.0` it is accepted |
| D4 | `parent` and `go`, below | Each is accepted with `requires T in {i64}`, and rejects where it is declared (`type.mismatch`) with `requires T in {str}` |
| I1 | `wrap`, below. And `operator amb<A, B>(a: A, b: B) -> i64` with candidates for `(i64, B)`, for `(A, i64)` and for `(A, B)`, called in `const fn pair<T>(a: T, b: T) -> i64 => amb(a, b)` | `wrap(7)` is 1 and `wrap(true)` is 2. `pair` is accepted: the third candidate takes every `T`. `pair("a", "b")` selects it; `pair(1, 1)` rejects at that call (`operator.ambiguous`), as `amb(1, 1)` does (GEN-6) |
| I2 | `through` and `bump`, below | `through(3)` rejects at that call (`binding.immutable`) |
| I3 | `inferred` and `first_of`, below | `inferred(3)` rejects at that call (`type.mismatch`); `first_of(5)` is 5 and `first_of("s")` is 1 |
| I4 | `fn through<R>(f: fn(i64) -> R, a: i64) -> R { return f(a) }`, given a `record` that gives none | `through(record, count)` rejects at that call (`type.mismatch`); with the body `=> f(a)` it is a statement |
| I5 | `fn head<T, N>(xs: list<T, N>) -> T => xs[0]` | Accepted where declared; rejects at a call that gives a `list<i64, 0>` (EXPR-7; GEN-33, proposed: `list.index`) |
| I6 | `tagged` and `labelled` of FN-19's fragments ([functions](functions-and-phases.md)), and `fn numbered(key: i64, price: f64) -> f64 => price`, with `price` a connection of `f64` | `tagged(labelled, price)` is accepted. `tagged(numbered, price)` rejects at that call (`type.mismatch`): in its instance the pass for `key` gives a `str`, and `f(...given)` gives it to a parameter that is an `i64` |
| I7 | `climb`, below | `climb<0>(3)` rejects (`generic.instance_limit`) |
| I8 | `pick`, below | `pick` is accepted where declared, and so is `pick<2>(v)`. `pick<1>(v)` rejects at that call (`switch.duplicate_label`), the report naming the instance `pick<1>` and the label `K` |
| I9 | `watch`, below, with `count` a connection of `i64`, `prices` one of `rolling_window<f64, 3s, 2s>` and `tick` a `signal` | `watch` is accepted where declared, and so are `watch(count)` and `watch(prices)`. `watch(tick)` rejects at that call (`delta.unsupported_shape`), the report naming the instance and the `delta<T>`. With `let d: delta<T> = delta_value(x)` in its place, `watch` is still accepted where declared and `watch(count)` with it, and `watch(prices)` rejects at that call (`payload.unguarded`). In `changed` of [GEN-7m](#rules), a use of the delta rejects at `changed(quote)` (`member.unknown`) and at `changed(reading)` (`type.mismatch`) |
| I10 | `struct Pair<A, B> { fields: tuple<A, B> }`, and `check` and `flagged`, below | `check` is accepted where declared: a pack of two fits `Pair`. `check((1, 2))` is accepted. `check((1,))` rejects at that call (`generic.argument_count`), the report naming the instance and `Pair<...Ts>`. With `...Ts{3:*}`, `check` rejects where it is declared (`generic.argument_count`): no length it admits fits. `flagged` counts its `bool` with the pack: `flagged((1,))` is accepted, and `flagged((1, 2))`, whose list is three, rejects at that call (`generic.argument_count`), the report naming `Pair<bool, ...Ts>` |
| I11 | `second_of`, below, with `bid` a connection of `f64` and `tick` a `signal` | `second_of` is accepted where declared, and so is `second_of(bid, bid)`. `second_of(tick, bid)` rejects at that call (`signal.position`), the report naming the instance and the entry `x`: `tuple<signal, f64>` is no type (EXPR-8) |
| I12 | `twice` and `entire`, below, with `const fn double<V>(x: V) -> V => x`, `count` a connection of `i64` and `q` one of a struct `Quote` | `twice` is accepted where declared, and so is `twice(count)`. `twice(q)` rejects at that call (`payload.unguarded`), the report naming the instance and the read `double(a)`. With `when all_valid(a)`, `twice` rejects where it is declared (`endpoint.argument`). `entire` is judged where it is declared (D1), since its `requires` makes `S` a struct: it is accepted as written, and with `when valid(a)` it rejects there (`payload.unguarded`), with no call |
| I13 | `const fn total<T>(a: T, b: T) -> T requires add_(T, T) -> T => a + b` and `const fn twice<T>(a: T) -> T => total(a, a)` | `twice` is accepted where declared, and so is `twice(2)`. `twice(true)` rejects at that call (`requires.unmet`), the report naming the instance, `total` and the requirement `add_(T, T) -> T` |
| I14 | `const fn distinct<T>(a: T, b: T) -> i64 { let found: set<T> = {a, b} return len(found) }`, each statement on a line of its own | Accepted where declared, and `distinct(1, 2)` is 2. `distinct(1.5, 2.5)` rejects at that call (`key.unstable`), the report naming the instance and `set<T>` |
| I15 | `const fn added<R>(row: R) -> f64 { let more: struct{...R, score: f64} = {...row, score: 0.5} return more.score }`, each statement on a line of its own, with `struct Trade { price: f64 }` and `struct Scored { score: f64 }` | Accepted where declared, and `added(Trade(price: 1.0))` is 0.5. `added(Scored(score: 1.0))` rejects at that call (`field.duplicate`), the report naming the instance, `struct{...R, score: f64}` and `score` |

```hgl
const fn pick<const K: i64>(v: i64) -> str {
    switch v {
        case 1: return "one"
        case K: return "other"
    }
    return "none"
}

fn watch<T>(x: T) -> bool {
    when modified(x) {
        let d: result<delta<T>, error> = delta_value(x)
        return true
    }
}

const fn check<...Ts>(xs: tuple<...Ts>) -> bool {
    let p: Pair<...Ts>? = null
    return true
}

const fn flagged<...Ts>(xs: tuple<...Ts>) -> bool {
    let p: Pair<bool, ...Ts>? = null
    return true
}

fn second_of<T>(x: T, bid: f64) -> f64 => (x, bid)[1]

fn twice<T>(a: T) -> T {
    when valid(a) { return double(a) }
}

fn entire<S>(a: S) -> S requires S in struct {
    when all_valid(a) { return double(a) }
}
```

Conformance planned.

An instance checked for what its candidate asks (GEN-7): with
`operator bump<T>(value: T) -> i64`, a candidate for every `T`, and one
that marks its parameter, `impl const fn bump(var value: i64) -> i64`,
the body of `const fn through<T>(value: T) -> i64 => bump(value)` is
admitted by the first. `through("a")` selects it. `through(3)` selects
the second, whose `var` parameter the immutable `value` cannot be given:
that instance rejects (`binding.immutable`), as `bump(value)` written
with an `i64` parameter would.

An instance checked for the result its candidate gives (GEN-7):

```hgl
operator fetch<T, R>(value: T) -> R

impl const fn fetch<T>(value: T) -> i64 => 5

impl const fn fetch(value: i64) -> str => "other"

const fn inferred<T>(value: T) -> i64 {
    let answer = fetch(value)
    return answer
}

operator items_of<T, C>(value: T) -> C

impl const fn items_of<T>(value: T) -> list<i64, 2> => [1, 2]

impl const fn items_of(value: i64) -> list<i64, 3> => [value, value + 1, value + 2]

const fn first_of<T>(value: T) -> i64 => items_of(value)[0]
```

Both declarations are accepted: the first candidate of each takes every
`T`. `inferred("s")` is 5. The instance `inferred(3)` makes selects the
second candidate, so `answer` is a `str` there, which `return answer`
does not fit (EXPR-5): that instance rejects at `inferred(3)`, the call
that makes it, with `type.mismatch`, as the body written with an `i64`
would, and the report names the instance and `fetch(value)`, the call
in the body. With
`let answer: i64 = fetch(value)` the call requests an `i64`, which the
second candidate does not give, and the instance selects the first
(GEN-5): `inferred(3)` is 5. `first_of(5)` is 5 and `first_of("s")` is
1: each instance indexes the list its own candidate gives. Conformance
planned.

Accepted value-function fragments for the order of GEN-2, with
`const fn same<T>(left: T, right: T) -> T`,
`const fn repeat<T>(n: i64) -> list<T>`, and `count` an `i64` in scope:

```hgl
same<f64>(1, 2)
let real: f64 = same(1, 2)
same(1, 2)
let names: list<str> = repeat(3)
```

T is `f64` as written; `f64` as the place expects, each literal taken as
an `f64`;
`i64` from the `1`; and `str` as the place expects.
`same(right: 1, left: 2.0)` is an `f64`: `left` is declared first and
decides T, and the `1` is taken as an `f64`. Deliberate rejections: `same("a", 1)`,
at the `1`;
`let real: f64 = same(1, count)`, at `count`, which is no literal; and
`let names = repeat(3)`, which leaves T unresolved (`generic.unresolved`).

Accepted declaration fragments, nullable places of a result that is a type
parameter and nothing more (GEN-2):

```hgl
const fn same<T>(a: T, b: T) -> T => a
const fn larger<T>(a: T, b: T) -> T
    requires T in {i64, f64} => if a < b { b } else { a }

const fn kept(a: i64, b: i64) -> i64? => same(a, b)
const fn best(a: i64, b: i64) -> i64? => larger(a, b)
```

In `kept` the arguments decide T, an `i64`, and the result fits the `i64?`
place (TYPE-14), as it does in `let x: i64? = same(a, b)` and as an
argument for an `i64?` parameter. In `best` T is `i64` too, and the
membership holds (GEN-3), as it would not of an `i64?`.
`same<i64?>(a, b)` is an `i64?` as written. Conformance planned.

Accepted declaration fragments, each with a default on a generic value
parameter (GEN-2):

```hgl
const fn keep<const size: i64 = 3>(values: list<f64>) -> list<f64> => values
struct Window<const size: i64 = 3> { values: list<f64, size> }
operator window<T, const size: i64 = 3>(value: T) -> list<T, size>
```

`keep(xs)` has `size` 3 and `keep(xs, size: 5)` has it 5. `value: Window`
is a `Window<3>`, and `Window<5>` is as written. `let xs = window<f64>(x)`
requests a `list<f64, 3>`; `window<f64, 5>(x)` a `list<f64, 5>`; and
`let ys: list<f64, 5> = window<f64>(x)` a `list<f64, 5>`, since the place
says what `size` is before the default does, of a function as of an
operator (GEN-8): with
`const fn sized<T, const size: i64 = 3>(value: T) -> list<T, size>`,
`let ws: list<f64, 5> = sized<f64>(x)` has `size` 5. An argument does too: for
`operator copy<const size: i64 = 3>(value: list<f64, size>) -> list<f64, size>`
and a `list<f64, 5>` `xs`, `copy(xs)` requests a `list<f64, 5>`.
Deliberate rejections:
`value: Box` for `struct Box<T>`, whose parameter has no default and which
a type position does not infer; and `let zs: list<f64, 5> = window<f64, 3>(x)`,
where what the call writes decides and the place then expects another size.

```hgl
const fn pinned<const N: i64 = 4>() -> i64 requires N == 3 => N
const fn linked<const N: i64, const M: i64 = 3>() -> i64 requires N == M => N
const fn both<const N: i64 = 2, const M: i64 = 3>() -> i64 requires N == M => N
const fn dep<const N: i64 = 1, const M: i64 = N>() -> i64 requires N == 5 => M
```

- `pinned()` is 3: the equality resolves N, so its default is not taken.
- `linked()` is 3: nothing resolves M, it takes 3, and the equality then binds N.
- `both<4>()` is 4: N is written, the equality binds M, and no default is taken.
- `dep()` is 5: the equality resolves N, and M's default is of that.
- Deliberate rejection: `both()`, where N is 2 and M is 3 (`requires.unmet`);
  it rejects the same with M declared first.

Accepted declaration fragments, generic value arguments that are one
constant or two (GEN-13, UNIT-13):

```hgl
struct Scaled<const k: f64> { value: f64 }
const fn reciprocal<const k: f64>() -> f64 => 1.0 / k
```

`Scaled<1>`, `Scaled<1.0>` and `Scaled<1.00>` are one type, and
`reciprocal<1>()` and `reciprocal<1.0>()` call one instance.
`reciprocal<0.0>()` is positive infinity and `reciprocal<-0.0>()` negative
infinity, whichever is called first. With `requires k == 0.0` added,
`reciprocal` admits both of those calls (GEN-3). Deliberate rejection: a
`Scaled<-0.0>` where a `Scaled<0.0>` is expected (`type.mismatch`).

Deliberate rejection, declaration fragments, a generic whose instances
never end (GEN-13):

```hgl
const fn climb<const N: i64>(x: i64) -> i64 {
    if x <= 0 { return N }
    return climb<N + 1>(x - 1)
}

const fn climbed() -> i64 => climb<0>(3)
```

`climb<N>` calls for `climb<N + 1>` whatever `x` is, so the call
`climb<0>(3)` makes `climb<0>`, `climb<1>`, `climb<2>` and on without end
when the program is compiled, and the program rejects, though a run of it
would return 3 once `x` reached zero. It rejects with the code
`generic.instance_limit`, at that call, which makes the first of them.

Accepted value-function fragments for a symbol as its call, with `n` an
`i64`, `xs` a `list<f64>`, and structs `Round` and `Square` that inherit
from the abstract `Shape`:

```hgl
let a: f64 = n + 1
let b = xs == [1, 2]
let c: f64 = 1 + 2
let d = round == shape
```

`n + 1` is `add_(n, 1)`: its place requests an `f64`, and the candidate for
an `i64` and an `f64` takes the `1` widened. `[1, 2]` is read as the
`list<f64>` its parameter is. `1 + 2` ties three candidates that give an
`f64`, and selects the one that takes both literals as an `f64`.
`round == shape` compares two `Shape`: the second operand widens what the
first decided, as `shape == round` decides it outright. Deliberate
rejections: `n //{zero: .nan} 2`, where a division of two `i64` takes the
`2` as the `i64` it is and none admits `.nan` (`operator.no_candidate`); and
`round == square`, two structs of which neither inherits from the other.

Accepted declaration fragments illustrating kind inference and constraints:

```hgl
struct Box<T> { value: T }
const fn boxed() -> Box<i64> => Box<i64>(value: 7)

fn preserve<T, N>(items: list<T, N>) -> list<T, N> => items

fn numeric<T>(value: T) -> T requires T in {i64, f64} { return value }

const fn configuration<N>() -> bool requires type(N) in {i64, f64} { return true }
```

`Box<i64>(value: 7)` constructs the declared generic type; its angle brackets
are not comparisons. In `preserve`, T is a type and N is a compile-time integer
size. In `configuration`, N is a compile-time value restricted to those ordinary types;
its value must still be resolved under GEN-2. These are source illustrations,
not execution claims. Deliberate source rejections: under GEN-13, using the
same generic as both an element type and a list size; under GEN-3, a call of
`numeric` with a `str`, whose `requires` does not hold (`requires.unmet`).
Conformance is planned.

Accepted declaration fragments illustrating pack cardinality:

```hgl
operator first_of<T>(values: ...T{1:*}) -> T

operator pair_of<...Ts{2}>(values: ...Ts) -> str

operator labelled<...Fields>(values: ...{Fields}{1:4}) -> str
```

`first_of` takes one or more values of one type. `pair_of` takes exactly two
values, of the two types in `Ts`. `labelled` takes one to four named
arguments and keeps their names. Deliberate rejection, in parsing: a
cardinality on a parameter that is no pack, as in `value: f64{2}`.

Deliberate rejections at a call (GEN-10, `pack.cardinality`), given
`const fn pair(items: ...i64{2}) -> i64`: `pair(1)` gives its pack one
argument where it takes two, reported at the closing parenthesis, and
`pair(1, 2, 3)` gives it three, reported at `3`. `pair(1, 2)` is accepted.

Accepted illustration, complete module, a requirement of every field's
type (GEN-10, GEN-16):

```hgl
module examples.field_types

abstract struct Tagged {
    tag: bytes
}

struct Row {
    x: i64
}

struct Raw {
    x: bytes
}

struct Empty {}

struct Entry : Tagged {
    count: i64
}

operator leaf<T>(value: T) -> str
impl const fn leaf(value: i64) -> str => "an integer"

operator shown<T>(value: T) -> str
impl const fn shown<S>(value: S) -> str
    requires S in struct && each T in field_types(S) { leaf(T) -> str }
    => "a struct"

const fn has_text<T>(value: T) -> bool requires shown(T) -> str => true

test fields {
    assert shown(Row(x: 7)) == "a struct"
    assert shown(Empty()) == "a struct"
    assert has_text(Row(x: 7))
}
```

`leaf` has a candidate for an `i64` alone, and `shown` one for a
struct alone, so the view is read of structs only. The view of `Row` is
`i64`, which `leaf` has a candidate for: the requirement holds, the
struct candidate takes a `Row`, and `has_text` admits one. `Empty` has
no field, and an `each` over none holds. Deliberate source rejections,
each at the call written: `shown(raw)` (`operator.no_candidate`) and
`has_text(raw)` (`requires.unmet`), of a `Raw`, whose field is a `bytes`
that `leaf` has no candidate for, so the struct candidate is none for a
`Raw`, though `has_text` calls nothing; and `shown(entry)`
(`operator.no_candidate`), of an `Entry`, whose view is `bytes`, `i64`,
the parent's field first, and fails at the `bytes` as `Raw` does.
Conformance planned.

Accepted illustration, complete module, abstract and concrete struct categories
(GEN-3, GEN-10):

```hgl
module examples.abstract_category

abstract struct Leg {}

struct Fixed : Leg {
    rate: f64
}

struct Timed : Leg {
    rank: i64
    at: zoned_datetime
}

operator ordered_field<T>(value: T) -> bool
impl const fn ordered_field(value: i64) -> bool => true
impl const fn ordered_field(value: f64) -> bool => true

operator pair_kind<L, R>(lhs: L, rhs: R) -> str

impl const fn pair_kind<S>(lhs: S, rhs: S) -> str
    requires S in abstract struct => "abstract"

impl const fn pair_kind<S>(lhs: S, rhs: S) -> str
    requires S in struct && each T in field_types(S) { ordered_field(T) -> bool }
    => "concrete"

const fn as_legs(lhs: Leg, rhs: Leg) -> str => pair_kind(lhs, rhs)

const fn any_struct<S>(value: S) -> bool
    requires S in struct || S in abstract struct => true

const fn leg_seen(value: Leg) -> bool => any_struct(value)

test selection {
    let low = Fixed(rate: 1.0)
    let high = Fixed(rate: 2.0)
    let london = Timed(rank: 1, at: @2026-09-03T09:30+01:00[Europe/London])
    assert as_legs(low, london) == "abstract"
    assert pair_kind(low, high) == "concrete"
    assert leg_seen(low)
    assert any_struct(low)
}
```

`Leg` is in `abstract struct` and not in `struct`, so `(Leg, Leg)` in
`as_legs` selects only the first candidate of `pair_kind` even though `Leg`
has no fields (`each` over none holds, GEN-10), with no tie. `Fixed` is in
`struct` and not in `abstract struct`, and `field_types(Fixed)` is `f64`, so
`(Fixed, Fixed)` in `pair_kind(low, high)` selects only the second candidate.
`any_struct` admits both `Leg` in `leg_seen` and `Fixed` in
`any_struct(low)`. Deliberate source rejection, at the call
(`operator.no_candidate`): `pair_kind(london, london)` of `(Timed, Timed)`,
since `Timed` is not in `abstract struct` and `field_types(Timed)` includes
`zoned_datetime`, which has no candidate of `ordered_field`, so neither
candidate is admitted. Conformance planned.

Accepted illustration, complete module, a loop under `each` over a value typed
as an abstract struct (GEN-10, CTRL-15):

```hgl
module examples.abstract_field_loop

abstract struct Root {
    id: i64
}

abstract struct Base : Root {
    x: i64
}

struct Child : Base {
    y: str
}

operator leaf<T>(value: T) -> str
impl const fn leaf(value: i64) -> str => "i64"

const fn field_summary<S>(value: S) -> str
    requires each T in field_types(S) { leaf(T) -> str }
{
    var out = ""
    for name, field in value {
        out += name + ":" + leaf(field) + ";"
    }
    return out
}

const fn base_summary(value: Base) -> str => field_summary(value)

test abstract_fields {
    let child = Child(id: 1, x: 2, y: "skip")
    assert base_summary(child) == "id:i64;x:i64;"
}
```

`base_summary` calls `field_summary` with `S` bound to the abstract struct
`Base`. `field_types(Base)` is `i64, i64` (`id` inherited from `Root` and `x`
declared by `Base`), which `leaf` has a candidate for, so the `requires` holds.
The `for name, field in value` loop in `field_summary` visits only `id` and
`x` in that order and skips `Child`'s child-only field `y`. Deliberate source
rejection, at the call when the program is compiled (GEN-3, GEN-10,
`requires.unmet`): `field_summary(child)`, where `S` binds to `Child`, whose
`field_types(Child)` includes `str` for `y`, which `leaf` has no candidate for.
Conformance planned.

Accepted declaration fragments, a repeated requirement through
`field_types` with no negation that makes a requirement on the way fail
(GEN-10):

```hgl
struct R {
    x: i64
}

operator a<A, B>(x: A, y: B) -> str
operator b<A, B>(x: A, y: B) -> str

impl const fn a<A>(x: A, y: R) -> str
    requires each T in field_types(R) { b(T, T) -> str } => "a2"

impl const fn b<B>(x: i64, y: B) -> str => "b1"
impl const fn b<A>(x: A, y: i64) -> str requires a(R, R) -> str => "b2"
```

The declarations reject nothing: a `requires` is tested where a call or
a requirement asks. Deliberate source rejections, each at the call
written (GEN-10; GEN-24, proposed: `requires.cycle`): `b(1, 2)` and
`a(R(x: 1), R(x: 2))`. For `b(1, 2)`, `b2` asks `a(R, R)`, whose
candidate asks `b(i64, i64)` of the field, which comes back to `b2`:
counted, `b2` ties with `b1` and `b(i64, i64)` does not hold; left out,
`b1` alone takes it and it holds. `a(R(x: 1), R(x: 2))` rejects the same
way from the other side: counted, `a2` makes `b2` hold, so `b(i64, i64)`
ties `b1` and `b2` and does not hold; left out, `b2` does not hold and
`b1` alone takes `b(i64, i64)`. A struct that holds itself (TYPE-6)
stays accepted: there the requirement on the way holds with the repeat
counted. Conformance planned.

Accepted declaration fragments, a candidate that gives a nullable where
its value is expected (GEN-5, ERR-12):

```hgl
operator maybe<X>(x: X) -> i64?

impl const fn maybe(x: i64) -> i64? => x

const fn required(value: i64) -> i64 => maybe(value)
```

`maybe(value)` selects the one candidate, which gives an `i64?`; the
`i64` its place expects is read from it, and a null fails the read with
`value.null`. The place takes no part in the selection: a candidate that
gave an `i64` would be no better met by it.

Accepted and rejected calls, the types written for a type pack (GEN-8),
given `const fn f<...Ts>(items: ...Ts) -> i64`: `f(1, true)` resolves `Ts`
as `i64, bool` from its arguments, and `f<i64, bool>(1, true)` writes the
same. `f<i64>(1, true)` rejects at `true`: the pack is `i64` alone, and
one argument more is given than it takes (`pack.cardinality`).
`f<i64>(true)` rejects too, the one argument being no `i64`
(`type.mismatch`).

Accepted illustration, complete module, a type pack among type arguments
(GEN-10):

```hgl
module examples.pack_expansion

struct Pair<A, B> {
    first: A
    second: B
}

struct Row<...Ts> {
    cells: tuple<...Ts>
}

struct Tagged<...Ts> {
    cells: tuple<str, ...Ts>
}

const fn echo<...Ts>(value: tuple<...Ts>) -> tuple<...Ts> => value

const fn row<...Ts>(value: tuple<...Ts>) -> Row<...Ts> => Row<...Ts>(cells: value)

const fn pairs<...Ts{2}>(value: tuple<...Ts>) -> bool {
    let pair: Pair<...Ts>? = null
    return true
}

test expansion {
    let same = echo((1, "a"))
    let same_typed: tuple<i64, str> = same
    let none = echo(())
    let none_typed: tuple<> = none
    let cells = row((1, "a"))
    let cells_typed: Row<i64, str> = cells
    let tagged = Tagged<i64, bool>(cells: ("n", 1, true))
    assert same[1] == "a"
    assert cells.cells[0] == 1
    assert tagged.cells[2]
    assert pairs((1, "a"))
}
```

Each `let` with no annotation gives its call no place to resolve `Ts`
from (GEN-2), so the argument binds it. `echo((1, "a"))` binds `Ts` to
`i64` and `str`, and gives a `tuple<i64, str>`; `echo(())` binds it to
the empty pack. In that instance of `row`, `Row<...Ts>` is
`Row<i64, str>`. `Tagged<i64, bool>` has a field of
`tuple<str, i64, bool>`. In `pairs`, `Pair<...Ts>` gives `Pair` the two
types its pack holds. Deliberate rejections where the program is compiled
(GEN-10): `value: tuple<Ts>` in `echo` and `let pair: Pair<Ts>? = null` in
`pairs`, each a pack's name with no `...`, at `Ts` (GEN-28, proposed:
`pack.unexpanded`); `value: list<Ts>`, a pack where one type is written
(`type.not_a_type`); and `pairs` declared with `...Ts{3:*}`, of which no
length fits `Pair` (`generic.argument_count`). Conformance planned.

Proposed illustration, complete module, a pattern and a pack that holds
its entries under names (GEN-10, GEN-17, GEN-29 to GEN-32):

```hgl
module examples.pack_patterns

const fn columns<...Ts>(value: tuple<...list<Ts>>) -> tuple<...list<Ts>> => value

const fn sample<R, ...Ps>(f: const fn(...{Ps}) -> R, given: tuple<...Ps>) -> bool => true

const fn sized<...Ks>(kwargs: ...{Ks}) -> bool
    requires tuple<...Ks> == tuple<i64, str> => true

const fn after_flag<...Ts>(value: tuple<bool, ...Ts>) -> bool
    requires tuple<...Ts> == tuple<i64, str> => value[0]

const fn defaulted<...Ks>(defaults: tuple<...Ks>, kwargs: ...{Ks}) -> bool
    requires any k in arg_keys(Ks) { k == "size" }
          && any k in arg_keys(Ks) { k == "side" } => true

const fn echo<...Ts>(value: tuple<...Ts>) -> tuple<...Ts> => value

const fn relay<...Us>(xs: tuple<...Us>) -> tuple<...Us> => echo<...Us>(xs)

const fn split<...As, ...Bs>(value: tuple<...As, ...Bs>) -> bool => true

const fn scaled(scale: f64, count: i64) -> f64 => scale

test patterns {
    let ints = [1, 2]
    let names = ["a"]
    let both = columns((ints, names))
    let both_typed: tuple<list<i64>, list<str>> = both
    assert sample(scaled, (2.0, 3))
    assert sized(size: 2, side: "bid")
    assert after_flag((true, 1, "a"))
    assert defaulted((0, ""), size: 2, side: "bid")
    let relayed = relay((1, "a"))
    let relayed_typed: tuple<i64, str> = relayed
}
```

`columns((ints, names))`, with no place to resolve `Ts` from, binds it
to `i64` and `str` from the lists' element types. `Ps` is the parameters
of `scaled`, `scale: f64` and
`count: i64`, and `tuple<...Ps>` is `tuple<f64, i64>`, their types
without their names. `Ks` is `size: i64` and `side: str`, and
`tuple<...Ks>` is `tuple<i64, str>`. `after_flag` binds `Ts` to the
types its `bool` leaves, `i64` and `str`. In `defaulted`, the tuple
decides the types of `Ks`, `i64` and `str`, and the named arguments give
them the keys `size` and `side`, which its `requires` reads: with the
positions 0 and 1 for keys it would not hold. `relay` writes the pack of
`echo` whole, and its call is judged where `relay` is declared.
Deliberate rejections where the
program is compiled: `sample(scaled, (2.0, "a"))`, a `str` where
`count`'s `i64` stands (`type.mismatch`);
`sized(side: "bid", size: 2)`, whose pack is in the
order given and makes `tuple<str, i64>`, and `after_flag((true, 1))`,
whose pack is `i64` alone (`requires.unmet`);
`defaulted((0, ""), size: 2, side: "bid", more: 1)`, one entry more
than the tuple decided, at `more` (`pack.cardinality`), and
`defaulted((0, ""), size: 2, side: 3)`, an
`i64` where it decided a `str` (`type.mismatch`);
a body `=> f<...Us>(1)` in a `relay` that gives an `i64`, with
`const fn f<...Ts>(items: ...Ts) -> i64`, where `relay` is declared, at
`1`, since a `Us` may hold none (`pack.cardinality`), and
`same<...Us>(xs, xs)` there, with `const fn same<T>(a: T, b: T) -> T`,
whose `T` is no pack, at its `...` (`generic.argument_count`);
`split((1, "a"))`, whose two expansions fix no split
(`generic.unresolved`);
`value: tuple<...i64>`, a pattern that names no pack, and
`value: tuple<...tuple<...Ts>>`, whose pack is the inner expansion's,
each at its first `...` (`pack.undeclared`);
`value: tuple<...Pair<As, Bs>>` in a declaration of
`<...As, ...Bs>`, with the `Pair` above, a second pack in the pattern, at
`Bs` (`pack.unexpanded`); and `held: tuple<...{Ks}>`, the form in braces
among type arguments, at `{` (`syntax.expected_token`). Conformance
planned.

Deliberate rejection (ERR-15, `operator.ambiguous`), a candidate whose
condition admits two arrangements:

```hgl
operator read_one<X, Y>(left: X, right: Y) -> i64

impl const fn read_one<T, U>(left: T, right: U) -> i64
    requires (T in {result<i64, error>} && U in {i64})
          || (T in {i64} && U in {result<i64, error>}) => 0
```

Given two `result<i64, error>`, `read_one(left, right)` could hold the
left whole and take the right's `i64`, or the reverse, and each could
raise a different error: the call rejects. `read_one(left, 3)` and
`read_one(3, right)` are accepted, each fitting one way. A candidate that
means one arrangement says so in its condition, with the first
alternative alone.

Deliberate rejection (GEN-6; GEN-22, proposed: `impl.pack`), given
`operator first_of<T>(values: ...T{1:*}) -> T`:
`impl const fn first_of(values: i64) -> i64`, a fixed parameter where the
operator declares a pack, reported at `values`.
`impl const fn first_of(values: ...i64{1}) -> i64`, a pack of one, is
accepted.

Deliberate rejection (FN-8, `pack.duplicate`):
`const fn either(a: ...i64{0:1}, b: ...i64{0:1}) -> i64`, a second
positional pack, reported at `b`: `either(1)` could give its argument to
either. `const fn both<...Fields>(items: ...i64, named: ...{Fields}) -> i64`,
one pack of each kind, is accepted.

Accepted declaration fragments, a function's parameters read as a named
pack (GEN-17) and a pack declared for the function (FN-8):

```hgl
operator call_through<R, ...Ps, ...As>(f: fn(...{Ps}) -> R, args: ...{As for f}) -> R
    requires each arg in arg_keys(As) { As[arg] == Ps[arg] }

operator each_key<K, R, ...Ps, ...As, const key: str = "key">(
    f: fn(...{Ps}) -> R,
    args: ...{As for f without key},
) -> dict<K, R>
    requires each arg in arg_keys(As) {
        As[arg] == Ps[arg] || As[arg] == dict<K, Ps[arg]>
    }
```

Given `fn scaled(price: f64, factor: f64) -> f64`, a call
`call_through(scaled, quote, factor: two)` binds `Ps` to `price: f64` and
`factor: f64`. Its arguments are matched as a call of `scaled` matches
them, so `As` is `price` and `factor` too, each the type of the
connection given, and the `requires` holds where both are `f64`.
Deliberate rejections: `call_through(scaled, quote)`, which gives `factor`
nothing, as `scaled(quote)` does not (`argument.missing`);
`call_through(scaled, quote, rate: two)`, which names no parameter of
`scaled` (`argument.unknown`); and `call_through(scaled, label, two)` with
`label` a connection of `str`, where the operator's `requires` does not
hold (`operator.no_candidate`, GEN-3, condition 3).

`each_key` leaves the parameter its `key` names out of the matching.
Given `struct Order { qty: i64 }`,
`fn handled(key: str, order: Order) -> f64` and `orders` a
connection of `dict<str, Order>`, `each_key<str>(handled, orders)`
matches `orders` to `order`, the first parameter the matching has: `As`
is `order: dict<str, Order>`, which the second alternative of the
`requires` admits, K being the `str` the call writes. K is written, or
given by the call's place, `let prices: dict<str, f64> =
each_key(handled, orders)`: it stands only in the result and under the
`||` of the `requires`, which tests what is resolved and resolves
nothing (GEN-3c, condition 2), so a call that gives it neither way, with
no candidate that fixes K, rejects (`operator.no_candidate`, GEN-3c). Given
`fn tracked(id: str, order: Order) -> f64`,
`each_key<str>{key: "id"}(tracked, orders)` leaves out the parameter `id`
of `tracked` instead (EXPR-10), and matches `orders` to `order` as before.

Accepted declaration fragments, `any` (GEN-10) and a law predicate
(GEN-18):

```hgl
operator keyed<K, R, ...Ps, ...As>(
    f: fn(...{Ps}) -> R,
    args: ...{As for f},
) -> dict<K, R>
    requires any arg in arg_keys(As) { As[arg] in {dict<K, Ps[arg]>, dict<K, strip_null(Ps[arg])>} }
          && each arg in arg_keys(As) { As[arg] in {Ps[arg], strip_null(Ps[arg]),
                                                   dict<K, Ps[arg]>, dict<K, strip_null(Ps[arg])>} }

operator fold<V, const associative: bool = associative(f)>(
    f: fn(V, V) -> V,
    items: list<V>,
) -> V

impl const fn fold<V, const associative: bool = associative(f)>(
    f: const fn(V, V) -> V,
    items: list<V>,
) -> V requires associative { return items[0] }
```

Given `fn scaled(price: f64, factor: f64) -> f64`, `prices` a connection
of `dict<str, f64>` and `two` one of `f64`, `keyed(scaled, prices, two)`
holds its `any` at `price`, the first argument that is a dictionary of
its parameter's type: the first alternative, `dict<K, Ps[arg]>`, holds
for `prices`, and binds K as `str`; the call writes no type.
The `each` then admits `two`, whole. Deliberate rejections:
`keyed(scaled, one, two)` with both an `f64`, where the `any` holds for
no argument, and the `requires` being the operator's own the call has
no candidate (`operator.no_candidate`, GEN-3, condition 3); and
`keyed(scaled, prices, by_id)` with
`by_id` a connection of `dict<i64, f64>`, where the `each` holds with
neither key type the `any` offers: with K as `str` it does not admit
`by_id`, and with K as `i64` it does not admit `prices`
(`operator.no_candidate`).

Accepted illustration, a fragment (GEN-3, GEN-10), with `keyed` above:

```hgl
const fn or_zero(x: i64?) -> i64 {
    if x != null { return x }
    return 0
}
const fn sum_or(a: i64?, b: i64?) -> i64 => or_zero(a) + or_zero(b)
const fn whole_or(name: str, a: i64?) -> i64 => or_zero(a)
const fn str_or(a: i64?, s: str?) -> i64 => or_zero(a)

fn joined(xs: dict<str, i64>, ys: dict<str, i64>) -> dict<str, i64> {
    let out = keyed(sum_or, xs, ys)
    return out
}
fn whole(names: dict<str, str>, k: i64) -> dict<str, i64> {
    let out = keyed(whole_or, names, k)
    return out
}
fn two_types(k: i64, names: dict<str, str>) -> dict<str, i64> {
    let out = keyed(str_or, k, names)
    return out
}
fn own(xn: dict<str, i64?>, k: i64) -> dict<str, i64> {
    let out = keyed(sum_or, xn, k)
    return out
}
```

Each call's `requires` holds for the connections the call gives, and
each stands in an unannotated `let`, so no type is expected of its
result and the `any` alone resolves K.
`keyed(sum_or, xs, ys)` holds its `any` at `a`: `xs` is no `dict<K, i64?>`
but is a `dict<K, i64>`, so the second alternative binds K as `str`, and
the `each` admits both arguments as `dict<K, strip_null(i64?)>`.
`keyed(whole_or, names, k)` holds it at `name`, the first alternative,
`names` being a `dict<K, str>`, and admits `k` whole, as
`strip_null(i64?)`. `keyed(str_or, k, names)` holds it at `s`: `k` is no
dictionary, and `names`, a `dict<str, str>`, is a `dict<K, str>` and no
`dict<K, str?>`, so the second alternative binds K as `str`, and `k` is
`strip_null(i64?)`. `keyed(sum_or, xn, k)` holds it at `a`, the first
alternative: `xn` is a dictionary of the parameter's own type,
`dict<K, i64?>`, and `k` is `strip_null(i64?)`. Deliberate rejection:
`keyed(str_or, names, k)`, the same arguments reversed, where no
argument is a dictionary of either listed type and the `any` holds for
none (`operator.no_candidate`).

Proposed illustration (GEN-34, GEN-35, FN-17), with `keyed` above, `prices` and
`costs` connections of `dict<str, f64>`, and
`operator total<L, R, O>(lhs: L, rhs: R) -> O` with a candidate over two
`f64` returning `f64` and one over an `f64` and a `dict<str, f64>`
returning `dict<str, f64>`:
`keyed(total, prices, costs)` gives `total` bare, and `costs` fits the
`each`'s alternatives; the two that name `strip_null(Ps[arg])` supply
nothing, `Ps[arg]` being unresolved (GEN-35). Of the two that remain, the
more specific, `dict<K, Ps[arg]>`, fits the complete function type (FN-22)
and resolves the type of `rhs` as `f64`, and the call selects the
candidate over two `f64`. In a place expecting
`dict<str, dict<str, f64>>`, that candidate's result conflicts with the
requested type. The next compatible
interpretation, from a less specific alternative (FN-23), gives `costs`
whole and still splits `prices`.
`keyed(total<f64, dict<str, f64>>, prices, costs)` writes the types first
and selects that whole-costs interpretation directly.

With `operator plus<T>(a: T, b: T) -> T properties<i64> { associative }`
and a candidate of it over `i64`, `fold(plus, xs)` takes `associative`
as true from `plus`'s declaration, and the candidate's `requires` holds.
`fold(fn(a, b) => a - b, xs)` takes it as false, an anonymous function
declaring no law, and has no candidate (`operator.no_candidate`).
`fold{associative: true}(fn(a, b) => a + b, xs)` gives it, and is
accepted: the caller answers for the law.

Accepted declaration fragment, a property clause for two domains (GEN-9):

```hgl
operator combined<T>(a: T, b: T) -> T
    properties<i64, f64> { associative, commutative, identity = 0 }
```

Both laws and the identity are declared for `i64` and for `f64`: the
identity `0`, and `0.0` (EXPR-5). Deliberate rejections, where the
operator is declared: `identity = "zero"`, a `str` (`type.mismatch`); and
a further clause `properties<f64> { associative }`, a second for `f64`,
`properties<i64, i64>`, and `{ associative, associative }`
(`property.duplicate`). Conformance planned.

Accepted declaration fragment, a configuration parameter beside a pack
declared for a function (FN-18):

```hgl
operator each_wanted<K, R, ...Ps, ...As, const key: str = "key">{
    const strict: bool = true,
    keys: set<K>? = null,
}(
    f: fn(...{Ps}) -> R,
    args: ...{As for f without key},
) -> dict<K, R>
    requires each arg in arg_keys(As) {
        As[arg] == Ps[arg] || As[arg] == dict<K, Ps[arg]>
    }
```

Given `struct Order { qty: i64 }`,
`fn handled(key: str, order: Order) -> f64`,
`fn tracked(id: str, order: Order) -> f64`, `orders` a connection of
`dict<str, Order>`, and `wanted` and `allowed` connections of `set<str>`,
`each_wanted{keys: wanted}(handled, orders)` gives `keys`, which also
resolves K as `str` (GEN-2): no type is written. `key` is a generic value
parameter, since the pack's `without` reads it when the call is compiled;
`strict` is read by the operator's implementation alone, so it is a
configuration parameter, `const` since it is fixed when the graph is
built. A call gives all three in its braces alike:
`each_wanted{key: "id", strict: false, keys: wanted}(tracked, orders)`.
Everything in the parentheses after `handled` is `handled`'s own.
Given `fn found(order: Order, keys: set<str>) -> f64`,
`each_wanted{keys: wanted}(found, orders, keys: allowed)` gives the
operator its `keys` in the braces and `found` its parameter `keys` in
the parentheses: the two do not meet. Deliberate rejection:
`each_wanted(handled, orders, wanted)`, a third argument where `handled`
has no parameter left to take it (`argument.unexpected`): a configuration
parameter is not given by position.

`without` takes several names, or a set of them:

```hgl
operator each_slot<R, ...Ps, ...As, const key: str = "key", const index: str = "index">(
    f: fn(...{Ps}) -> R,
    args: ...{As for f without key, index},
) -> list<R>

operator each_given<R, ...Ps, ...As, const given: set<str> = {"key", "index"}>(
    f: fn(...{Ps}) -> R,
    args: ...{As for f without given},
) -> list<R>
```

Both leave out the parameters named `key` and `index` where the function
has them. Given `struct Order { qty: i64 }`,
`fn placed(index: i64, key: str, order: Order) -> f64`, `orders` a
connection of `dict<str, Order>` and `slots` one of `i64`,
`each_slot(placed, orders)` and `each_given(placed, orders)` match
`orders` to `order`. `each_given{given: {"key",}}(placed, slots, orders)`
leaves out `key` alone, and so matches `slots` to `index`.

Accepted declaration fragment, a value candidate and a temporal candidate of
one operator (GEN-4, GEN-5):

```hgl
operator doubled<T>(value: T) -> T

impl const fn doubled(value: i64) -> i64 => value * 2

impl fn doubled(value: f64) -> f64 => value * 2.0
```

`doubled(21)` in a `const fn` or a runtime body selects the value candidate.
In composition, `doubled(count)` for a temporal `count` of `i64` selects it
too and lifts it, and `doubled(price)` for a temporal `price` of `f64`
selects the temporal candidate. With `impl fn doubled(value: i64) -> i64`
declared too, `doubled(count)` in composition selects that temporal
candidate, and `doubled(21)` in a `const fn` still the value one.
Deliberate rejection: `doubled(1.5)` in a `const fn`, where no value
candidate takes an `f64`.

Accepted illustration, complete module, phase preference where candidates
are of the same parameter types (GEN-5):

```hgl
module examples.candidate_parameter_types

operator joined<...As>(args: ...As) -> str

impl const fn joined<...As>(args: ...As) -> str => "value"

impl fn joined<...As>(args: ...As) -> str => "graph"

operator rendered<...As>(args: ...As) -> str

impl const fn rendered<...As>(args: ...As) -> str => "value"

impl fn rendered<...As>{const require_valid: bool = true}(args: ...As) -> str => "graph"

fn wired_joined(count: i64) -> str => joined(count, "a")

fn scalar_joined() -> str => joined(1, "a")

fn wired_rendered(count: i64) -> str => rendered(count, "a")

test phase_preference {
    assert joined(1, "a") == "value"
    assert rendered(1, "a") == "value"
    assert eval wired_joined(count: [1]) == ["graph"]
    assert eval scalar_joined() == ["value"]
    assert eval wired_rendered(count: [1]) == ["graph"]
}
```

Each candidate of `joined` declares its own `...As` (GEN-1); bound for
the call, `joined(count, "a")` and `joined(1, "a")` bind `args` to
`i64, str` in both, so phase decides: the temporal candidate in
`wired_joined` and the value candidate in `scalar_joined` and in the
test's value code. `require_valid` is an option only the graph candidate
of `rendered` declares (GEN-6), not a parameter of the operator: when no
option is given, `rendered(count, "a")` and `rendered(1, "a")` still
have the same parameter types in both candidates, and phase decides.
Conformance planned.

Deliberate source rejections (GEN-5, `operator.ambiguous`), candidates
whose parameter types differ when bound for the call:

```hgl
operator pick<T>(value: i64, extra: T) -> str

impl const fn pick(value: i64, extra: i64 = 0) -> str => "int"

impl fn pick(value: i64, extra: str = "x") -> str => "str"

fn picked(value: i64) -> str => pick(value)

operator gather<T>(items: ...T) -> str

impl const fn gather(items: ...i64) -> str => "ints"

impl fn gather(items: ...str) -> str => "strs"

fn gathered() -> str => gather()
```

In `picked`, `pick(value)` omits `extra`, which takes its default `i64`
in the value candidate and `str` in the temporal candidate: bound for
the call, the operator's parameters are not the same, so phase does not
decide and the call rejects when compiled (`operator.ambiguous`). In
`gathered`, `gather()` leaves `items` empty, which has element type
`i64` in one candidate and `str` in the other: an empty pack keeps its
element types and cardinality, so phase does not decide and `gather()`
rejects when compiled (`operator.ambiguous`). Each pair of candidates
also warns `operator.candidates_tie` (GEN-6). `pick(value, 1)` and
`gather(1)` select the value candidate; `pick(value, "a")` and
`gather("a")` select the temporal candidate. Conformance planned.

Accepted declaration fragment, a value candidate and a temporal candidate
alike but for the kind of the function they take (GEN-6):

```hgl
operator applied<V>(f: fn(V) -> V, x: V) -> V

impl const fn applied(f: const fn(i64) -> i64, x: i64) -> i64 => f(x)

impl fn applied(f: fn(i64) -> i64, x: i64) -> i64 => f(x)
```

Given a temporal `fn step(x: i64) -> i64`, `applied(step, count)` in
composition, for a temporal `count` of `i64`, selects the temporal
candidate, the one that takes `step`. Given `const fn inc(x: i64) -> i64`,
`applied(inc, n)` and `applied(fn(y) => y + 1, n)` in a `const fn`, with
`n` an `i64`, select the value candidate, as a call there selects among
the value candidates (GEN-5, A1).
Deliberate rejections: `applied(step, 1)` in a test, which selects the
temporal candidate in value code (`call.role`); and `applied(step, n)` in
a `const fn`, which no value candidate admits (`operator.no_candidate`).
`applied(inc, count)` and `applied(fn(y) => y + 1, count)` select the
temporal candidate, which lifts `inc` and composes the anonymous
function's body. `applied(inc, 1)` selects the value candidate, in a test
and written in composition alike: both candidates take `inc`, they are of
the same parameter types, and the call's arguments select (GEN-5, R8).
Conformance planned.

Accepted declaration fragments, results that admit none (GEN-1, GEN-6,
GEN-7, FN-17), with `fn plus_one(value: i64) -> i64` and an outputless
`fn record(value: i64)` in scope:

```hgl
fn through<R>(f: fn(i64) -> R, a: i64) -> R => f(a)

operator visit<R>(f: fn(i64) -> R, a: i64) -> R

impl fn visit(f: fn(i64) -> i64, a: i64) -> i64 => f(a)

impl fn visit(f: fn(i64), a: i64) => f(a)
```

In a graph, for a temporal `count` of `i64`: `through(plus_one, count)`
binds R as `i64` and is a connection of `i64`; `through(record, count)`
binds R to none, gives no result and is a statement, and in its instance
`f(a)` is a statement too (FN-7). An anonymous function binds R by its
body: `through(fn(x) => x + 1, count)` as `i64`, and
`through(fn(x) => record(x), count)` to none. `visit(plus_one, count)` selects the
first candidate, the second's `fn(i64)` taking no function that gives a
result, and `visit(record, count)` selects the second and gives no
result. Deliberate rejections: `through(record, count)` where the body of
`through` is `{ return f(a) }`, at that call (`type.mismatch`, GEN-7);
and, for `fn listed<R>(f: fn(i64) -> R, a: i64) -> list<R>`,
`listed(record, count)`, as R stands inside `list<R>` and needs a type
(`type.mismatch`). Conformance planned.

Accepted declaration fragments, a named operator requirement (GEN-7,
GEN-16):

```hgl
operator tick<V>(value: V) -> V

impl fn tick(value: i64) -> i64 {
    when { return value }
}

impl const fn tick(value: f64) -> f64 => value

operator pass<T>(a: T) -> T

impl fn pass<T>(a: T) -> T requires tick(T) -> T => tick(a)

fn reals(x: f64) -> f64 => pass(x)

fn wholes(n: i64) -> i64 => pass(n)
```

`pass` requires `tick` of its `T`, and its body calls it under that
requirement. `reals` gives `pass` an `f64`, for which `tick` has a value
candidate, and `wholes` an `i64`, for which it has a temporal one. The
candidate of `pass` is a graph, which may call either: the requirement
holds of both, and each call selects `pass`. Deliberate source
rejection: `fn kept(n: i64) -> i64 => computed(n)`, with
`const fn computed<T>(a: T) -> T requires tick(T) -> T => tick(a)`. A
value function calls value candidates alone, and `tick` has none for an
`i64`: the requirement does not hold (`requires.unmet`, GEN-16b).
Conformance planned.

Accepted declaration fragments and deliberate source rejections, a named
operator requirement given a nullable type (GEN-16):

```hgl
struct OnlyInt { v: i64 }

operator label<T>(value: T) -> str
impl const fn label(value: OnlyInt) -> str => "only"

const fn text<T>(x: T) -> str requires label(T) -> str => label(x)

const fn plain(x: OnlyInt) -> str => text(x)
```

`plain` gives `text` an `OnlyInt`, for which `label` has a value
candidate: the requirement holds and `plain` is accepted. Deliberate
source rejections, each at its call of `text` when the program is
compiled (GEN-16, `requires.unmet`):
`const fn maybe(x: OnlyInt?) -> str => text(x)`, and
`const fn failed(x: result<OnlyInt, error>) -> str => text(x)`. `text`
is given an `OnlyInt?` and a `result<OnlyInt, error>`, and `label` has
a candidate for `OnlyInt` alone; a requirement takes the types as
supplied and reads no nullable or result. With a second candidate that
takes the nullable whole, `maybe` is accepted, and `maybe(null)` is
`"none"`:

```hgl
impl const fn label<T>(value: T?) -> str requires label(T) -> str {
    if value != null { return label(value) }
    return "none"
}
```

Conformance planned.

Accepted declaration fragments and deliberate source rejections, the
result arrow of a requirement (GEN-16):

```hgl
operator parse<R, T>(value: T) -> R
impl const fn parse(value: str) -> result<i64, error> => convert<i64>(value)

const fn number<T>(x: T) -> i64 requires parse(T) -> i64 => parse<i64>(x)
const fn outcome<T>(x: T) -> result<i64, error>
    requires parse(T) -> result<i64, error> => parse(x)

const fn direct(x: str) -> i64 => parse<i64>(x)
```

`direct` calls `parse` at a place, which reads the result: a failure
raises there (ERR-15), and `direct` is accepted. `outcome("7")` is
accepted and gives the result whole. Deliberate source rejections, each
at the call written (GEN-16, `requires.unmet`):
`const fn generic(x: str) -> i64 => number(x)`, and the same where the
function requires `parse(T) -> i64?`. The only candidate gives a
`result<i64, error>`, which answers no requirement of `-> i64` and none
of `-> i64?`; a candidate that gives an `i64` answers a requirement of
`-> i64?` (TYPE-14). Conformance planned.

Accepted declaration fragments, generic bodies judged where they are
declared (GEN-3, GEN-7):

```hgl
const fn less<T>(a: T, b: T) -> bool requires T in {i64, f64} => a < b

operator kind_of<V>(value: V) -> i64

impl const fn kind_of(value: i64) -> i64 => 1

impl const fn kind_of<T>(value: T) -> i64 requires !(T == i64) => 2

const fn wrap<U>(value: U) -> i64 requires kind_of(U) -> i64 => kind_of(value)
```

`<` has a candidate for two `i64` and one for two `f64`, so `less`
compares under its membership, and the instances that `less(1, 2)` and
`less(1.5, 2.0)` make each select their own. The requirement of `wrap`
states its call: `wrap(7)` is 1, its instance selecting the first
candidate of `kind_of`, and `wrap(true)` is 2, selecting the second.
Deliberate rejections, each at its declaration, whatever
its calls give (`operator.no_candidate`): `less` with no `requires`, as no
candidate of `<` takes every `T`; `less` with `requires T in {i64, Point}`,
for a `struct Point { x: f64 }` that `<` has no candidate for; and `wrap`
with no `requires`, as the two candidates of `kind_of` between them take
every `U` and neither takes every one. Conformance planned.

Accepted declaration fragments and deliberate source rejections, a
conversion and a function-type match a membership authorizes (GEN-3, GEN-7,
TYPE-3, FN-17):

```hgl
abstract struct Base<A> { value: A }

struct Child<T>: Base<T> { label: str }

const fn parent<T>(x: Child<T>) -> Base<i64> requires T in {i64} => x

struct Stamp<A> { a: A }

const fn stamp_of(s: Stamp<i64>) -> i64 => s.a

const fn apply_stamp<U>(s: Stamp<U>, f: const fn(Stamp<U>) -> i64) -> i64 =>
  f(s)

const fn go<T>(s: Stamp<T>) -> i64 requires T in {i64} => apply_stamp(s,
  stamp_of)
```

The one listed type admits the parent conversion: `Child<i64>` is a
`Base<i64>` (TYPE-3), so the body may give `x` where the result `Base<i64>`
is expected, and `parent` is accepted. In `go`'s body the call of
`apply_stamp` binds its `U` from the first argument, so its second
parameter is read as `const fn(Stamp<T>) -> i64`, and the named
`stamp_of`, which takes a `Stamp<i64>`, matches it for the one listed
type (FN-17); the declaration is accepted. Deliberate rejections, each at
its declaration (`type.mismatch`): `parent` with no `requires`, as
nothing makes `Child<T>` a `Base<i64>` for the unresolved `T` (TYPE-3);
`parent` with `requires T in {str}`, as `Child<str>` is no `Base<i64>`;
`go` with no `requires`, as nothing makes the match for the unresolved
`T`; and `go` with `requires T in {str}`, as `stamp_of` takes no
`Stamp<str>`. Conformance planned.

Accepted declaration fragment, candidates for the values of an option that
selects among them (GEN-6):

```hgl
export enum Zero { ieee, nan, error }

operator ratio<L, R, O>(lhs: L, rhs: R) -> O

native impl fn ratio<const zero: Zero = .ieee>(lhs: f64, rhs: f64) -> f64
    requires zero in {.ieee, .nan}

native impl fn ratio<const zero: Zero = .ieee>(lhs: f64, rhs: f64) -> result<f64, error>
    requires zero == .error

fn ratio_in<const z: Zero>(lhs: f64, rhs: f64) -> f64
    requires z in {.ieee, .nan} => ratio(lhs, rhs, zero: z)
```

For temporal `a` and `b` of `f64`, `ratio(a, b)` takes the default `.ieee`
in both candidates. That admits the first alone (GEN-6f, condition 3), and
the call is an `f64`, as `ratio(a, b, zero: .nan)`
is. The option of `ratio(a, b, zero: .error)`, or of
`ratio(a, b, zero: Zero.error)`, is one that only the second takes,
wherever the call stands: the place changes no option (EXPR-12). The
second is admitted where its result meets the place (GEN-5c). Its
connection of `result<f64, error>` is
given whole where one is expected, and as an `f64?` where that is, null
for a zero divisor (ERR-15). A value candidate is written the same way.

`ratio_in` passes a generic value parameter to the operator (GEN-3,
GEN-7). The first candidate admits each listed value, and the instance that
`ratio_in(a, b, z: .nan)` makes selects it. With `f64?` as the return
type, `requires z in {.ieee, .error}` is accepted too: each candidate
meets an `f64?` (GEN-5c).

Deliberate source rejections, in this fragment:

- `ratio(a, b, zero: .error)` where an `f64` is expected: no candidate
  for `.error` gives one (GEN-5c, `operator.no_candidate`).
- `let r = ratio(a, b, zero: .error)` in a graph that gives an `f64`,
  and then `return r`: the binding is accepted and holds the result
  whole, and the return rejects (ERR-15, `type.mismatch`).
- `ratio_in` as written with `requires z in {.ieee, .error}`, at its
  declaration: `.error` has no candidate that gives an `f64` (GEN-7b,
  `operator.no_candidate`). The same with no `requires`, as no
  candidate admits every `z`.
- `ratio(a, b, zero: policy)` for a parameter `policy`, which is no
  compile-time constant (GEN-8, `generic.argument_constant`).
- `requires rhs == 0.0` on either candidate, which reads a temporal
  input (GEN-3).

Accepted declaration fragment, an option that does not select and that one
candidate declares (GEN-6):

```hgl
operator scaled<L, R, O>(lhs: L, rhs: R) -> O

impl const fn scaled(lhs: f64, rhs: f64, exact: bool = false) -> f64 =>
    lhs * rhs

impl const fn scaled(lhs: str, rhs: i64) -> str => lhs * rhs
```

The operator declares what both candidates take, and the first declares
`exact` beside it. `scaled(1.5, 2.0)` selects the first with `exact`
false, and `scaled(1.5, 2.0, exact: true)` selects it too.
`scaled("ab", 2)` selects the second. Deliberate rejections:
`scaled("ab", 2, exact: true)`, `operator.no_candidate`, where no candidate
for a `str` and an `i64` declares `exact`; and a third candidate declaring
`<const exact: bool>`, since `exact` is a parameter in the first
(`impl.option_kind`, at the first candidate's `exact`).

## Core boundary

Core owns syntax-bound identities and mandatory operation behavior. The language
owns nominal binding and selection. Extension candidates preserve the core
identity and applicable contract rather than redeclaring it in a library.
Core states which structs its text conversion takes as a requirement of
every field's type over `field_types` (GEN-10); which field types it
admits is core's
[formatting contract](https://github.com/hhenson/hgl_core/blob/main/spec/formatting.md).
