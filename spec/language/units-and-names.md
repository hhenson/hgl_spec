# Units and names

Status: agreed module, application, visibility, default-binding, lookup, and
constant rules. UNIT-15, that no other declaration and no import alias
takes the name `scheduled`, UNIT-16, the code of a candidate that an
application declares, UNIT-17, that an application declares no operator,
dispatch or mesh, and UNIT-18, a diagnostic code, are proposed.

## Grammar

```ebnf
source_file = [ NL ], ( module_decl | application_decl ),
              { NL, top_level_item }, [ NL ], EOF ;
module_decl = "module", module_path, [ "part", IDENTIFIER ] ;
application_decl = "application", module_path ;
module_path = IDENTIFIER, { ".", IDENTIFIER } ;
qualified_name = IDENTIFIER, "::", import_name ;
use_decl = "use", module_path, ( "::", import_set | "as", IDENTIFIER ) ;
import_set = "{", import_name, { ",", import_name }, [ "," ], "}" ;
import_name = IDENTIFIER ;
top_level_item = use_decl | declaration | store_statement | bind_statement
               | run_statement ;
store_statement = inject_decl | IDENTIFIER, call_suffix ;
declaration = function_decl | struct_decl | enum_decl | operator_decl
            | hint_decl | dispatch_decl | mesh_decl
            | instantiate_decl | native_type_decl | native_function_decl
            | constant_decl | test_decl | test_context | error_codes_decl
            | interface_decl | adaptor_decl | native_adaptor_decl ;
constant_decl = [ "export" ], "const", IDENTIFIER, ":", value_type,
                "=", const_expression ;
member_name = IDENTIFIER | ? a hard reserved word ? ;
callable_name = IDENTIFIER ;
```

The referenced declarations belong to their type, function, generic, native,
error, or test chapters, `run_statement` to
[program execution](program-execution.md), `inject_decl` to the
[temporal model](temporal-model.md), `mesh_decl` to
[meshes](meshes.md), `call_suffix` to
[expressions](expressions-and-bindings.md), and `interface_decl`,
`adaptor_decl`, `native_adaptor_decl` and `bind_statement` to
[services and adaptors](services-and-adaptors.md). Portable source is covered here;
target build metadata is not.
The hard reserved words are listed in [source text](source-text.md); LEX-9
admits one as a member name.

## Rules

- **UNIT-1.** A file names one module and optionally one part. An assembled
  module has one declaration scope, at most one unnamed file, and unique part
  names. Every file names the same module. Part names do not enter declaration
  identity; assembly order does not change meaning.

  Codes, each with its primary location:

  - `module.duplicate_unnamed`: a second unnamed file of a module; the module
    path of every unnamed file but one. TST-20 says which where a file owns a
    rejection case.
  - `module.duplicate_part`: two files of a module that share a part name; the
    part name in every such file but one, as TST-20 says where a file owns a
    rejection case.

- **UNIT-2.** Imports precede every declaration of their file, tests and test
  contexts included, and bind in their own file. A selective import binds
  public declarations; an alias qualifies a public interface with
  `alias::name` and names nothing alone; in the brackets of a slice a
  `::` may follow a value (EXPR-35). A dotted module path creates no
  privileged access to another module.

  Codes, each with its primary location:

  - `import.misplaced`: an import after a declaration of its file; the `use`.
  - `import.unknown_module`: a module that no source declares; the module
    path.
  - `import.unknown_name`: a name that the module does not declare; the
    imported name.
  - `import.private`: a declaration that is not public (UNIT-3); the imported
    name.
  - `alias.unqualified`: an import alias used without `::name`; the alias.
  - `alias.unknown`: a name before `::` that is no import alias of its file,
    nor, in a slice's brackets, a value (EXPR-35); the name.

