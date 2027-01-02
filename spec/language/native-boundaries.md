# Native boundaries

Status: agreed portable native authoring model. Target ABI and borrowed endpoint
helper realization are outside this portable declaration contract. That a
native candidate may be `final` is agreed (GEN-52). That the word follows
`native`, and that it is matched (NATIVE-2), are proposed (GEN-53).
NATIVE-8, a native type with type parameters, is agreed. NATIVE-9, which
types it may be given, is proposed.

## Grammar

```ebnf
native_type_decl = [ "export" ], "native", "type", IDENTIFIER,
                   [ native_type_parameters ], [ requires_clause ],
                   [ native_type_body ] ;
native_type_parameters = "<", IDENTIFIER, { ",", IDENTIFIER }, [ "," ], ">" ;
native_type_body = "{", [ NL ],
                   [ native_property, { NL, native_property }, [ NL ] ], "}" ;
native_property = member_name, ":", value_type ;
native_function_decl = [ "export" ], "native", [ "const" ], "fn",
                       callable_name, [ generic_parameters ],
                       [ configuration_parameters ],
                       function_signature, [ requires_clause ]
                     | "native", [ [ "final" ], "impl" ], [ "const" ], "fn", callable_name,
                       [ generic_parameters ], [ configuration_parameters ],
                       function_signature,
                       [ requires_clause ], [ native_contract_body ] ;
native_contract_body = "{", [ NL ],
                       { ( inject_decl, [ ";" ] | native_hook ), [ NL ] }, "}" ;
native_hook = ( "start" | "when" | "stop" ), ";" ;
```

The optional semicolon here belongs to the native contract grammar, not to
ordinary HGL statements. Target-specific bodies are separate provider artifacts.
GEN-52 has `final`, and GEN-53, proposed, its place after `native`.
`native_adaptor_decl`, a native adaptor's declaration and its implementation,
is in [services and adaptors](services-and-adaptors.md).

## Rules

- **NATIVE-1.** A native declaration defines the same language contract as an
  HGL callable. It contains no target header, symbol map, layout, or body in
  the shared interface. Native temporal and native const roles remain distinct;
  non-const parameters of a temporal declaration are inputs even if their
  payload type is scalar, the `var` parameter of a temporal candidate of
  `setitem_` or `setattr_` aside, which is a place, and which core's
  native candidates alone declare (GEN-21). All-const temporal declarations may still tick.
  A `native impl fn` or `native impl const fn` declares a candidate of the
  operator it names (GEN-4), temporal or value, whose body a provider
  supplies. A native function that is no candidate is private unless
  exported, as a function is (UNIT-3). `export` is written on its
  declaration, the form with no body, and nowhere else. A native adaptor,
  which serves a channel, is declared and exported the same way (SVC-30).
- **NATIVE-2.** A selected implementation part completes exactly one shared
  declaration. Match name, public parameters/order and their `var` and
  `ref` marks (FN-15, FN-16), roles, generics, complete result type and its
  `ref` mark, constraints, and admitted failures. GEN-53 proposes that the
  `final` of a candidate is matched too. Native implicit conversions
  cannot satisfy an incompatible contract. Duplicate declarations or selected
  implementations are errors, not overloads. An implementation with no
  native declaration of its name and role in its module rejects, selected
  or not (`native.missing_declaration`). One whose name and role a native
  declaration of its module has, and whose signature matches no such
  declaration, rejects too (`native.signature`). A declaration that is
  not native is none of these: a function whose body is HGL completes
  nothing. Where the implementation is of a function that is no candidate
  and its name is not free to a function of its role in its module
  (UNIT-5), a function of that role, a struct, a constant or an import
  having it, it rejects as any second binding of the name does
  (`name.duplicate`), and `native.missing_declaration` is its code only
  where the name is free.
  Implementations in different parts are alternatives for selection; two in
  one part are duplicates. Native candidates of one operator that differ in
  role or parameter types are distinct declarations, and an implementation
  completes the candidate whose signature it matches.

  Codes, each with its primary location:

  - `native.missing_declaration`: the function's name.
  - `native.signature`: the function's name.