- **UNIT-3.** Functions, types, constants, operators, dispatches (GEN-39)
  and meshes (MESH-1) are private unless
  exported, a native function and a native type among them (NATIVE-1). A
  candidate, `impl fn` or
  `impl const fn`, is attached to its operator, its dispatch or its mesh,
  and is reached only through
  it: it takes no `export` of its own, and is seen wherever its operator
  is, but that one a test declares is for tests alone (TST-1). An
  application declares none (UNIT-14). GEN-4d says which library or project
  may declare it, and GEN-52 what a `final` one admits beside it.
  Exported signatures are closed over reachable types and required
  defining metadata; private dependencies do not become source-importable.
  Import cycles are rejected, a module that imports itself included.

  Codes, each with its primary location:

  - `import.cycle`: once for each set of modules that import one another; the
    first import into the set, in the order of ERR-22, of the set's first
    module by path.

- **UNIT-4.** Types have module-qualified nominal identity where specified.
  An alias does not create a new identity. Referencing the same public type
  through two imports preserves one identity and its generic arguments.
- **UNIT-5.** Duplicate ordinary functions of the same name/role, parameter
  names, part names, or local bindings in one scope are rejected. Operator
  implementations are candidates under the generic chapter. A temporal and a
  value function may share a name under [role selection](functions-and-phases.md).
  No other two declarations bind the same name; an operator and a function
  do not. HINT-5 proposes that the name of a hint is apart from all others.
- **UNIT-6.** Module declarations and shared test helpers may be referenced
  forward. Ordinary block locals become visible after declaration. A test is
  not a callable value, and its name is not a binding. Test-only declarations
  cannot be exported or used by production declarations.
- **UNIT-7.** Resolve defaults in the declaration's enclosing binding closure
  with its generic environment, excluding the callable's formal arguments and
  the struct's instance fields. Earlier const arguments are also excluded. A
  default that names one of them rejects, but for a law predicate, which
  names a parameter that takes a function and reads what that function
  declares (GEN-18). Imported defaults retain their
  defining closure, including private references.

  Codes, each with its primary location:

  - `default.formal_argument`: a default that this rule rejects for a parameter of
    its declaration or a field of its struct that it names, which a law
    predicate's is not (GEN-18); the use.

- **UNIT-8.** Defaults remain required-constant/cold expressions checked against
  the expected type. A default whose fit turns on a generic argument is
  checked against that type for the call, or the construction of a struct,
  that leaves it out, and rejects there: with
  `const fn first<const N: i64>(values: list<i64, N> = [N, N]) -> i64`,
  `first<3>()` rejects (`type.mismatch`, TYPE-10), and `first<2>()` and
  `first<3>([7, 8, 9])` do not. One that fits for no generic arguments, as
  `"a"` in place of `[N, N]`, rejects where it is declared, and no
  `requires` is read for that.
  A pack, a `var` parameter (FN-15) and a parameter that
  takes a function (FN-17) have no default. A declaration's other
  parameters may have one. An omitted temporal argument is
  wired as a constant of its default, so the default is a value a constant of
  the parameter's type can publish. `null` is the default only of a
  parameter whose type is written `T?`, as it is no value of a type written
  with no `?` (TYPE-14), `any` and a generic parameter among them, whatever
  a call binds that parameter to (TYPE-4), and of a `signal` input, which
  takes no other (TYPE-12). Either marks a temporal input optional: an omitted argument
  binds an input that is never valid. For an
  optional signal input, writing `null` is equivalent to omission (TYPE-14),
  and so it is for any temporal parameter whose type is a `V?` of a V that
  is no ordinary value type (TYPE-14, TYPE-16): `null` written is the
  argument left out, as it is for a field (TYPE-5), and the input is never
  valid. That holds whatever V publishes, a null of its own included: for
  `atomic<list<i64>?>?` it is the `V?`'s null, and no constant, since the
  `?` marks only an argument that may be left out (TYPE-16). Where the type
  is a `T?` of an ordinary value type, `null` written is the constant null,
  which the type publishes, valid from when the graph starts (FN-3). A
  parameter whose type is written `T?` needs no default to be omitted: it is
  taken to have a default of `null`, so an omitted value parameter is null
  and an omitted temporal input is never valid. A `var` parameter is the
  exception: it is always given, whatever its type, since the call assigns
  the place it is given (FN-15). A parameter that may be omitted follows
  every parameter that may not, among the parameters in the parentheses:
  a configuration parameter (FN-18) is given by its name alone, so those
  stand in any order, and before the parentheses whatever the parameters
  there are. A default cannot use caller
  bindings or invent numeric generic values, but for a law predicate of a
  function the call gives (GEN-18). A default whose evaluation needs that
  default again rejects where it is declared (`default.cycle`): a field's
  default that constructs its own struct leaving that field out, directly
  or through a function it calls, and a parameter's default that calls its
  own function leaving that parameter out. With a struct `Pt` of the
  fields `a: i64 = first()` and `b: i64 = 0`, and
  `const fn first() -> i64 => Pt(b: 1).a`, `a`'s default rejects. What a
  default needs is read from what is written, as a constant's dependence is
  (UNIT-13), a branch that never runs among it: with
  `const fn first() -> i64 => if false { Pt(b: 1).a } else { 1 }`, `a`'s
  default rejects too.

  Codes, each with its primary location:

  - `default.order`: among the parameters in the parentheses, one that may not
    be omitted after one that may; the later parameter.
  - `default.cycle`: the default.
  - `constant.failure`: the default of a parameter or of a field whose
    evaluation fails (UNIT-13); the expression.

- **UNIT-9.** Inherited defaults are not compared: two parents may give one
  field different defaults. What two declarations of a field must agree on is
  its type and optionality (TYPE-4, `field.conflict`). A struct's default for
  a field is the last one given, reading its parents as its list writes them
  and then its own body: a parent that has a default for the field gives the
  default it itself constructs with, with the arguments the struct gives it,
  and the struct's own `x: T = v` or `x = v` gives one. A parent that has no
  default for the field, and a declaration that writes none, give none and
  remove none (TYPE-5).
- **UNIT-10.** A name resolves to the nearest binding in scope for it
  (UNIT-12), the first of these that binds it:
  an earlier local or iteration binding of an enclosing block; a parameter of
  an enclosing function; a generic parameter of an enclosing declaration
  (GEN-1); a module declaration; a selective import; or the prelude. A name
  that none of these binds rejects (`name.unknown`). A local binds from
  the end of its declaration on (UNIT-6): a use that stands before it, its
  own initializer included, resolves as if the local were not declared.
  It reads whatever then binds the name, and fails as that use would: a
  bare import alias is `alias.unqualified` (UNIT-2). Only where nothing
  then binds the name, so that it would be `name.unknown`, does the use
  reject as one before the declaration (`name.used_before_declaration`). Direct
  capability receivers select their capability operation; reserved activation
  forms are not shadowable identifiers. A function named for one,
  `scheduled` (TIME-9), rejects where it is declared. UNIT-15 proposes
  the same of the other declarations of that name, and of an import alias.
  A function or an operator named `type` rejects so too: `type(x)` is
  always the type of `x` (TYPE-18), never a call of it. A constant, a
  struct, an enum and a member may take the name.
  Resolution grants no payload read
  during composition and does not change default binding (UNIT-7). A name
  in a type position names a struct, an enum, a native type, or a generic
  parameter that is a type. The types of a signature see the declaration's
  generic parameters and the scope around the declaration, not its
  parameters: in `fn f(n: i64, items: list<f64, n>)` the size names no `n`.

  Codes, each with its primary location:

  - `name.unknown`: the name.
  - `name.used_before_declaration`: the use.
  - `type.not_a_type`: a name in a type position that is no type: a function,
    an operator, a local, a generic value parameter, or a type pack where one
    type is needed (GEN-2, GEN-13); the name. GEN-3d has the `strip_null`
    written elsewhere.