- **NATIVE-3.** A temporal implementation `{}` denotes a graph; `{ when; }`
  denotes a node. Start and stop hooks require `when`, and each is written at
  most once; a repeated `when` marker adds nothing. A native const
  implementation stays value-level and admits neither `inject`
  (`native.const_inject`) nor temporal lifecycle hooks
  (`native.const_hook`). Those two are its codes: `node.in_value_function`
  is the code of a `const fn` whose body is HGL (FN-1).
  A missing body is a declaration, not an empty implementation. A native
  adaptor's implementation is neither a graph nor a node: its body lists
  `start` and `stop`, each once, `when`, once, where its channel has a
  parameter, and no `inject` (SVC-30). The node's rules for hooks are not
  its: its `start` and `stop` require no `when`, a channel with no
  parameter having none, and a hook written twice rejects.

  Codes, each with its primary location:

  - `native.const_hook`: the hook.
  - `native.const_inject`: the `inject`, of `run_config` too (RUN-6).
  - `native.hook_without_when`: in a temporal implementation, a start or stop
    hook with no `when`; the hook. An adaptor's is none (SVC-30).
  - `native.duplicate_hook`: in a temporal implementation or an adaptor's, a
    second start or stop hook; the later hook.

- **NATIVE-4.** Target selection is explicit. Part/folder names have no magic
  selection priority, and assembly order changes no match. Selected injectables
  and hooks describe requirements; the provider must satisfy the same observable
  contract. Construction/destruction do not replace semantic start/stop.
- **NATIVE-5.** A native value function injects nothing and has no
  out/scheduler/state lifetime (FN-9). Borrowed access must be explicit in the
  checked contract. A fixed endpoint parameter or an endpoint pack
  declares a borrow of temporal inputs (FN-8, TIME-9). Ordinary scalar
  parameters do not acquire endpoint privileges because the implementation is native.
- **NATIVE-6.** A native type has a canonical nominal identity and explicit
  capabilities. It may be an atomic payload/key only where those capabilities
  and ownership rules admit it. Matching external identity is not established
  by coincident display names. Opaque resource handles are not automatically
  ordinary temporal values. A native type may declare read-only properties,
  each a name and an ordinary value type, written as a struct's typed fields
  are, no two of one name. `value.property` reads one as an ordinary value.
  A name the type does not declare rejects (`member.unknown`), and no
  candidate gives it one (GEN-19c).
  None is assigned, and a native type is not constructed in HGL: a call of
  its name rejects. NATIVE-8 says how one takes type parameters.

  Codes, each with its primary location:

  - `field.duplicate`: two properties of a native type that share a name; the
    later name.
  - `call.not_callable`: a call of a native type's name; the name.

- **NATIVE-7.** Checking an interface needs no executable provider loading.
  Execution requires a compatible selected provider. An absent binding is an
  implementation/admission failure, never permission to change the role or
  return an empty successful result. Portable source adds no per-tick dynamic
  symbol lookup or registry mutation.
- **NATIVE-8.** A native type may declare type parameters and a `requires`:
  `native type Series<T> requires T in {i64, f64}`. `Series<i64>` is then a
  type.

  1. Each parameter is a type, by its declaration: GEN-13a infers no kind for
     it, and it needs no use. One used as a value, as the N of
     `items: list<i64, N>`, rejects at that use (`generic.kind_conflict`).
     The grammar admits no value parameter and no pack.
  2. The type of a property and the `requires` may name the parameters. The
     property has that type with the arguments in place.
  3. A use in a type position gives an argument for each parameter, and
     another number rejects (`generic.argument_count`). Nothing is inferred
     there, and a native type has no constructor to infer from. An argument
     that is no type rejects as GEN-14a has it. An expansion of a type pack
     among the arguments is judged as one given to a generic struct is
     (GEN-10d, GEN-7a, GEN-7n).
  4. The `requires` is tested where the program is compiled, for each use,
     and one that does not hold rejects (`requires.unmet`, GEN-3). In a
     generic body it is judged as that of a struct the body applies is
     (GEN-7c, GEN-7r).
  5. Two uses with the same arguments are one type, in whichever modules
     they stand (GEN-13c). Two with different arguments are two types, and
     a value of one is none of the other (TYPE-3).
  6. A parameter `values: Series<T>` binds T from its argument, as one of a
     generic struct does (GEN-2, GEN-11).
  7. None of this needs a provider (NATIVE-7). The arguments are part of the
     type that the provider is asked for.

  Codes, each with its primary location:

  - `generic.kind_conflict`: a parameter used as a value; that use.
  - `generic.argument_count`: another number of arguments than of parameters;
    the type's name.
  - `requires.unmet`: an application whose `requires` does not hold; the
    application, or, for an instance, where GEN-7 says (condition 4).