- **UNIT-11.** The prelude is the public declarations of core's mandatory
  module, `core`, and nothing else. Every module binds them without a `use`.
- **UNIT-12.** A block's scope is the scope around it plus its own bindings;
  an anonymous function's is the scope around it plus its parameters (FN-14).
  A `switch` case has no scope of its own: its statements bind in the block
  around the `switch`. A local or iteration binding, parameter, or generic
  parameter takes no name bound there by an enclosing block, function, or
  declaration: that is a duplicate definition (`name.duplicate`). It may
  take the name of a module declaration, one of the test scope among them
  (TST-1), of a `use` in its file, or of the
  prelude: within its scope the name is that binding (UNIT-10), which hides
  the other, and everywhere else the name is what it was. A local that
  so hides a name, whichever statement declares it, `let`, `var`, `state`,
  `cache` or `inject`, is a warning (`name.hides_declaration`),
  whichever of the three it hides: a use of the name that stands before
  it, in its own initializer or in a statement or an initializer above
  it, reads the other (UNIT-10). A parameter, an iteration binding and a
  generic parameter bind for the whole of their body, so no use stands
  before one, and they are not warned of. Where the binding
  is of a function type (FN-17) and the name it takes is a function's or an
  operator's, a call of the name in its scope calls the binding, and the
  binding is a warning (`name.hides_function`), the one warning it then
  has. It takes none of the names
  of the language's forms: `scheduled`, `modified`, and `valid` (TIME-9),
  and the contextual names of ERR-13. A parameter of a function type does not
  take `type` either, since `type(x)` would not call it (UNIT-10):
  `type: const fn(i64) -> i64` rejects, and `type: i64` does not.
  `state`, `cache`,
  and `inject` bind locals; an `each` constraint binds a generic parameter
  within its braces. A `use` binds no name another `use` of its file has
  bound. A declaration takes no name its module imports or uses as an import
  alias, and outside core's mandatory module neither a declaration nor an
  import alias takes a prelude name. The test scope (TST-1) is in scope only
  in tests and test-only declarations. UNIT-5 governs declarations that share
  a name. An `impl fn` or `impl const fn` adds a candidate to its operator
  (GEN-4), its dispatch (GEN-39) or its mesh (GEN-40), not a name. A member
  name is not a binding and may match any name. A test's name is not one either: it may match a declaration's, and
  is unique among its module's tests (TST-2).

  Codes, each with its primary location:

  - `name.duplicate`: the later name.

- **UNIT-13.** A constant, `const name: T = expression`, names one ordinary
  value of the type T. Its expression is a const expression (EXPR-5) checked
  against T: of literals, enum members, constructors, other constants, and
  calls of value functions and operators, and an `if`, on those. It reads
  no parameter, local, temporal value, or capability, but that a pool may
  be given the name of another, `const OTHER: BufferPool = FEEDS`
  (TIME-13). No constant reads a property of a pool. The constant has
  that one value
  wherever one program reads it. No candidate that a test declares changes
  a constant of a module, and one that a test itself declares is worked out
  with those candidates (TST-1). An application declares none (UNIT-14). A
  constant of core's type `BufferPool` is one pool in each run, and no
  ordinary value: TIME-13 says what it is given and who reads it. A
  failure in evaluating it is a required-constant failure (ERR-9). The
  provider's check of a zone written in it is made where the constant is read
  at execution, and an offset left out is found in the same place. A constant
  computed from a `zoned_datetime` written without an offset is evaluated
  there too, and a failure in it is an execution failure (LEX-12). A constant
  is read by its name
  wherever an ordinary value is. It is a constant expression where a `const`
  parameter requires one (FN-1), and a compile-time constant where a generic
  value argument (GEN-8) or a `switch` label (CTRL-12) requires one. One that
  is, holds or is computed from a `zoned_datetime` written without an offset
  is no compile-time constant (LEX-12). LEX-30 proposes the same of one that
  a computation makes. What
  a constant may hold may be written in its place in two of those: the
  argument of a `const` parameter in a hook or a value function (FN-1) and
  the value a call gives a generic value parameter (GEN-8c) each take a
  const expression, a call
  of a value function among them, and each is the constant its value is.
  None of these is such a place: a `switch` label (CTRL-12) and a size
  written in a type (TYPE-10, TYPE-11), each of which admits a field or an
  entry of a constant and an operator on constants, `WIDTH + 1`, and no
  call, constructor or `if`; and an application of a struct
  (GEN-2a), in a type or before a constructor's arguments. A constant is
  referenced forward as any module declaration is (UNIT-6), and its value
  depends on no constant that depends on it (`constant.cycle`). That
  dependence is read from what is written, in the expression and in the
  functions it calls, and not from what an evaluation reaches:
  `const a: i64 = if false { a } else { 1 }` depends on itself.
  A compile-time constant (GEN-8), a literal or a constant among them, is
  one value of the type its place gives it (EXPR-5): `1` where an `f64` is
  expected is `1.0`. Two compile-time constants are one where those values
  are the same, however each is written: `1`, `1.0` and `1.00` as an
  `f64`; `60s` and `1m`; the `datetime`s `@2026-09-03T09:30Z` and
  `@2026-09-03T10:30+01:00`, one instant. The same value is not `==`,
  which the [core numeric contract](https://github.com/hhenson/hgl_core/blob/main/spec/numeric-operators.md)
  gives: `-0.0` and `0.0` are two constants, though `-0.0 == 0.0`, and any
  two NaNs, `0.0 / 0.0` among them, are one constant, though `==` holds
  for no NaN. That sameness gives type identity (TYPE-3) and the instance
  a call makes (GEN-13). An equality the program writes, in a `requires`
  as elsewhere, is the language's `==` (GEN-3). How a constant is written
  is kept with it, for diagnostics and for a formatter, which writes it
  back as written, and is never compared: a constant has one value
  however it is written.

  Codes, each with its primary location:

  - `constant.cycle`: the name.
  - `constant.failure`: an expression whose evaluation fails, an `i64` out of
    range or a division by zero among them, where the program is compiled; the
    expression. The places are a constant of a module or of a test (TST-1),
    the default of a parameter or of a
    field (UNIT-8), the default of a generic value parameter that names no
    generic parameter (GEN-2d), an enum number (TYPE-7), a tuple's index
    (EXPR-7), an end, the step or the `closed` of a tuple's slice (EXPR-35,
    GEN-19f), an end or the step of a pack's (FN-19d), a list or window size
    (TYPE-10, TYPE-11), a `switch` label (CTRL-6), and a const expression
    given to a `const` parameter in a hook or a value function (FN-1) or to a
    generic value parameter (GEN-8c). A failed evaluation has this code alone:
    `enum.value`, `tuple.index`, `slice.step`, `list.size`,
    `rolling_window.size_bounds` and `switch.duplicate_label` are of an
    expression that gives a value, and `switch.label_constant` is of a label
    that is no constant expression. A list's index is no required constant,
    and fails where it is evaluated (EXPR-7). What is computed from a
    `zoned_datetime` written without an offset is LEX-12's.