- **NATIVE-9.** Proposed: each type given to a native type is an ordinary
  value type (TYPE-12), with `?` or without. Another rejects
  (`type.not_ordinary`), before the `requires` is tested. Of the row of a
  `frame`, FRAME-2 is asked in place of this.

Accepted illustration, shared interface:

```hgl
module examples.native

export native type Handle {
    size: i64
}

native fn accumulate(value: i64) -> i64
export native const fn describe(value: i64) -> str

operator total<T>(lhs: T, rhs: T) -> T
native impl const fn total(lhs: i64, rhs: i64) -> i64
native impl const fn total(lhs: f64, rhs: f64) -> f64

const fn larger(handle: Handle, limit: i64) -> bool => handle.size > limit
```

The two `native impl` lines declare two value candidates of `total`.
`describe` is exported, and another module calls it; `accumulate` is this
module's own. `larger` reads a property of the native type it is given.

Accepted illustration, selected same-module part:

```hgl
module examples.native part provider

native fn accumulate(value: i64) -> i64 {
    inject out
    start;
    when;
    stop;
}
native const fn describe(value: i64) -> str {}
native impl const fn total(lhs: i64, rhs: i64) -> i64 {}
native impl const fn total(lhs: f64, rhs: f64) -> f64 {}
```

These are contract fragments, not target implementations. The part does not
repeat `export`: the declaration has said it. Deliberate rejections: a
scalar provider bound to the temporal accumulate declaration;
`export native impl const fn total(...)`, and `export` on the part's
`describe`; `handle.size = 1`, a property assigned; `handle.other`, a
name `Handle` does not declare (`member.unknown`); `Handle(size: 1)`, a
native type constructed; and a second `size` in `Handle`. In the part,
`native const fn describe(value: str) -> str {}` matches no declaration
of `describe` (`native.signature`), and `native const fn absent() -> i64 {}`
has none of its name (`native.missing_declaration`);
`native const fn larger(handle: Handle, limit: i64) -> bool {}` takes the
name of a function whose body is HGL (`name.duplicate`);
`native const fn describe(value: i64) -> str { inject out }` rejects
(`native.const_inject`), and so does that body with `start;` in the
`inject`'s place (`native.const_hook`). Conformance is
planned.

Accepted illustration and deliberate rejections, complete module, of NATIVE-8:

```hgl
module examples.native_generic

export native type Series<T> requires T in {i64, f64} {
    size: i64
    last: T?
}

native type Link<A, B>

const fn size_of(values: Series<f64>) -> i64 => values.size

const fn last_of<T>(values: Series<T>) -> T? requires T in {i64, f64} => values.last

const fn last_price(values: Series<f64>) -> f64? => last_of(values)

const fn kept(link: Link<str, i64>) -> Link<str, i64> => link

# expect-error(constraint, "requires.unmet")
const fn of_text(values: Series<str>) -> i64 => 0

# expect-error(type, "generic.argument_count")
const fn bare(values: Series) -> i64 => 0

# expect-error(type, "generic.argument_count")
const fn half(link: Link<str>) -> i64 => 0

# expect-error(type, "type.mismatch")
const fn retyped(values: Series<i64>) -> Series<f64> => values

# expect-error(type, "generic.kind_conflict")
native type Sized<N> { items: list<i64, N> }

const fn unstated<T>(value: T) -> T {
    # expect-error(constraint, "requires.unmet")
    let none: Series<T>? = null
    return value
}
```

`size_of` and `last_price` take one type, `Series<f64>`. In `last_price` T
is `f64`, and so `last` is an `f64?`. `unstated` says nothing of its T, which
`Series` asks for (GEN-7c). Deliberate rejection, proposed (NATIVE-9), a type
written with the `Link` of [`examples.native_generic`](#rules):
`Link<atomic<list<i64>>, i64>` (`type.not_ordinary`).
`native type Fixed<const N: i64>` is no declaration
(`syntax.expected_token`). Conformance is planned.

## Core boundary

Core owns mandatory native declarations and provider obligations. Libraries may
declare additional native interfaces. Foreign source embedding and build
selection belong to providers, not this portable grammar.