- **UNIT-14.** An application is one file, headed `application name`, where
  a module's files are headed `module name`. It holds what a module holds,
  but for a candidate, and one run statement (RUN-1), which follows its
  declarations. Candidates are declared in modules and their tests only: an
  `impl fn` or an `impl const fn` in an application's file, in a test there
  too, native or not, of an operator, a dispatch or a mesh alike, rejects
  where it is declared. The report says to move it into a module, or to
  pass the difference as a setting of the entry (FN-18). UNIT-16 proposes
  the code. Between its
  declarations and its run statement it may inject `run_config`, giving
  the run's configuration its defaults (RUN-6), and set the run's store:
  `inject global_state`, and then calls of `put` on it. It may bind
  adaptors there too, each with a `bind` (SVC-11). Each is evaluated
  once, in the order written, before the run's graph is built, and its
  value is read as a constant's is (UNIT-13), with no parameter in scope,
  but a value given to `put` or a `bind` option may read `run_config` where the
  application has injected it before that statement (RUN-6).
  Any other statement there rejects (`application.statement`). A module
  holds none of these. Those statements, the defaults among them, and the
  arguments of the run statement's call are value code; the call itself,
  of the entry, is composition (RUN-1). Value code calls `const fn`s only:
  a call of any other function there, a node, a graph or a source, rejects.
  An
  operator applied there is resolved by GEN-5, and the candidate it
  selects must be a value candidate, an `impl const fn`: one that is
  temporal rejects the same way. Nothing there is lifted (FN-6). Those
  rejections have the code `call.role`. An application's path is no
  module's and no other application's. Its declarations are private: an application
  exports nothing, and no `use` names one. Where several applications are
  compiled together, each is a program of its own. An application declares
  the codes of its own failures as a module does, in one `errors` block (ERR-16).

  Codes, each with its primary location:

  - `application.duplicate_path`: an application's path that is also a
    module's or another application's; the path in every such file but one, as
    TST-20 says where a file owns a rejection case.
  - `application.import`: a `use` that names an application; the module path.
  - `application.export`: an `export` in an application; the `export`.
  - `application.run_count`: an application with no run statement, or with a
    second; the application's path, or the later statement.
  - `application.statement`: a statement of an application that is no `inject`
    of `run_config` or of `global_state`, no call of `put` on the store and no
    `bind`, or that follows the run statement or precedes a declaration; and
    any of those statements in a module; the statement.

- **UNIT-15.** Proposed: any other declaration of the name `scheduled`
  (TIME-9), an operator, a struct, an enum or a constant, rejects where
  it is declared, as a function of that name does (UNIT-10). An import
  alias of that name rejects too, as one named for a result form does
  (`name.duplicate`, ERR-13).
- **UNIT-16.** Proposed: the rejection of a candidate in an application's
  file (UNIT-14) has the code `application.implementation`, in the
  category `operator`. Its primary location is the candidate's name. It
  goes before every other fault of the candidate, `impl.closed` (GEN-46)
  and `impl.foreign` (GEN-50) among them, and is then the one reported.
- **UNIT-17.** Proposed: an application's file declares no operator, no
  dispatch and no mesh, in a test there too, since none could have a
  candidate there (UNIT-14). One rejects where it is
  declared, with the code `application.operator`, in the category
  `operator`, at its name. The report says to move it into a module.
- **UNIT-18.** Proposed: a function named `scheduled` (UNIT-10, TIME-9), a
  function or an operator named `type` (UNIT-10, TYPE-18), and a declaration
  that introduces a type named `Type`, a type parameter among them (TYPE-18),
  have the code `name.reserved`, in the category `name`. The primary location
  of each is the declared name.

Accepted illustration, complete module:

```hgl
module examples.defaults

export const scale: i64 = 2
const first: i64 = 3 * scale + 1

const fn seed() -> i64 => first
const fn choose(base: i64, value: i64 = seed()) -> i64 => base + value

test defining_closure {
    assert choose(1) == 8
}
```

`first` is a constant whose expression reads another, `scale`, which other
modules may import (UNIT-13). The default calls the module's `seed`
(UNIT-7); the body reads its parameters (UNIT-10). The
[eval illustration](tests-and-eval.md) calls
`delta_value` with no `use`: it is a prelude name (UNIT-11). Two blocks,
neither enclosing the other, may each bind the same local name. A parameter
or a local named `scale`, `delta_value`, or for a declaration its file
imports is that binding within its scope, where it hides the other
(UNIT-12). An `i64` local named `scale`, whichever statement declares
it, is warned of (`name.hides_declaration`), and an `i64` parameter named
`scale` has no warning. A parameter of a function type named
`seed` hides the module's function with the one warning
`name.hides_function`.
Accepted illustration, bounded fragment, executable conformance planned
(UNIT-8):

```text
fn use_w(bid: f64, w: rolling_window<f64, 5>?) -> f64 => bid

fn given_null(bid: f64) -> f64 => use_w(bid, w: null)
fn left_out(bid: f64) -> f64 => use_w(bid)
```

`given_null` is `left_out`: `w` is never valid in both. For `x: f64?` in
place of `w`, `x: null` is the constant null, valid from when the graph
starts, and `x` left out is never valid.

Accepted illustration and deliberate rejections, complete module, a
default that fits for one generic argument and not for another (UNIT-8,
TYPE-5):

```hgl
module examples.default_fit

struct Levels<const N: i64> {
    values: list<i64, N> = [N, N]
}

const fn first<const N: i64>(values: list<i64, N> = [N, N]) -> i64 => values[0]

const fn top(levels: Levels<3>) -> i64 => levels.values[0]

# expect-error(type, "type.mismatch")
const fn unfit<const N: i64>(values: list<i64, N> = "a") -> i64 => 0

test default_fits {
    assert first<2>() == 2
    assert first<3>([7, 8, 9]) == 7
    assert Levels<2>().values == [2, 2]
    assert top(Levels<3>(values: [4, 5, 6])) == 4
}

test default_too_short {
    # expect-error(type, "type.mismatch")
    assert first<3>() == 3
    # expect-error(type, "type.mismatch")
    assert Levels<3>().values[0] == 3
}
```

`[N, N]` has two entries, so it fits where `N` is 2. `first` and `Levels`
are accepted where they are declared, and so are the type `Levels<3>` and
each use that gives `values`. A `str` is no list whatever `N` is, so
`unfit` rejects with no call. Conformance is planned.

Deliberate source rejections: a default of `base` in place of `seed()` reads
a formal argument (UNIT-7);
`fn latest(price: f64 = null) -> f64`, `value: any = null`, and
`const fn first<T>(value: T = null) -> T`, which rejects where it is
declared, each a null default of a type written with no `?`
(`type.mismatch`, UNIT-8), where `price: f64?` and
`tick: signal = null` are each an optional input; a local named
`base` in a block body of `choose`, a local of an inner block named for an
earlier local of a block around it, a local declared in two cases of one
`switch`, a test helper named `choose`, a function named `delta_value` or
for a declaration its file imports, a parameter or a local named
`scheduled`, or a parameter of a function type named `type`, takes a name
that is not free to it (UNIT-12); and
`const twice: i64 = twice + 1`, a constant
whose value depends on itself (`constant.cycle`). Conformance is planned.

Deliberate source rejection, a bounded fragment (UNIT-10):
`const fn scheduled() -> i64 => 1`, a function named for an activation
form, rejects where it is declared, and so do
`const fn type(x: i64) -> i64 => x` and `operator type(x: i64) -> i64`,
which `type(x)` would not call (UNIT-18, proposed: `name.reserved`). Proposed
illustration, bounded fragments (UNIT-15):
`operator scheduled(value: i64) -> i64`,
`struct scheduled { value: i64 }`, `enum scheduled { first, second }` and
`const scheduled: i64 = 2` each reject where they are declared, and
`use examples.defaults as scheduled` rejects at the alias.

Accepted illustration, complete module (UNIT-9):

```hgl
module examples.inherited_default_order

abstract struct Fast { speed: i64 = 2 }
abstract struct Slow { speed: i64 = 1 }
struct Cruise : Fast, Slow {}
struct Esiurc : Slow, Fast {}

abstract struct Root { d: i64 = 0 }
abstract struct Left : Root { d = 1 }
abstract struct Right : Root {}
struct LeftRight : Left, Right {}
struct RightLeft : Right, Left {}

test inherited_default_order {
    assert Cruise().speed == 1
    assert Esiurc().speed == 2
    assert LeftRight().d == 0
    assert RightLeft().d == 1
}
```

`Cruise` and `Esiurc` each have the one field `speed`, and the last
parent's default is its default. `LeftRight` and `RightLeft` each have one
field `d`, reached through both parents: `Right` writes no default and has
`Root`'s `0`, the default it constructs with, so `LeftRight` reads `0`
last, and reading `Right` before `Left` in `RightLeft` leaves `1` last. A
parent is read whole, with the default it has, however it came by it.
Conformance is planned.

Accepted illustration, a module and an application that passes a setting to
its entry (UNIT-14, FN-18):

```hgl
module examples.sessions

export fn session{const cadence: duration = 1s}() -> i64 {
    state count: i64 = 0
    while {
        count += 1
        yield cadence: count
    }
}
```

```hgl
application examples.sessions.fast

use examples.sessions::{session}

inject run_config{length: 3s}

eval session{cadence: 500ms}()
```

`fast` counts twice a second. An application that writes `session()` counts
once a second, and both use the module as it is. Conformance is planned.

Deliberate rejection, a module and an application that declares a candidate
(UNIT-14). The module is accepted:

```hgl
module examples.charges

export operator charge<T>(amount: T) -> i64
impl const fn charge<T>(amount: T) -> i64 => 1

export const LEAST: i64 = charge(10)

export fn bill() -> i64 => charge(10)
```

```hgl
application examples.charges.retail

use examples.charges::{charge, bill}

impl const fn charge(amount: i64) -> i64 => amount * 2

eval bill()
```

The application rejects where it is compiled, before any run, at the
`charge` of its `impl`. UNIT-16 proposes the code. In a module of the project (GEN-4d) the candidate is accepted.
Conformance is planned.

Proposed illustration, deliberate rejections, bounded fragment, each in an
application, at the declared name (UNIT-17). `Instrument` is that of
`examples.instruments` ([GEN-39](generics-and-operators.md#rules)), which the
application imports. Each rejects where it is compiled, before any run.
Conformance is planned:

```hgl
operator rate(year: i64) -> f64
dispatch worth(what: atomic<Instrument>) -> f64
mesh price(id: str) -> result<f64, error>
```

Accepted illustration, a fragment of `examples.defaults` ([UNIT-7](#rules)),
a name used before a later local takes it (UNIT-10, UNIT-12):

```hgl
const fn rescaled() -> i64 {
    let before = scale
    let scale = scale + 1
    return before + scale
}
```

`before` reads the module's constant, 2: the local `scale` is not in scope
there, nor in its own initializer, which reads the constant too. From the
next statement on `scale` is the local, 3, and `rescaled()` is 5. The
`let scale` is warned of (`name.hides_declaration`), as a `var scale` in
its place is, and as one named `delta_value`, a prelude name, is. So is
`state scale: i64 = scale + 1` in a node of that module: its initializer
reads the constant, as that of a `state before: i64 = scale` above it
does, and the node's hooks read the state. Under `use lib as dep`,
`let first = dep::marker()` before a `let dep = 5` reads the alias, and
a bare `dep` there is `alias.unqualified`, as it is with no such local.
`@suppress_warning("name.hides_declaration")` before `rescaled`
acknowledges it (ERR-10). Deliberate rejection: in a module that declares
no `scale`, `let before = scale` is a use before the declaration
(`name.used_before_declaration`), and so is `let scale = scale + 1`.
Conformance is planned.

## Core boundary

Core supplies the mandatory module, `core`, and syntax-bound identities. A target's
declared dependency closure supplies extension interfaces; ambient registries
cannot silently add candidates to a portable target.
