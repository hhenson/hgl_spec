# Types and values

Status: agreed type foundation, `delta<T>` (TYPE-16), `tenor` (TYPE-17), a
type as a value (TYPE-18), the parts of a key (TYPE-25) and the hints on a
struct's field (HINT-1 to HINT-3) included. HINT-4 to HINT-6, which hints a
field has by several declarations, how a library declares one, and the
rejections of a list of them, are proposed.
TYPE-19, that no connection carries a `Type`, is proposed. TYPE-20 to
TYPE-23, the ordinary storage extensions, are proposed. Tables, FRAME-1 to
FRAME-10, are agreed, but for FRAME-3, the types of a row's fields, which is
proposed. So are FRAME-11, the name of the tables' module, FRAME-12, which
tables of a program count for a target that has none, and FRAME-13 and
FRAME-14, the codes of two rejections.

## Terms

Each term means what the rule named beside it defines. An entry is a
short reading of that rule and adds none. A rule links a term where it
first uses it.

| Term | Reading | Rule |
| --- | --- | --- |
| Ordinary value type | A type written with no `rolling_window`, `atomic` or `signal` at any depth, but inside the argument of a `delta`, which is any type: `delta<atomic<list<i64>?>>` is an ordinary value type. A dictionary's value is any type too, and the dictionary is an ordinary value type only where its value is one. A struct is one by its fields | TYPE-12 |
| Type of its own | Of a delta: a type the language has for that T alone, read by its properties, as a set's delta is. Other deltas are a type the language already has, as a scalar's, which is the scalar | TYPE-16 |
| Optional | Of a delta: the delta of a nullable ordinary value type or of an `atomic<W?>`. It is a type of its own with the one property `value`, which holds what was published, a null among them | TYPE-16 |
| Constant | Of an entry written for a property in a delta's constructor, a position, a key, a member or a field's name: given as a compile-time constant, whose value the compiler sees, `updated: {0: 5}` | TYPE-16 |
| Malformed | Of a delta: it names one member, key, position or field both as added or updated and as removed | TYPE-16 |
| Parts of a key | What stands in the braces of `Option with key {type, .id}`: by what two values are one member of a set, one key of a dictionary, or one key by which a stream is asked for | TYPE-25 |
| Hint | A property that a library declares and a struct's field has after its type, `symbol: str with few_values`: how the field is best held, and nothing of what it means | HINT-1, HINT-2 |

## Grammar

```ebnf
type = type_base, [ "?" ] ;
type_base = "Type" | scalar_type | named_type | tuple_type | list_type | set_type
     | dict_type | rolling_window_type | "signal" | endpoint_type
     | "atomic", "<", value_type, ">" | result_type | "error" | delta_type
     | pack_member | strip_null_type ;
pack_member = IDENTIFIER, "[", IDENTIFIER, "]" ;
strip_null_type = "strip_null", "(", type, ")" ;
value_type = value_type_base, [ "?" ] ;
value_type_base = "Type" | scalar_type | named_type | value_tuple_type | value_list_type
           | set_type | value_dict_type | result_type | "error" | delta_type ;
scalar_type = "bool" | "i64" | "f64" | "str" | "bytes" | "any"
            | "date" | "time" | "datetime" | "duration" | "civil_datetime"
            | "timezone" | "zoned_datetime" | "zoned_time" | "tenor" ;
named_type = ( IDENTIFIER | qualified_name ), [ generic_arguments ] ;
tuple_type = "tuple", "<", [ tuple_member, { ",", tuple_member } ], ">" ;
tuple_member = type | type_expansion ;
value_tuple_type = "tuple", "<", [ value_tuple_member, { ",", value_tuple_member } ], ">" ;
value_tuple_member = value_type | "...", value_type ;
list_type = "list", "<", type, [ ",", size_expression ], ">" ;
value_list_type = "list", "<", value_type, [ ",", size_expression ], ">" ;
size_expression = additive_expr | "unbounded" ;
set_type = "set", "<", key_type, ">" ;
dict_type = "dict", "<", key_type, ",", type, ">" ;
value_dict_type = "dict", "<", key_type, ",", value_type, ">" ;
key_type = value_type, [ key_parts ] | key_holder, [ "?" ], [ key_parts ] ;
key_holder = "tuple", "<", key_position, { ",", key_position }, ">"
           | "list", "<", key_type, [ ",", size_expression ], ">"
           | "dict", "<", key_type, ",", key_type, ">"
           | "result", "<", key_type, ",", key_type, ">" ;
key_position = key_type | "...", value_type ;
key_parts = "with", "key", "{", key_part, { ",", key_part }, [ "," ], "}" ;
key_part = "type" | ".", member_name, { ".", member_name } ;
rolling_window_type = "rolling_window", "<", value_type, ",", const_expression,
                      [ ",", const_expression ], ">" ;
endpoint_type = "endpoint", "<", type, ">" ;
result_type = "result", "<", value_type, ",", value_type, ">" ;
delta_type = "delta", "<", type, ">" ;
struct_decl = [ "export" ], [ "abstract" ], "struct", IDENTIFIER,
              [ generic_parameters ], [ ":", named_type, { ",", named_type } ],
              [ requires_clause ], "{", [ NL ],
              [ struct_member, { NL, struct_member }, [ NL ] ], "}" ;
struct_member = member_name, ":", field_type, [ "=", const_expression ]
              | member_name, "=", const_expression ;
field_type = ( type | key_holder, [ "?" ]
             | "atomic", "<", key_holder, [ "?" ], ">", [ "?" ] ), [ field_with ] ;
field_with = key_parts, { ",", field_hint }
           | "with", field_hint, { ",", field_hint } ;
field_hint = ( IDENTIFIER | qualified_name ), [ operator_configuration ] ;
hint_decl = [ "export" ], "hint", IDENTIFIER, [ "<", IDENTIFIER, ">" ],
            [ hint_settings ], [ requires_clause ] ;
hint_settings = "{", hint_setting, { ",", hint_setting }, [ "," ], "}" ;
hint_setting = IDENTIFIER, ":", value_type, [ "=", const_expression ] ;
enum_decl = [ "export" ], "enum", IDENTIFIER, "{", [ NL ],
            [ enum_member, { ",", [ NL ], enum_member }, [ "," ] ], [ NL ], "}" ;
enum_member = member_name, [ "=", const_expression ] ;
```

Semantic field rules distinguish a typed introduction from an inherited-default
override. The productions admit `?` on a set's element and a dictionary's key,
which TYPE-14 rejects, and a type that holds an `f64` there, which TYPE-1
rejects. TYPE-25 says what `key_parts` are, and a `key_holder` with none in
it is a `value_type`. HINT-1 says what a `field_hint` is, and HINT-5,
proposed, what a `hint_decl` is. `operator_configuration` is in
[expressions](expressions-and-bindings.md). Where a production gives `value_type`, any `type` is
admitted as syntax, and one that is no ordinary value type is a type
rejection (TYPE-12, TYPE-14). TYPE-16 says what a `delta_type` is, and GEN-3
what a `strip_null_type` is. `type_expansion` is the
[generic chapter](generics-and-operators.md)'s, and GEN-10 says what it and
the `...` of a `value_tuple_member` stand for.

## Agreed value rules

- **TYPE-1.** Ordinary values have canonical types. `bool`, signed 64-bit `i64`,
  binary64 `f64`, Unicode `str`, and octet-sequence `bytes` retain distinct
  identities. Key/equality/order operations require the type's capabilities.
  An `f64` is no set element and no dictionary key, and nor is a type that
  holds one at any depth: a `T?`, a tuple, a list, a set or a dictionary
  with an element, a position, a key or a value of such a type, or a
  struct with a field of such a type, the fields it has from its parents
  included, a generic one with its arguments in place. `set<f64>`,
  `dict<tuple<str, f64>, i64>` and `set<Quote>`, for a `Quote` with an
  `f64` field, reject (`key.unstable`). An `any` is such a type where what
  it holds is: a value of one given to a set or as a dictionary's key
  fails where it is given, with the same code. What this rule says of an
  `f64` in a key it says of a `frame<Row>` too (FRAME-6). Of a struct written with
  the parts of its key, `Quote with key {.id}`, those parts are asked
  this, and no other field (TYPE-25). Of a `result` both sides are asked,
  whichever a value has. Bytes admit values 0 through 255; length and
  ordering use unsigned octets. A `str` is built by appending to a `var`:
  `text += piece` appends `piece` to `text` in place (EXPR-3), at the cost
  of the piece and not of the text so far, so a text of many pieces is built
  in time linear in its length. A `bytes` is built the same way,
  `data += piece`, and TYPE-24 says how one is stored.

  Two values are one member of a set, or one key of a dictionary, where
  they are of one type, two structs of one struct, and are the same in
  every field, element and position at every depth. A set or a dictionary
  among those is the same where its own keys are (TYPE-25) and, of a
  dictionary, the entries too. Two `result`s are the same where both are a
  success, or both a failure, and what they hold is the same. A struct that
  is written with the parts of its key is the same where they are, at each
  of these places: of `ok(low)`, `ok(high)` and `err(low)`, where `low` and
  `high` have one `id`, a
  `set<result<Option with key {.id}, Option with key {.id}>>` has two. A
  `compare_` that a program gives its struct (GEN-43) decides what `==`
  says of the two (core's OPS-12), and not this.

  A key may go by the whole of an abstract struct, as its type or in it,
  where no parts are written, or as the type of a part or in it. With a
  field `what: Instrument`, `Leg with key {.what}` does so, and
  `Leg with key {.what.id}` does not. The struct that a value is then says
  whether it holds an `f64`. A `set<Instrument>` is accepted, and an
  `Option` with the field `strike: f64`, which inherits from `Instrument`,
  fails where it is given as a member or to find one (`key.unstable`),
  whatever its strike. Where the type of what is given says so already, it
  rejects there, with the same code: an `Option` as an entry of a set or a
  dictionary written out, as an index, or as what a client gives a
  `subscribe` (SVC-42). A place that writes the type of such a key is warned
  of, once, where the program knows a struct that inherits from the abstract
  one and holds an `f64` (GEN-39f), in whichever module
  (`key.unstable_struct`). Each of the three reports names the struct and
  its field, `Option.strike`, and suggests to write the parts that the key
  goes by (TYPE-25): `Instrument with key {.id}`, in a tuple too, and where
  a field holds the abstract struct, `Leg with key {.what.id}`. No path leads
  into a field `items: list<Instrument>` (TYPE-25, condition 10): there the
  report suggests parts that leave `items` out.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.whole_keys

  struct Mark {
      id: str
      seen: i64
  }

  impl const fn compare_(lhs: Mark, rhs: Mark) -> CmpResult => lhs.id <=> rhs.id

  abstract struct Instrument { id: str }

  struct Share : Instrument {}

  struct Option : Instrument { strike: f64 }

  const fn held(a: Instrument, b: Instrument) -> i64 {
      let found: set<Instrument> = {a, b}
      return len(found)
  }

  const fn given(what: Option) -> i64 {
      # expect-error(type, "key.unstable")
      let found: set<Instrument> = {what,}
      return len(found)
  }

  test whole_keys {
      let early = Mark(id: "a", seen: 1)
      let late = Mark(id: "a", seen: 2)
      let marks: set<Mark> = {early, late}
      assert early == late
      assert len(marks) == 2
      assert !has(marks, Mark(id: "a", seen: 3))
      assert held(Share(id: "a"), Share(id: "b")) == 2
      assert raises("key.unstable") {
          held(Share(id: "a"), Option(id: "b", strike: 1.5))
      }
  }
  ```

  Each `set<Instrument>` here is warned of, since the module has the
  `Option`. Conformance planned.
- **TYPE-24.** A `bytes` is stored in one block of memory or in several,
  and is one type either way. Its value is its octets alone.

  1. Equality, order, the sameness of a key or a member, an index
     (EXPR-7), a conversion, a
     recording and a checkpoint go by the octets, wherever a block ends.
  2. `data.is_contiguous` says whether the octets are in one block. It is
     a read-only `bool`, and the one member that a `bytes` has (GEN-19).
  3. It is true of a `bytes` with no octets, of one that the value of a
     constant (UNIT-13) is or holds, and of what core's `contiguous(data)`
     gives, which has the octets of `data`. No program may rely on it for
     any other `bytes`.
  4. It tells of the storage and not of the value, as `clock.now` tells of
     the host. So it can differ between two equal values, and between two
     runs of one input, and a `const fn` that reads it can give two
     results for equal arguments.
  5. While the expression of a constant is evaluated (UNIT-13), by the
     compiler or as the program runs, every `bytes` is in one block, those
     made on the way among them, in the functions it calls too. So a
     constant has one value here too.
  6. How many blocks there are, and where each ends, is no part of the
     language. Native code alone sees it.

  Accepted illustration, complete module:

  ```hgl
  module examples.bytes_in_blocks

  const PING: bytes = convert<bytes>("PI") + convert<bytes>("NG")
  const IN_ONE: bool = (PING + PING).is_contiguous

  const fn collected(parts: list<bytes>) -> bytes {
      var data = convert<bytes>("")
      for piece in parts { data += piece }
      return data
  }

  fn collect(piece: bytes) -> bytes {
      state waiting: bytes = convert<bytes>("")
      when {
          waiting += piece
          return waiting
      }
  }

  test bytes_in_blocks {
      let first = convert<bytes>("PI")
      let last = convert<bytes>("NG")
      assert collected([first, last]) == PING
      assert contiguous(collected([first, last])) == PING
      assert contiguous(collected([first, last])).is_contiguous
      assert PING.is_contiguous && IN_ONE
      assert eval collect(piece: [first, last]) == [first, PING]
  }
  ```

  `collected` gives a value in one block or in several (condition 6), and
  it equals `PING` either way. A test that asserts
  `collected([first, last]).is_contiguous` relies on what condition 3 does
  not promise. Deliberate source rejections, bounded fragments: in
  `collected`, after its loop, `data.is_contiguous = true`
  (`binding.immutable`) and `let n = data.length` (`member.unknown`); and
  `impl const fn getattr_(value: bytes, const name: str) -> i64 => 0` in
  a program, which rejects where it is declared (GEN-19, condition 6).
  Conformance planned.
- **TYPE-25.** A set and a dictionary can go by a part of a struct:
  `set<Option with key {.id}>` holds options, and two with one `id` are one
  member. The type before `with key` says what the values are, and the braces
  say by what two of them are one key. A stream is asked for by such a key
  too, `subscribe marks(what: atomic<Option> with key {.id}) -> f64` (SVC-42).

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.key_parts

  abstract struct Instrument { id: str }

  struct Share : Instrument {}

  struct Option : Instrument { strike: f64 }

  const fn ids(a: Instrument, b: Instrument) -> i64 {
      let found: set<Instrument with key {.id}> = {a, b}
      return len(found)
  }

  const fn kinds(a: Instrument, b: Instrument) -> i64 {
      let found: set<Instrument with key {type, .id}> = {a, b}
      return len(found)
  }

  const fn booked(a: Option, b: Option) -> dict<Option with key {.id}, i64> {
      var book: dict<Option with key {.id}, i64> = {a: 1}
      book[b] = 2
      return book
  }

  const fn strike_in(held: set<Option with key {.id}>) -> f64 {
      for what in held { return what.strike }
      return 0.0
  }

  const fn members<T>(values: set<T>) -> list<T> {
      var found: list<T> = []
      for value in values { append(found, value) }
      return found
  }

  fn latest(what: atomic<Option>) -> set<Option with key {.id}> {
      when { return {what,} }
  }

  fn strike_held(what: atomic<Option>) -> f64 => strike_in(latest(what))

  const fn whole(what: Option) -> i64 {
      # expect-error(type, "key.unstable")
      let found: set<Option> = {what,}
      return len(found)
  }

  const fn struck(what: Option) -> i64 {
      # expect-error(type, "key.unstable")
      let found: set<Option with key {.id, .strike}> = {what,}
      return len(found)
  }

  const fn retyped(held: set<Share with key {.id}>) -> set<Share> {
      # expect-error(type, "type.mismatch")
      return held
  }

  test key_parts {
      let share = Share(id: "a")
      let low = Option(id: "a", strike: 1.0)
      let high = Option(id: "a", strike: 2.0)
      let other = Option(id: "b", strike: 3.0)
      assert low != high
      assert ids(share, low) == 1
      assert kinds(share, low) == 2
      assert kinds(low, high) == 1
      assert len(booked(low, high)) == 1
      for what, count in booked(low, high) {
          assert what == low
          assert count == 2
      }
      let held: set<Option with key {.id}> = {low, high}
      let listed: list<Option> = members(held)
      assert listed == [low]
      assert eval strike_held(what: [low, high, other, high]) == [1.0, _, 3.0, 2.0]
  }
  ```

  In `booked` the entry takes the 2 and keeps the key `low`. `latest`
  publishes nothing for `high` while it holds `low`, whose key that is, so
  the strike 2.0 reaches no reader. Once `other` has taken the place of
  `low`, `high` comes as a new member. Conformance planned.

  The conditions are numbered through the sub-rules.

  TYPE-25a. **What a part is.** A part is a field, `.id`, one reached through
  another, `.what.id`, or the word `type`, for which struct the value is.

  In [`examples.key_parts`](#agreed-value-rules) a `Share` and an `Option` of
  one `id` are one member for `{.id}`, in `ids`, and two for `{type, .id}`, in
  `kinds`.

  1. The names in the braces:
     - A name with a dot is a field of the struct, one that it has from a
       parent included.
     - Or it leads to a field of such a field, `.what.id` (condition 10).
       The part is then the last one, the `id`.
     - The dot names a member of what its place expects, as that of
       `.buy` does (TYPE-7).
     - The bare word `type` is the struct that the value is, with its
       generic arguments, as `x is S` asks it (EXPR-34).
     - A struct with a field `type` can be told apart by both,
       `{type, .type}`.
     - The order of the parts does not count.
  2. Two values are one key where each part is one in both:
     - of `type`, where both are of one struct;
     - of a field, where it is null in both, or where the two values that
       it has would be one member of a set (TYPE-1).

     Nothing else counts, nor do the fields that lead to a part. Equality
     and the key are apart:
     - The `==` of the two values does not change.
     - Core's `==` of two sets is true where they have the same keys, and
       that of two dictionaries where their entries are equal too,
       whatever the fields left out hold.
     - A test's trace goes by the same (TST-4).
     - A `compare_` that a program declares for such a collection says
       what it says.

  TYPE-25b. **What may have parts, and be one.** The parts are a struct's,
  and each is something that a key may hold.

  Deliberate rejections, bounded fragments, with the structs of
  [`examples.key_parts`](#agreed-value-rules):

  | Written | Rejects with | Because |
  | --- | --- | --- |
  | `set<atomic<Option> with key {.id}>` | `type.not_ordinary` | `set<atomic<Option>>` does |
  | `set<Option? with key {.id}>` | `nullable.key` | `set<Option?>` does |
  | `set<str with key {.id}>` | `key.form` | A `str` is no struct |
  | `set<Option with key {.id, .id}>` | `key.form` | A part is named twice |
  | `set<Instrument with key {.strike}>` | `member.unknown` | An `Instrument` has no `strike` |

  3. What stands before the braces, and what in them:
     - Before `with key` stands a struct, abstract or not, that is an
       ordinary value type (TYPE-12) with no `?` (TYPE-14) but as
       condition 9 has it.
     - Or a type parameter stands there, which each instance judges with
       its argument in place (GEN-7s).
     - For the key of a `subscribe`, or of a `mesh`, and for the type of a
       field, this is asked of its value type, the `Option` of an
       `atomic<Option>` (SVC-42).
     - Any other type there rejects, a `str` or a tuple, one with parts in
       it too, and so does a part named twice (`key.form`).
     - What TYPE-12 and TYPE-14 ask goes first, and gives its own code.
     - Each field named is one that its struct has (`member.unknown`).
     - The type of a part is one that a key may hold (TYPE-1): no `f64` at
       any depth (`key.unstable`), and of an abstract struct in it the
       value given is asked that, as TYPE-1 has it.
     - What is no part may be or hold an `f64`, in the struct or in one
       that inherits from it, as the `what` of `{.what.id}` does, and
       nothing warns of it.

  TYPE-25c. **Which value is held.** Of two values of one key that come one
  after the other, a collection holds the first for as long as the key is
  there. It does not where an `atomic` publishes, or a variable is assigned,
  another collection (condition 5).

  In [`examples.key_parts`](#agreed-value-rules), `booked(low, high)` is the
  one entry `{low: 2}`: writing under `high` changed the value, and the key is
  still `low`.

  4. The value held is the one that came first, for as long as its key is
     there, and each collection holds its own.
     - Another value of that key finds it, in `has`, `in`, an index and
       `remove`.
     - Added to a set, it changes nothing.
     - An entry written under it changes in its value and not in its key.
     - A delta that is read names the value held, whichever value wrote
       the change.
     - Once the key has gone, the next value that brings it is held.
     - Of two entries written out the first gives the key, and of `a + b`
       it is `a` that does.
     - Two keys written out that are constants (UNIT-13) of one key reject
       as two equal ones do (EXPR-9).
     - Where two values of one key come with no order between them, as
       from two members of a `map` in one cycle, one of them is held, and
       which is not said.
  5. What a node publishes changes once in an evaluation (TIME-7).
     - A key that was held before the evaluation, and that it takes out
       and brings back, has not gone, whether it writes deltas or a whole
       set or dictionary.
     - This is of a set or a dictionary that publishes its changes by key.
     - One that publishes whole, in an `atomic`, holds the value written
       last, and so does a variable that is assigned another collection.

  TYPE-25d. **The parts in a type.** The collection's type has the
  braces. What a loop over it binds has them only where a key stands inside
  it (condition 7).

  In [`examples.key_parts`](#agreed-value-rules), `members(held)` is a
  `list<Option>`, and `retyped` rejects: a `set<Share with key {.id}>` is no
  `set<Share>`.

  6. The braces are part of the type:
     - `set<Option with key {.id}>` and `set<Option with key {type, .id}>`
       are two types, and `set<Share>` and `set<Share with key {.id}>` are
       two.
     - None is taken for another (`type.mismatch`), since two members of
       the one can be one member of the other.
     - A set or a dictionary written out has the type its place expects
       (EXPR-9).
     - The text of such a type (TYPE-18) has `type` first and then the
       fields, in the order `convert<str>` writes the struct's, at each
       step of a path.
     - Where two declarations of one field are compared (TYPE-4), the braces
       are part of the field's type. A field that two parents, or a parent
       and the struct, declare with two keys, or with one and with none,
       rejects (`field.conflict`).

  Deliberate rejection, bounded fragment, with the `Leg` of
  [`examples.field_hints`](#hints-on-a-structs-field):

  ```hgl
  abstract struct Booked { leg: Leg with key {.id} }

  abstract struct Cleared { leg: Leg with key {type, .id} }

  # expect-error(type, "field.conflict")
  struct Deal : Booked, Cleared {}
  ```

  With `{.id}` in both, `Deal` is accepted. With `leg: Leg` in `Cleared` it
  rejects too. Conformance planned.

  7. Everywhere but in a key the type is the one *without the key's
     parts*:
     - What a loop binds is an `Option`, or a `tuple<str, Option>`.
     - Of a field `leg: Leg with key {.id}` what is read is a `Leg`, and so
       is what a constructor takes.
     - A set's element and a dictionary's key inside such a type stand in
       a key still, and keep theirs: of a set of
       `dict<Option with key {.id}, Option with key {.id}>` a loop binds a
       `dict<Option with key {.id}, Option>`.
     - A type parameter can stand for a struct with its key, or for a type
       with one in it, as a call writes it,
       `members<Option with key {.id}>(held)`, or as a set or a
       dictionary, given or expected, decides it (GEN-2b, condition 8).
     - It is then that key where it stands in a key (condition 9), and the
       type without the key's parts everywhere else, in a `requires` too.
     - Two arguments whose braces differ fit no one T.

  TYPE-25e. **A type parameter and the parts.** Where a declaration writes
  `T with key {.id}`, there T is the struct alone and the key is the one
  written. A set with other braces still does not fit it (condition 6).

  Accepted illustration, bounded fragment, with the `Option` of
  [`examples.key_parts`](#agreed-value-rules):

  ```hgl
  const fn count_of<T>(held: set<T with key {.id}>) -> i64 requires T in {Option} => len(held)
  ```

  Given a `set<Option with key {.id}>`, `count_of` has `Option` for T.

  8. Before `with key` a type parameter is the struct too, whatever key it
     came with:
     - In `held: set<T with key {.id}>` the key is `.id`, and a
       `set<Option with key {.id}>` given there decides T as `Option`.
     - A generic struct or service whose parameter stands in no key of a
       set or a dictionary, at any depth, is one with the key's parts and
       without them (condition 7).
     - The clients of a `subscribe` share a stream by the parts that its
       declaration writes, and by none that a generic argument brings: the
       `keys` of a `subscribe seen<K>(key: atomic<K>)` are a set of K
       without the key's parts, whatever K came with.

  TYPE-25f. **Where the parts stand.** A struct may have its parts inside
  a tuple or a list that is a key, as well as alone.

  Accepted illustration and deliberate rejections of conditions 9 and 10,
  complete module:

  ```hgl
  module examples.key_places

  struct Option {
      id: str
      strike: f64
  }

  struct Leg {
      what: Option?
      quantity: f64
  }

  const fn booked(desk: str, a: Option, b: Option) -> dict<tuple<str, Option with key {.id}>, i64> {
      var book: dict<tuple<str, Option with key {.id}>, i64> = {(desk, a): 1}
      book[(desk, b)] = 2
      return book
  }

  const fn options_of<K, V>(book: dict<tuple<str, K>, V>) -> list<K> {
      var found: list<K> = []
      for key, value in book { append(found, key[1]) }
      return found
  }

  const fn baskets(a: list<Option>, b: list<Option>) -> i64 {
      let found: set<list<Option with key {.id}>> = {a, b}
      return len(found)
  }

  const fn legs(a: Leg, b: Leg) -> i64 {
      let found: set<Leg with key {.what.id}> = {a, b}
      return len(found)
  }

  const fn paired(what: Option) -> i64 {
      # expect-error(type, "key.unstable")
      let found: set<tuple<str, Option>> = {("x", what),}
      return len(found)
  }

  const fn by_option(leg: Leg) -> i64 {
      # expect-error(type, "key.unstable")
      let found: set<Leg with key {.what}> = {leg,}
      return len(found)
  }

  const fn by_length(leg: Leg) -> i64 {
      # expect-error(type, "key.form")
      let found: set<Leg with key {.what.id.length}> = {leg,}
      return len(found)
  }

  test key_places {
      let low = Option(id: "a", strike: 1.0)
      let high = Option(id: "a", strike: 2.0)
      let other = Option(id: "b", strike: 3.0)
      assert len(booked("x", low, high)) == 1
      assert len(booked("x", low, other)) == 2
      for key, count in booked("x", low, high) {
          assert key == ("x", low)
          assert count == 2
      }
      assert options_of(booked("x", low, high)) == [low]
      assert baskets([low, other], [high, other]) == 1
      assert baskets([low, other], [other, low]) == 2
      let bare = Leg(what: null, quantity: 1.0)
      assert legs(Leg(what: low, quantity: 1.0), Leg(what: high, quantity: 2.0)) == 1
      assert legs(Leg(what: low, quantity: 1.0), bare) == 2
      assert legs(bare, Leg(what: null, quantity: 2.0)) == 1
  }
  ```

  In `booked` the key held is the whole tuple that came first, `("x", low)`.
  Conformance planned.

  9. The parts follow a struct wherever it stands in a key. These stand in
     one:
     - the element of a set and the key of a dictionary;
     - the value type of the key of a `subscribe`, or of a `mesh`, for the
       parts that its declaration writes (condition 8);
     - a position of a tuple, the element of a list, the key and the value
       of a dictionary, and either side of a `result`, where that type
       itself stands in one.

     Of a key so made:
     - `dict<tuple<str, Option with key {.id}>, f64>` has a price for each
       desk and each `id`: two tuples are one key where each position is
       one in both, and two options are by their parts.
     - A struct in such a place may have a `?` where TYPE-14 admits one,
       `tuple<str, Option? with key {.id}>`, and two nulls are one.
     - The type of a struct's field may have parts too, those that its
       declaration writes (condition 8), and at the places in it that
       would have them if it stood in a key. That makes the field no key.
       Where the field's type is an `atomic`, the places are those in its
       value type: `legs: atomic<list<Leg with key {.id}>>`, with the `Leg`
       of [`examples.field_hints`](#hints-on-a-structs-field).
     - A struct that is a key goes, in a field so written, by the field's
       parts (TYPE-1). With the `Trade` and the `Leg` of
       [`examples.field_hints`](#hints-on-a-structs-field), whose hints are
       proposed and have no part in this, and its field
       `leg: Leg with key {.id}`, two trades that differ in the rest of
       their legs alone are one member of a `set<Trade>`, and are not
       equal. The `f64` of a `Leg` does not keep a `Trade` out of a key.
     - Written in no key, in no field and in no generic argument
       (condition 7), the parts are a syntax rejection,
       `let x: list<tuple<str, Option with key {.id}>>`.
     - The argument of a generic struct does not stand in a key because
       the struct does: for a `Pair<T>` with the field `first: T`,
       `set<Pair<Option with key {.id}>>` is a `set<Pair<Option>>`
       (condition 8). The parts then follow the whole,
       `set<Pair<Option> with key {.first.id}>`.

  TYPE-25g. **A path to a part.** The dots can lead through a field that
  holds a struct.

  In [`examples.key_places`](#agreed-value-rules), `legs` compares two legs by
  `{.what.id}`, and `by_length` rejects, as its `.length` follows the `id`, a
  `str`.

  10. A part may be a field of a field, to any depth.
      `Leg with key {.what.id}` goes by the `id` of the option that is a
      leg's `what`.
      - Each name but the last is a field whose value is a struct,
        abstract or not, with a `?` or without, and the name after it is a
        field of that struct.
      - The names before the last only lead to the part: it alone is
        compared, and asked what a key may hold.
      - Where one on the way is null, the part is null, so two legs with
        no option are one key. With an `id: str?` so are a leg with no
        option and one whose option has a null `id`.
      - No name follows a field of another type (`key.form`), so a
        property is no part, as the `hour` of a `datetime`.
      - A `type` after a dot is a field here too: which struct a leg's
        `what` is, no part says.
      - A part that lies in another one named rejects as a part named
        twice does, `{.what, .what.id}`.
- **TYPE-2.** Temporal scalar domains are: Gregorian `date` (years 1–9999),
  microsecond `time`, UTC-instant `datetime`, elapsed `duration`, local
  `civil_datetime`, named `timezone`, resolved `zoned_datetime`, and
  date-independent `zoned_time`. Instants/durations use signed 64-bit
  microseconds. Literal instants must fall in years 1 to 9999 in UTC
  (LEX-19, LEX-12). A value made as the program runs keeps to those years. A
  `datetime` is in the years 1 to 9999 in UTC, and a `civil_datetime` in
  the years 1 to 9999. A `zoned_datetime` is in them both as a UTC instant
  and on its wall clock. A result outside them fails with
  `numeric.out_of_range` (core's OPS-10), so every `year` reads 1 to 9999.
  A `zoned_datetime` has its offset however it was written, with one or
  without (LEX-12), and its text gives it. Where the offset's seconds are not
  zero the text gives them too, `-04:56:02`, and is then no literal (LEX-19).
  Two `zoned_datetime` values are equal when both their instants and their
  zone names are: one instant in two zones, or under two aliases of one
  zone, is two values. Compared as UTC, they are equal when their instants
  are. That comparison is written `a =={utc: true} b`, beside the
  tolerance options (EXPR-10). A duration added to a zoned datetime, or taken
  from one, moves its instant, not its wall clock. Zone aliases are distinct
  names.

  Six types have read-only date or clock properties of type `i64`.
  The date properties are `year`, `month` and `day`. The clock properties
  are `hour`, `minute`, `second` and `microsecond`. These are all the
  members each type has (GEN-19).

  | Type | Properties | Source of the parts |
  | --- | --- | --- |
  | `date` | Date | Its calendar date |
  | `time`, `zoned_time` | Clock | The stated time, with no date needed |
  | `civil_datetime` | Date and clock | Its local date and time |
  | `datetime` | Date and clock | UTC, whatever offset the literal used |
  | `zoned_datetime` | Date and clock | Its own zone at that instant |

  No read uses the host's local zone. The [Core member contract](https://github.com/hhenson/hgl_core/blob/main/spec/indexing-and-members.md)
  gives the values (IDX-8).

  Each of these fails where it is evaluated, with `numeric.out_of_range`.
  Conformance planned.

  | Expression | What is out of range |
  | --- | --- |
  | `@9999-12-31T23:30+00:00 + 1h` | The UTC instant, in the year 10000 |
  | `@9999-12-31T20:00+09:00[Etc/GMT-9] + 5h` | The wall clock, 01:00 on 1 January 10000. The instant, 16:00 UTC, is in range |
  | `@0001-01-01T03:00-05:00[Etc/GMT+5] - 4h` | The wall clock, in the year 0. The instant is in range |
  | `@9999-12-31T23:30 + 1h` | A `civil_datetime` in the year 10000 |
- **TYPE-17.** A `tenor` is a rule for moving a `date`, and no elapsed time.
  It is a count of months and a count of days, or it is a count of business
  days; each count is a signed 64-bit integer. Two tenors are equal when they
  are of the same form and their counts are equal, however each was written:
  `1Y` is `12M` and `1W` is `7D`, `1M` is not `30D`, and `0B` is not `0D`.
  The core contract gives a tenor's operators, how each form moves a date,
  and what a business day is.
- **TYPE-3.** Structs are nominal, with public ordered fields and no methods.
  Only abstract structs may be parents, each listed once; abstract values are
  not constructible. Concrete structs are final. Generic applications are
  invariant by origin and complete canonical arguments, a value argument
  by its value (UNIT-13). A struct is a value
  where an abstract struct it inherits from is expected, through any number
  of parents, each with the arguments the struct below gives it; a
  `list<Child>` is no `list<Base>`. So it is with connections: one of
  `Child` is taken where one of `Base` is expected, and one of
  `atomic<Child>` where one of `atomic<Base>` is, since it carries one
  whole `Child`. Each is the widening to a struct its type inherits from
  (GEN-5d). The value is still the `Child` it was made as, and `x is Child`
  asks it (EXPR-34). A plain connection of a `Child` is one still in a
  graph, and a node has the `Base` that it declares (TIME-9a). An
  `atomic<list<Child>>` is no `atomic<list<Base>>`, and an `atomic<Base>`
  is no `atomic<Child>`.
- **TYPE-4.** A typed field introduction fixes its type and optionality. A
  field is optional when its type is nullable, `T?`, or an `atomic<...>` of
  a nullable type, `atomic<T?>`, and only an optional field's default may
  be null. A field a struct has from a generic parent has the type that
  parent's arguments give it: with `abstract struct Base<T> { value: T }`,
  `value` is optional in `struct Child : Base<i64?>`, which may write
  `value = null`. So has a struct's own field, with the arguments the
  struct is given: the `value: T` of a `Box<i64?>` is optional. A type
  parameter written with no `?` is not nullable:
  `value: T = null` rejects. An untyped inherited override changes only the
  construction default of a field a parent has. Required fields may have
  defaults; optional fields may have non-null defaults. A struct's members
  have distinct names. A field a struct has from two parents, or from a
  parent and itself, has one type and optionality, a generic parent's
  arguments standing for its parameters; a conflict is an error
  (`field.conflict`). The parts of a key that a declaration writes are part
  of that type (TYPE-25, condition 6). One field reached by two paths is
  one field.
- **TYPE-5.** An ordinary constructor supplies complete required data. Its
  arguments are named, and a field with a default, or an optional one, may
  be left out.

  Accepted illustration, complete module:

  ```hgl
  module examples.constructed_structs

  struct Point {
      x: i64
      label: str?
      scale: i64 = 1
  }

  const fn x_of(p: Point) -> i64 => p.x

  test constructed_structs {
      let whole = Point(scale: 2, x: 3, label: "a")
      let short = Point(x: 3)
      let keyed: Point = {x: 3}
      assert whole.scale == 2
      assert short.label == null && short.scale == 1
      assert keyed == short
      assert x_of({x: 3}) == 3
  }
  ```

  `short` leaves out `label`, which is null, and `scale`, which has its
  default. `Point(3)` rejects, as its argument has no name. Conformance planned.

  1. Each argument is named, for a field the struct has, a parent's
     included, in any order. A constructor takes no positional argument.
  2. A field with a default, its own or one a struct below gives it, may
     be left out, and then has that default.
  3. A declaration of a field that writes no default gives none and
     removes none. Two declarations that each write a default are UNIT-9's
     case.
  4. An optional field with no default may be left out too, and is then null.
     TYPE-5c says what it is in a connection.
  5. Fields are declared in any order.
  6. Written arguments evaluate once in source order; failure prevents
     later arguments.
  7. Defaults are evaluated only when omitted.
  8. Retained results own their data; later mutation of a source cannot
     change an earlier retained value.
  9. A constructor given no connection is an ordinary value in composition
     too, as it is in value code and in a hook, where no argument is a
     connection. TYPE-5b to TYPE-5e are for one given a connection in
     composition.

  TYPE-5a. **Braces in place of the name.** Where a concrete struct is expected,
  `{x: 3}` can construct it with no name written.

  In [`examples.constructed_structs`](#agreed-value-rules),
  `let keyed: Point = {x: 3}` and `x_of({x: 3})` each construct `Point(x: 3)`,
  and so would `var q: Point = {x: 3}`.

  1. When the expected type identifies a concrete struct, a nonempty
     literal with named fields constructs it by the same rules.
  2. Each field name is an unquoted member name resolved against the
     struct, even when a local variable has that name.
  3. A field's expected type supplies the same context to a nested
     literal.
  4. Field names alone never select a struct type.
  5. The named constructor remains available wherever an expression is
     allowed, including a call with zero arguments when all fields may be
     omitted.

  TYPE-5b. **A constructor given a connection.** In composition, a
  constructor given a connection for any field describes a connection of
  the struct (TYPE-9) whose fields are what it gives them.

  Accepted illustration, complete module:

  ```hgl
  module examples.struct_connections

  struct Quote {
      bid: f64
      ask: f64
  }

  struct NotedQuote {
      bid: f64
      note: str?
  }

  fn bid_of(bid: f64, ask: f64) -> f64 => Quote(bid: bid, ask: ask).bid

  fn noted(quote: NotedQuote) -> tuple<bool, bool, bool> {
      when { return (valid(quote), all_valid(quote), valid(quote.note)) }
  }

  fn left_out(bid: f64) -> tuple<bool, bool, bool> => noted(NotedQuote(bid: bid))

  fn given_null(bid: f64) -> tuple<bool, bool, bool> => noted(NotedQuote(bid: bid, note: null))

  test struct_connections {
      assert eval bid_of(bid: [1.0, _, 3.0], ask: [_, 2.0]) == [1.0, _, 3.0]
      assert eval left_out(bid: [1.0]) == [(true, true, false)]
      assert eval given_null(bid: [1.0]) == [(true, true, true)]
  }
  ```

  In `bid_of`, `Quote(bid: bid, ask: ask).bid` is `bid`, valid before
  `ask` is, where a value function that constructs the `Quote`, lifted,
  publishes nothing until both are valid (FN-11). Conformance planned.

  1. It is no call that is lifted (FN-6): it makes no node, and nothing is
     read where the graph is built (FN-3). The constructor reads nothing
     and fails nothing.
  2. A field takes what it is given as a temporal parameter of the field's
     type takes its argument: a connection, or an ordinary value, which is
     the constant it is wherever a connection is expected (FN-3).
  3. Each field is the connection it was given, in the same cycle, and the
     struct's validity, modification and delta are its fields' (TIME-9,
     TYPE-16).
  4. Where the connection carries the field's type, the field is valid,
     ticks and has its delta as that connection does. TYPE-5d says what it
     is where the connection carries another type.
  5. A constructor, a tuple (EXPR-8) or a list written out (EXPR-9) given a
     connection may itself be a field's value, at any depth, and a keyed
     literal describes the connection its constructor does.
  6. Generic arguments are inferred from the types the connections carry,
     as from values (GEN-2, GEN-11).
  7. The connection is structural: where an `atomic` of the struct is
     expected it rejects (`type.mismatch`, EXPR-5).

  TYPE-5c. **A field left out, or given `null`, of such a struct.** The
  field is a constant, or it is never valid.

  In [`examples.struct_connections`](#agreed-value-rules), the `note` of
  `left_out` is never valid, and that of `given_null` is valid and holds null.

  1. A field left out is as a temporal parameter of its type left out is
     (UNIT-8). One with a default that is not null is the constant of that
     default.
  2. An optional field (TYPE-4) with no default, or with a default of null,
     left out is a child that is never valid. `NotedQuote(bid: bid)` is
     valid and all valid once `bid` is and not before (TIME-9), and read
     whole its `note` is null, which `valid` of that child tells from a
     published null (TIME-1, TYPE-15).
  3. `null` written for a field has the type the field expects (TYPE-14),
     so the field's type, taken whole, says what it is:

     | The field's type | `null` written is |
     | --- | --- |
     | A `T?` of an ordinary value type, or an `atomic<T?>` | The constant null, which the type publishes: the `note` of `NotedQuote(bid: bid, note: null)` is valid from when the graph starts |
     | A `V?` of a V that is no ordinary value type (TYPE-14, TYPE-16) | The field left out, as `null` written for an optional `signal` input is (UNIT-8): with a field `prices: rolling_window<f64, 5>?`, `Book(bid: bid, prices: null)` is `Book(bid: bid)` |

  4. The second row holds whatever V publishes, a null of its own included:
     the `null` is the `V?`'s, whose `?` says only that the field may be
     left out, and it is not taken as a V. With a field
     `levels: atomic<list<i64>?>?`, `Depth(bid: bid, levels: null)` is
     `Depth(bid: bid)`, and `valid` of its `levels` is false in every
     cycle.
  5. A null that such a field publishes is one that a connection of
     `atomic<list<i64>?>` given to it publishes, and `valid` of the field
     is true from the cycle in which that connection first publishes.

  TYPE-5d. **A connection of another type.** A field can take a connection
  that carries a type other than its own.

  With `checked` a connection of `result<i64, error>`, `parsed` one of
  `result<i64?, error>` and `maybe_bid` one of `f64?`, and with the `Quote` of
  [`examples.struct_connections`](#agreed-value-rules):

  | The field | Given | In a cycle in which that publishes | Holds |
  | --- | --- | --- | --- |
  | `outcome: result<i64, error>?` | `checked` | `err(e)` | `err(e)` |
  | `count: i64?` | `checked` | `err(e)` | null |
  | `count: i64?` | `parsed` | `ok(null)`, or `err(e)` | null |
  | `bid: f64` of `Quote` | `maybe_bid` | | `Quote(bid: maybe_bid, ask: ask)` rejects at `maybe_bid`, and so does `Quote(bid: maybe_bid, ask: ask).ask`, which reads no `bid` |

  1. Where the connection carries another type that the field takes, a T
     for a field of `T?` (TYPE-14) or one that ERR-15's table admits, the
     field is that connection in the form the field's type gives it, valid
     and ticking as the connection does, but for the two cases that ERR-15
     sets apart.
  2. A field of `result<T, error>?` is given the result itself, as any T is
     given to a field of `T?`: a failure is the field's value and keeps its
     error.
  3. A field of `T?` given a `result<T, error>` or a `result<T?, error>` is
     a success's value, or null for a failure, whose error is not kept.
  4. A field of T, a T that is not nullable, takes no connection of `T?`,
     of `result<T, error>` or of `result<T?, error>`: the constructor
     rejects there (`type.mismatch`, ERR-12, ERR-15), whether or not
     anything reads the field.
  5. The field's delta is that of the field's type (TYPE-16), of what the
     connection publishes in the form taken: a failure is a null in it only
     in a field of `T?`.

  TYPE-5e. **A signal given to a field.** A `signal` is no field, with `?`
  or without (TYPE-12, TYPE-14), and which code rejects one depends on what
  decides the field's type.

  Deliberate rejections, complete module:

  ```hgl
  module examples.signal_fields

  struct Box<T> { value: T }

  struct Pair<T> {
      first: T
      second: T
  }

  fn undecided(tick: signal) -> i64 {
      # expect-error(type, "signal.position")
      let b = Box(value: tick)
      return 1
  }

  fn written(tick: signal) -> i64 {
      # expect-error(type, "type.mismatch")
      let b = Box<i64>(value: tick)
      return 1
  }

  fn expected(tick: signal) -> i64 {
      # expect-error(type, "type.mismatch")
      let b: Box<i64> = Box(value: tick)
      return 1
  }

  fn second(bid: f64, tick: signal) -> i64 {
      # expect-error(type, "type.mismatch")
      let p = Pair(first: bid, second: tick)
      return 1
  }

  fn first(bid: f64, tick: signal) -> i64 {
      # expect-error(type, "signal.position")
      let p = Pair(first: tick, second: bid)
      return 1
  }
  ```

  Conformance planned.

  1. What a connection of `signal` or of `signal?` given to a field rejects
     with follows the field's type as GEN-2 resolves it for that
     constructor.
  2. Where the field's type is a type parameter, `value: T`, or the
     nullable of one, `value: T?`, and that connection is what decides the
     parameter, the connection would be that field's type, and rejects
     (`signal.position`): `Box(value: tick)`, where nothing else says what
     T is.
  3. So does a connection whose type is a type parameter, in an instance of
     a generic declaration that binds that parameter to `signal` or to
     `signal?` (GEN-7, I11).
  4. Where the parameter is decided before that connection is checked, the
     field has the type so decided. What decides it is the generic
     arguments the constructor writes, the type its place expects, or
     another field, where that field is the one that decides it (GEN-2).
  5. Given to such a field, or to a field of any other type, a signal is a
     value of another type (`type.mismatch`), as it is given to a parameter
     of that type.
- **TYPE-6.** A struct holds the structs its fields' types name at any depth,
  the fields it has from its parents included, and whatever each of those
  structs holds in turn, a generic one with its arguments in place. A field
  whose type is an abstract struct holds every struct that inherits from it.
  A field is recursive when it holds its own struct: in `struct A { b: B }`,
  `struct B { c: C }`, `struct C { a: A }` each of the three fields is.
  Wherever the type of a recursive field names a struct of another module,
  by which the field holds its own, it names it inside an `atomic<...>`. A
  generic struct that holds it only by an argument that the type gives it
  is no such struct: `next: lib::Box<Node>?` names `Node` itself. With an
  abstract struct `Instrument` of a module `lib`,
  `struct Option : lib::Instrument` may have a field
  `on: atomic<lib::Instrument?>`, and `struct Basket : lib::Instrument` a
  field `legs: dict<str, atomic<lib::Instrument>>`. A field that names a
  struct of its own module, which in turn has such a field, is recursive as
  within one module: `legs: dict<str, atomic<Leg>>`, where `Leg` has the
  field `of: atomic<lib::Instrument?>`. A cycle through such a field counts
  for the fields of its own module alone: it makes no field of `lib`
  recursive. Where fields of two modules are such fields of one cycle, it
  counts for neither. So that the recursion
  can end, a recursive field has a value that holds no struct of its cycle.
  It is optional (TYPE-4), `Node?`, `atomic<Node?>`, or `atomic<Node>?`, and
  may be null; or it holds the struct only as elements of a collection that
  may be empty. Inside an `atomic<...>` that is an unsized list, a list of
  size zero, a set, or a dictionary: `atomic<list<Tree>>`. Outside one it is
  an unsized list or a dictionary whose elements are each an `atomic<...>`:
  `dict<str, atomic<Folder>>`. A list of any other size and a tuple do not
  end it. A recursive field's default, its own
  or a descendant's, is such a value: `null`, or the empty collection,
  `[]`, `{,}` or `{:}`.
  Descendants cannot remove a null default it has, not for an empty
  collection either. It gives a struct of its cycle each generic parameter
  whole, `Node<T>`, and no type built from one, `Node<list<T>>`. Cycles
  through inheritance are rejected. Outside an `atomic<...>` so are cycles
  through a dictionary's keys, and through the elements of any collection
  but those two. Cross-module references to
  non-recursive public structs remain admitted.
- **TYPE-7.** Enum members are distinct typed constants with distinct names.
  `Side.buy` names one, through an alias as `alias::Side.buy`. Where a
  position expects
  the enum's type, `.member` names one too: the value of an argument or
  configuration option of that type, an initializer or result declared with
  it, a value assigned to a `var` of it, an element of a tuple, list, or set
  expected to hold it, an operand compared with it, a `switch` label for a
  selector of it.
  With no enum type expected, `.member` rejects. Unnumbered numbering starts
  at zero and increments the previous member; explicit numbers reset the
  next value. Values fit signed `i64`; duplicates and overflow reject.
  A call of the enum's name constructs a member. It takes one argument, by
  position, that is an `i64` or a `str`, and any other type rejects:
  `Side(1)` is the member whose number is 1, and `Side("buy")` the member of
  that exact name. Construction is checked: a constant that is no member's
  number or name rejects, and a value that is none fails where it is
  evaluated, with the code `enum.no_member`. In composition, given a
  connection, the call is lifted, as a value helper's call is (FN-6): a
  node that publishes the member each time the connection ticks, and
  fails with `enum.no_member` in a cycle in which it carries no member's
  number or name. String conversion returns
  the member name. Numeric conversion, to the member's number and from
  it, is explicit. Core's
  [conversion contract](https://github.com/hhenson/hgl_core/blob/main/spec/scalar-operators.md)
  gives each.
- **TYPE-8.** `any` owns a boxed value with its exact contained type; boxing
  adds no numeric conversion. Equality across contained types is false.
  Operations needing an absent capability fail rather than inventing an
  order/hash. Empty and populated boxes remain distinct. Container and retained
  copies preserve independent owned children.
- **TYPE-14.** `T?` denotes an ordinary value that is either a T or null, where
  T is an admitted ordinary value type. It may annotate parameters, results,
  bindings, and admitted container element/value positions. A set's element
  and a dictionary's key are never null and take no `?`. Where T is no
  ordinary value type, as `rolling_window<f64, 5>`, `atomic<Quote>`, and
  `signal` are not, `T?` is admitted only as the whole type
  of a function's temporal parameter, whose argument may be omitted
  (UNIT-8) unless the parameter is `var` (FN-15, GEN-21), or
  of a struct field, which is then optional (TYPE-4); `signal` is no field
  with `?` or without (TYPE-12). It is no result type, local's annotation,
  or part of another type. Nullability is
  independent of a callable's temporal/value role and of fixed configuration.
  `BufferPool?` is admitted where TIME-13 has it, and nowhere else.
  A T is a value where a `T?` is expected. `null` has the nullable type its
  place expects, and rejects where nothing gives it one: `let x = null`.
  It does not make null an admitted value of unqualified T. An ordinary
  `T?` given where a T is expected is read, and a null
  fails the read; a connection of `T?` given there rejects (ERR-12).
  A place that holds one is assigned through as it is read (GEN-20g).
  Payload use follows
  [nullable refinement](errors-and-diagnostics.md#nullable-value-refinement).
- **TYPE-15.** The suffix applies to the complete preceding type: `list<f64?>`
  has nullable elements; `list<f64>?` is a nullable list value. A present null
  is ordinary data, distinct from an invalid temporal input or silence. In a
  type with children read whole (TIME-9), an optional child that is not
  valid and that the whole value keeps, a field or a position, is null as
  well (TIME-1), where a dictionary's entry that is not valid is left out
  of it; `valid` of the child tells the two apart.
  Nullable/default lifted argument binding follows FN-11. `?` is written
  only in a type, where it declares nullability; no expression takes it.
  Field requiredness/defaults still follow TYPE-4.
- **TYPE-18.** A type is a value, of the type `Type`. A `Type` is an
  ordinary value and a constant, fixed where the program is compiled
  (for duplicate keys or members in a dictionary or set written out,
  EXPR-9 uses UNIT-13's constant, so a local or parameter of `Type` is
  never one).
  The spelling `Type` is reserved in type names. A declaration introducing
  a type named `Type`, including a type parameter, rejects at its name.
  In value names and member names it is an ordinary identifier. With
  `enum Kind { Type }` and `struct Row { Type: Kind }`,
  `let Type = Row(Type: Kind.Type)` binds a value whose field
  `Type.Type` holds `Kind.Type`.
  For `let t: Type = type(42)`, `t` describes `i64`, `type(t)` describes
  `Type`, and `type(type(t)) == type(t)`.
  `type(e)` is the type of the expression `e` as the program's text gives
  it, and evaluates nothing of `e`: with `values: list<i64, 2>`,
  `type(values)` is `list<i64, 2>`, and with
  `change: delta<list<i64, 2>>`, `type(change)` is
  `delta<list<i64, 2>>`. In an instance of a generic declaration it is
  the instance's type, and of a connection it is the type of the value
  the connection carries. Two types are equal, by `==`, where they are one
  type (GEN-13), and a `Type` is an element of a set and a key of a
  dictionary. A `Type` has text, its canonical spelling, which core gives
  through `convert<str>` (FMT-5): `format("{}", type(values))` is
  `list<i64, 2>`. A generic struct's type is written as its name followed
  by its arguments in `<>`: a type argument by this same rule, a value
  argument as FMT-5 writes it with no specifier (`Timed<5m>`,
  `Scaled<1.0>`), an enum member with its enum's name
  (`Moded<TextMode.on>`), and a `str` as its string literal, in quotes
  and with the escapes FMT-5 gives a `str` among a compound value's
  parts (`Named<"cost">`, `Named<"a, b">`, `Named<"say \"hi\"">`). A
  `str` is written so wherever it stands in a value argument: inside a
  list or a tuple (`Keyed<["bid", "ask"]>`, `Paired<("bid", 1)>`), and
  as the value of a `str?`. The type of a native type with arguments
  (NATIVE-8) is written as a generic struct's is: `frame<Trade>`,
  for the `Trade` of [`examples.frames`](#agreed-tables).
  The type of an `any` is `any`, whatever it holds. TYPE-19 proposes
  that no connection carries a `Type`.

## Hints on a struct's field

- **HINT-1.** A field of a struct can say how it is best held, with one or
  more *hints* after its type: `symbol: str with few_values`. A hint is a
  property that a library declares. The language has no list of them, and a
  name after `with` that no hint in scope has rejects, at the name.

  Proposed illustration (HINT-4 to HINT-6), complete module:

  ```hgl
  module examples.field_hints

  /**
  A field with few different values.

  Args:
      bits: How many bits say which of them a row has.
  */
  export hint few_values<T>{bits: i64 = 16} requires T in {str, i64} || T in struct

  /** A field that most readers of a row want. */
  export hint often_read

  struct Leg {
      id: str
      strike: f64
  }

  struct Trade {
      symbol: str with few_values, often_read
      leg: Leg with key {.id}, few_values
      venue: str? with few_values{bits: 12} = null
      quantity: i64
  }

  const fn strike_of(leg: Leg) -> f64 => leg.strike

  const fn listed<S>(row: S) -> bool
      requires each T in field_types(S) { T in {str, str?, Leg, i64} } => true

  test field_hints {
      let low = Trade(symbol: "a", leg: Leg(id: "x", strike: 1.0), quantity: 5)
      let high = Trade(symbol: "a", leg: Leg(id: "x", strike: 2.0), quantity: 5)
      let symbol: str = low.symbol
      assert symbol == "a"
      assert strike_of(high.leg) == 2.0
      assert listed(low)
      assert low != high
      let found: set<Trade> = {low, high}
      assert len(found) == 1
  }
  ```

  `found` has one member because of the `key {.id}` of `leg` (TYPE-25,
  condition 9), and no hint has a part in it. Conformance planned.

  1. A hint stands on a field of a struct, abstract or not, and nowhere
     else: on no parameter, result, local or constant, on no property of a
     native type, and in no other type. Written there it is a syntax
     rejection (`syntax.expected_token`), `let x: str with few_values` and
     `list<str with few_values>`.
  2. The hints follow the field's whole type, its `?` included, and stand
     before its default.
  3. Several stand in one list, with commas. `key {...}` shares the list,
     `with key {.id}, few_values`. It is no hint: it makes a type
     (TYPE-25), and two declarations of one field that differ in it
     conflict (TYPE-25, condition 6).
  4. Only this list goes on after a comma. In `<...>` and in a parameter
     list a comma after `with key {...}` ends the argument or the
     parameter: `dict<Leg with key {.id}, i64>`.
  5. A hint takes settings in braces, each by its name, as a call takes its
     configuration (EXPR-10): `few_values{bits: 12}`.
- **HINT-2.** A hint never changes what a value means. With it and without
  it every result, comparison, order and text is the same.

  In [`examples.field_hints`](#hints-on-a-structs-field) the `symbol` of a
  `Trade` is a `str` as any other.

  1. A hint makes no other type. A field with one and a field without take
     the same values, and are of one type wherever two fields are compared:
     in two declarations of one field (TYPE-4), and in what `field_types`
     gives (GEN-10e). The text of a type names none (TYPE-18).
  2. A target may leave a hint unused, and need not say so.
  3. A hint whose setting does not suit the data is no failure.
     Whoever holds the data takes the room that it needs: a field
     `few_values{bits: 1}` holds three different values as any field does.
  4. No expression and no `requires` reads the hints of a field, as its
     result could then differ with them.
- **HINT-3.** A field that one struct has from another comes with its hints,
  as it comes with its type, `?` and default. So a field that a struct
  inherits has the hints that its parent wrote, and keeps them where the
  struct gives it another default, `venue = "x"`.
- **HINT-4.** Proposed: where a struct has one field by several declarations,
  from two parents or from a parent and itself, it has every hint that one
  of them writes. Of a hint that two of them write, the settings are those of
  the last, in the order in which UNIT-9 reads defaults, and the settings of
  two are not mixed. A declaration that writes no hint removes none. That the
  hints differ is no conflict (`field.conflict`).

  Proposed illustration, bounded fragment, with the hints of
  [`examples.field_hints`](#hints-on-a-structs-field):

  ```hgl
  abstract struct Named { name: str with few_values{bits: 8} }

  abstract struct Shown { name: str with often_read }

  struct Desk : Named, Shown { name: str with few_values }
  ```

  The `name` of a `Desk` has `often_read`, and `few_values` with its default
  of 16 bits.
- **HINT-5.** Proposed: a module declares a hint at its top level, beside its
  structs and operators:
  `export hint few_values<T>{bits: i64 = 16} requires T in {str, i64}`. The
  name in `<...>` is the type of the field that the hint stands on, the
  braces are its settings, and the `requires` says which types it takes.

  1. T and the `requires` may be left out, and the hint then stands on a
     field of any type: `hint often_read`. A `requires` may ask of T what
     that of a struct may ask of a parameter (GEN-3), but for a
     [named operator requirement](generics-and-operators.md#terms), which
     rejects at the operator's name (`hint.requirement`). It names no
     setting (`name.unknown`).
  2. T is the field's type without its `?` and without the key's parts
     (TYPE-25, condition 7). So a hint for a `str` stands on a `str?` too,
     and one for a struct on a `Leg with key {.id}`.
  3. A setting has a name, an ordinary value type, and a default or none.
     One with no default is given at every use. Its name is no other
     setting's and not T's (`name.duplicate`, at the later name). Its type
     does not name T (`hint.setting`, at T).
  4. What a setting is given, by a field or by its default, is a
     compile-time constant of its type (UNIT-13), so a value computed from a
     `zoned_datetime` written without an offset is none (LEX-12). A default
     is judged where the hint is declared, whether a field leaves it out or
     not, and its names resolve there (UNIT-7). One that is no such constant
     is `argument.constant`, at the default. No setting is evaluated as a
     program runs.
  5. A field may also give a generic value parameter of its struct, by its
     name alone. With the `few_values` of
     [`examples.field_hints`](#hints-on-a-structs-field), each `Row` of
     `struct Row<const N: i64> { x: str with few_values{bits: N} }` has the
     N it is applied with. What is worked out from a
     generic parameter, `N + 1`, is `argument.constant`, at the expression.
     So no fault of a setting waits for the struct's arguments, and each is
     found where the struct is declared.
  6. `hint` has this meaning only where a top-level item of a file begins,
     after `export` there too, and a name follows it (LEX-10). It is an
     ordinary name everywhere else, `hint(1)` among them. A test declares no
     hint.
  7. The name of a hint is looked up only after the `with` of a field, and
     no other name is. So a hint takes no name from a program: one module may
     have a hint and a function, a struct or a constant of one name, and a
     program may use the name of a hint that it imports, or that the prelude
     has, for a declaration or a local of its own.
  8. Among hints, a name is private unless exported, is imported by `use`, is
     reached through an alias, `held::few_values`, and is taken once, as
     UNIT-2, UNIT-3, UNIT-5, UNIT-10 and UNIT-12 have it (`name.duplicate`).
     A `use` of a name that a module exports for a hint and for another
     declaration binds both.
  9. A hint is no part of a type, so a struct that is exported may use one
     that is private.
  10. No hint is named `key` (`name.reserved`).
  11. A documentation comment documents a hint, and its `Args:` name the
      settings (SDOC-1, SDOC-3).

  Proposed illustration, complete module, which imports a hint of
  [`examples.field_hints`](#hints-on-a-structs-field) and has a function of
  that name. Conformance planned:

  ```hgl
  module examples.imported_hints

  use examples.field_hints::{few_values}

  struct Order {
      with: str with few_values
      hint: i64
  }

  const fn few_values(values: list<str>) -> bool => len(values) < 10

  const fn hint(order: Order) -> i64 => order.hint

  test imported_hints {
      assert few_values(["a", "b"])
      assert hint(Order(with: "a", hint: 2)) == 2
  }
  ```
- **HINT-6.** Proposed: in the list after a field's type `key {...}` stands
  first, being part of the type, and the order of the hints after it says
  nothing. A list that breaks a rule of this section rejects where the
  struct is declared.

  Proposed illustration, deliberate rejections, bounded fragments, each a
  field of a struct with the declarations of
  [`examples.field_hints`](#hints-on-a-structs-field). Each is a source
  rejection, before any run: `hint.order` while the source is parsed, the
  others while the declaration is checked. Conformance planned:

  | Written | Rejects with | At |
  | --- | --- | --- |
  | `symbol: str with few_value` | `hint.unknown` | `few_value`, which no hint in scope has for its name |
  | `price: f64 with few_values` | `hint.type` | `few_values`, which takes no `f64` |
  | `symbol: str with few_values, few_values{bits: 4}` | `hint.duplicate` | The second `few_values` |
  | `leg: Leg with few_values, key {.id}` | `hint.order` | `key` |
  | `symbol: str with few_values{bit: 4}` | `argument.unknown` | `bit` |
  | `symbol: str with few_values{bits: 4, bits: 5}` | `argument.duplicate` | The second `bits` |
  | `symbol: str with few_values{bits: "a"}` | `type.mismatch` | `"a"` |
  | `symbol: str with few_values{bits: N + 1}`, for a `const N: i64` of the struct | `argument.constant` | `N + 1` |

  1. A hint written twice rejects whatever its settings are, and by
     whichever name it is reached, its own or one through an alias.
  2. `key {...}` anywhere but first is `hint.order`, a second one too.
  3. Whether a hint takes the field's type is judged where the struct is
     declared, and never again. Where the type names a generic parameter of
     the struct, the struct's `requires` makes it known that the hint takes
     it, as a body's makes known what it applies (GEN-7c, condition 2).
     `struct Cell<V> requires V in {str, i64} { value: V with few_values }`
     is accepted, and without its `requires` it rejects at `few_values`
     (`hint.type`).
  4. A setting with no default that is not given is `argument.missing`, at the
     hint's name. One given what is neither a compile-time constant nor the
     name of a generic value parameter of the struct is `argument.constant`,
     and one whose evaluation fails is `constant.failure`.

## Agreed temporal shapes

- **TYPE-9.** Temporalization recursively maps tuples/structs to child fields,
  lists to child positions, dictionaries to keyed children, and sets to
  membership. `atomic<V>` stops expansion at a complete ordinary V. For
  non-composite S, `atomic<S>` normalizes to S before matching, recursively.
  A nullable is composite where its V is: `atomic<i64?>` normalizes to
  `i64?`, and `atomic<list<i64>?>` is kept.
  The value a connection holds is an ordinary value (TYPE-12): read
  whole or written whole in a hook, or passed to a lifted helper
  (FN-12), an `atomic<S>` at any depth of its type but inside the
  argument of a `delta` is its S, so the value of a
  `dict<str, atomic<Order>>` is a `dict<str, Order>`. A hook's result
  of that type, given by `return` or written whole to `out`, a field
  of that type in a struct the hook builds, and a local that writes
  either type each take a `dict<str, Order>`. The two types stay
  distinct as connections.
  A temporal `V?` of a composite V has V's temporal form, and may hold a
  null in place of a V: `Quote?` has the children `bid` and `ask`, each valid on
  its own, and publishes a `delta<Quote>` as a `Quote` does (TYPE-16),
  where an `atomic<Quote?>` publishes whole. A null published to it
  (TYPE-15) leaves it holding that null: no child of it is valid, and a
  set has no member. A V or a `delta<V>` published after the null is
  applied as to a V that is not valid, so a child it does not name stays
  not valid. TIME-9 gives its validity, and the read of a child of one
  that holds a null.
- **TYPE-10.** `list<T>` denotes a growing shape; fixed sizes are nonnegative
  integer constants. A generic value parameter declared with a type other
  than `i64` is no size; one declared with none is a size (GEN-13).
  `unbounded` is the size sentinel: `list<T>` and `list<T, unbounded>`
  are one type. Size participates in identity;
  a declared unsized parameter, `values: list<T>`, accepts a list of any
  size, an ordinary value or a connection, unless it is marked
  `var` (FN-15a), and so does one declared in a `?`,
  `values: list<T>?` (GEN-5d),
  as does a type parameter the call writes or its place expects
  as a `list<T>`; a type parameter an argument decided as a `list<T>`
  accepts no other size (GEN-2b). This is said of the parameter's own
  type, not of a type inside it: a `list<list<i64, 2>, 3>` is no
  `list<list<i64>>`, as a `list<Child>` is no `list<Base>` (TYPE-3).
  A size variable stands for
  a fixed size, never for `unbounded`: a sized pattern, `list<T, N>`, does not
  admit an unsized list, and the size sentinel is no argument for a size variable;
  a generic argument spelled `unbounded` is an ordinary name (LEX-10, GEN-14).
  A tuple retains positional identity and is not a fixed list alias.
- **TYPE-11.** `rolling_window<V, Max, Min>` is a rolling window of V: the
  last Max values that arrived, or, for a duration, those of an age up to Max.
  Min says how much it must hold to be `all_valid`.

  Accepted illustration, complete module:

  ```hgl
  module examples.last_prices

  fn collect(price: f64) -> rolling_window<f64, 3, 2> {
      when { return price }
  }

  fn listed(prices: rolling_window<f64, 3, 2>) -> atomic<list<f64>> {
      when all_valid(prices) { return prices }
  }

  fn last_prices(price: f64) -> atomic<list<f64>> => listed(collect(price))

  test last_prices {
      assert eval last_prices(price: [1.0, 2.0, 3.0, 4.0]) == [
          _, [1.0, 2.0], [1.0, 2.0, 3.0], [2.0, 3.0, 4.0],
      ]
  }
  ```

  The window holds at most three values and is read from two on. 4.0 drops
  1.0. [`examples.windows`](#agreed-temporal-shapes) has a window of a
  duration, and [`examples.window_sample`](#agreed-temporal-shapes) a sample
  (TYPE-11c). Conformance planned.

  1. Its maximum and minimum have one constant kind: tick count or
     duration.
  2. A size that is a generic value parameter has its declared type's kind:
     `i64` a tick count, `duration` a duration. One declared with no type
     has its kind once resolved.
  3. Omitted minimum equals maximum: `rolling_window<i64, 5>` and
     `rolling_window<i64, 5, 5>` are one type.
  4. Tick sizes are positive.
  5. Duration maximum is positive and minimum may be zero:
     `rolling_window<f64, 5m, 0s>` is admitted and `rolling_window<f64, 0s>`
     rejects.
  6. Minimum cannot exceed maximum.
  7. Size/kind are part of identity; window publications obey core's
     contract.
  8. A node publishes a V to a window, an arrival, or passes on a window it
     is given, whose arrival is published, and nothing else (TIME-7).

  TYPE-11a. **What a window holds.** A window holds the values that arrived
  at it, oldest first.

  In [`examples.windows`](#agreed-temporal-shapes), for a maximum of 3s, the
  1.0 that arrived at 0s is held at 3s, and leaves at 3s + 1us.

  1. One of a tick count holds the last Max: an arrival beyond them drops
     the oldest, and nothing else leaves it.
  2. In one of a duration, a value is held while its age is at most Max:
     one that arrived at t is held at t + Max and leaves one smallest step
     later (core's CRUN-3), whether or not a value arrives then.
  3. The window ticks for that exit: it wakes the window's readers and
     satisfies `modified` as a publication does (TIME-3).
  4. A window takes at most one value a cycle, so each value leaves in a
     cycle of its own, and an exit and an arrival in one cycle are one
     tick.
  5. When the last value leaves, the window is empty.

  TYPE-11b. **The delta of a window.** A reader following arrivals sees the
  value that arrived in the cycle as the window's delta (TYPE-16), even
  before the window is `all_valid`.

  | The window | What arrives | `delta_value` gives |
  | --- | --- | --- |
  | `rolling_window<f64?, 3>` | 1.0 | `delta<f64?>(value: 1.0)` |
  | | null | `delta<f64?>()` |
  | `rolling_window<list<i64>?, 3>` | `[1, 2]` | `delta<atomic<list<i64>?>>(value: [1, 2])` |
  | | null | `delta<atomic<list<i64>?>>()` |

  1. For a nullable V the delta is `delta<atomic<V>>`. This is the
     nullable's own delta, `delta<f64?>`, for a scalar V, and the atomic's
     optional, `delta<atomic<list<i64>?>>`, for a composite one.
  2. It holds what arrived, a null among them, so that a null that arrives
     is told from no change where the delta is a struct's field, a tuple's
     position or a dictionary's entry.
  3. A departure never contributes to the window's delta.

  TYPE-11c. **A sample.** A reader given the held state of a valid window
  samples it: it is given what the window holds, and no delta.

  In [`examples.window_sample`](#agreed-temporal-shapes), `outside` starts to
  read a window that holds `[2, 3, 4]` in the cycle 4 arrives. It ticks with a
  null for the delta, and has the delta 5 in the next.

  1. For that reader the window ticks once, counts as modified and wakes
     its active dependants (TIME-3).
  2. The sample has no delta and reports no removal.
  3. A value arriving in that cycle appears exactly once in the sample,
     even if it is the first or displaces the oldest.
  4. A whole read gives the held values when the window is `all_valid`
     (ERR-14).
  5. Readers already following the window get that arrival as their delta.
  6. This applies wherever a window is sampled, at any depth. Its parent
     counts as modified and has a delta with no update for that child
     (CTRL-2, ERR-14).

  TYPE-11d. **When a reader samples.** A reader samples a valid window when
  it is brought to one that it was not already following.

  | What brings it there | A sample | No sample |
  | --- | --- | --- |
  | A branch starts | It samples a valid outer window, including one that becomes valid in that cycle. If the branch or a mapped child returns that window, the result carries the sample (CTRL-2, CTRL-7, CTRL-13) | If the child makes a fresh window, its first publication is an arrival. A mapped result then has an update for that key |
  | A selection or designation (TIME-10) | Whenever it brings a reader to a valid window it was not already following. This includes returning to a window after another selection or an empty designation | A present key can select a window before it is valid. If the selection stays the same, the first ordinary arrival keeps its delta |
  | A `subscribe` client's key (SVC-37) | The same selection rule applies | The same |
  | A `publish` entry's join (SVC-52) | It samples valid windows on each join | |
  | A feedback (core's CSVC-5) | The first delivery of held state through it is a sample | A feedback following a window from the start delivers its first ordinary arrival as a delta |

  1. A constant key selects an entry when it appears or reappears.
  2. A constant index selects a position when a growing list brings it into
     bounds.
  3. The collection's delta can carry an arrival while the reader selecting
     the child has no window delta.

  TYPE-11e. **Reading the delta, and what left.** A window can tick with no
  delta, and in most cycles no value leaves it. The place of a read says
  what it then gets, or rejects.

  In [`examples.windows`](#agreed-temporal-shapes), `arrival` and `departure`
  each give a `result<f64, error>`. With a result of `f64` both reject.

  1. A window ticks without a delta at a sample. A window of a duration
     also ticks without a delta when a value only leaves it. One of a tick
     count ticks only at an arrival or a sample.
  2. At either tick without a delta, `delta_value` gives an `err` where its
     place takes a `result` and null where it takes a `delta<T>?` (ERR-14).
  3. A place for the delta alone rejects a duration window's delta
     (`payload.unguarded`).
  4. A place for the delta alone of a window of a tick count is admitted,
     and the read fails with `value.unset_read` at a sample (ERR-14).
  5. For a reader already following the window, `removed_value` gives `ok`
     of the value that left in the cycle. In a window of a tick count this
     is the oldest value an arrival pushes out. In one of a duration it is
     the value that leaves by age, whether or not a value arrives then.
  6. When `removed_value` reports a departure, it gives the V itself, null
     included.
  7. Where no value left, or for a reader sampling the window in that
     cycle, `removed_value` gives an `err` coded `value.unset_read`
     (ERR-14). This holds even when a value is displaced or expires in the
     sampled cycle.
  8. A read of `removed_value` whose place takes no `result` rejects for
     every window (`payload.unguarded`), since in most cycles no value
     leaves.

  TYPE-11f. **Valid, and all valid.** A window is valid once it holds a
  value, and all valid while it holds its minimum.

  In [`examples.windows`](#agreed-temporal-shapes), for a minimum of 2s, the
  window is valid from 0s and all valid from 2s, when 1.0, 2.0 and 3.0 span
  2s. At 3s + 1us the 1.0 leaves, and it is valid alone.

  1. `valid` of a window is true once it holds a value, fewer than its
     minimum included. One emptied by exits stays valid.
  2. `all_valid` is true where it holds at least its minimum (TIME-9): of a
     tick count, Min values; of a duration, values whose arrival times,
     from the oldest held to the newest, span at least Min.
  3. A minimum of `0s` is held by the first value, and an empty window is
     not all valid, whatever its minimum.
  4. A reader can first see an all valid window at an arrival or at a
     sample that holds the minimum.
  5. A window of a duration may stop being all valid at an exit.

  TYPE-11g. **The value of a window.** Read as a value, a window that is
  `all_valid` is the list of what it holds.

  In [`examples.last_prices`](#agreed-temporal-shapes), the `return prices` of
  `listed` gives a `list<f64>`.

  1. A window's value, read in a hook or given to a lifted helper (FN-12),
     is a `list<V>` of the values held, oldest first.
  2. So is that of a window inside a value so read or given, at any depth
     but inside the argument of a `delta`: a
     `dict<str, rolling_window<f64, 5>>` is read as a
     `dict<str, list<f64>>`.
  3. A window is only read so: no list is written to one (TIME-7), and
     `ref` stands on none (FN-16).
  4. A read of it before the window is `all_valid` fails with
     `value.unset_read`, or gives an `err` of an `error` with that code
     where its place takes a `result<list<V>, error>`, as a child's read
     checked when it runs does (ERR-14).
  5. When a lifted helper is given it, FN-11 says.
- **TYPE-12.** `ref` is no type. It is a mode, written before a temporal
  parameter of a node and before the node's result, and the type is the T
  that follows it (FN-16). A type holds no reference: `ref<T>` is not
  written, so a reference is no element of a collection, field of a struct,
  key, window value, atomic payload, const value, or target of another
  reference, and `list<ref<f64>>` and `ref<ref<f64>>` are syntax errors.
  `ref xs: list<f64, 3>` designates the list, and `xs[i]` is an endpoint.
  A connection of T is given to a `ref` parameter of T, which designates
  that connection's endpoint.
  An ordinary value type is written with no `rolling_window`, `atomic`, or
  `signal` at any depth: `set<list<rolling_window<f64, 5>>>` rejects. A
  dictionary's value and the argument of `delta` are any type.
  A struct is an ordinary value type by its fields, those it has from its
  parents and those of the structs its fields name included. A struct that
  inherits from an abstract one does not change what the abstract one is.
  A struct with a window in one of these fields is none, the argument of a
  `delta` apart: with `struct Recent` of the field
  `prices: rolling_window<i64, 2>`, neither `Recent` nor `Box<Recent>` is
  one. A connection of a struct whose own declaration, or a parent's,
  writes the window, in a field's type or in an argument it gives a
  parent, holds no ordinary value. Nor does one of a type with such a
  struct at any depth, `dict<str, Recent>`, but inside the argument of a
  `delta`. A place that requires its value rejects what it is given
  (`type.not_ordinary`):
  `var held = recent` in a hook, or `recent` given to a value function, a
  generic one among them. Each field is read by its own type,
  `recent.prices` as a `list<i64>`, and `return recent` to a `Recent`
  result passes it on (TIME-7). A window given as a generic argument is
  read as its list: a connection of `Box<rolling_window<i64, 2>>` as a
  `Box<list<i64>>` (TYPE-11). An `atomic` makes a struct none only as a generic argument written
  in the type itself, where the parameter it is given for stands outside
  the argument of a `delta` (GEN-1a): with `struct Box<T>` of the field
  `value: T`, `Box<atomic<list<i64>>>` is none, and with
  `struct TimedValue<T>` of the field `value: delta<T>`,
  `TimedValue<atomic<list<i64>>>` is one, whose `value` is a `list<i64>`
  (TYPE-16a). A parameter given to another struct, by a field
  `inner: TimedValue<T>` or to a parent, stands where that struct's own
  parameter stands. An `atomic` that a struct's own declaration writes, in
  a field's type or in an argument it gives a parent, leaves the struct
  one: the payload `list<Tree>` of `children: atomic<list<Tree>>` needs
  `Tree` to be one (TYPE-6, TYPE-9), and as a value that field is a
  `list<Tree>`.
  `signal` is a complete temporal input constraint with no readable payload:
  the whole type of a function's temporal parameter, or of its positional
  pack, `ticks: ...signal`. It is not a result, nested shape, field, const
  value, local's annotation, or anonymous function's parameter. A `let`
  that writes no type annotates nothing and may hold one: the endpoint
  in a hook, which `valid` and `modified` take (ERR-14), and the
  connection in a graph. A `signal`
  input may be given on as the argument of another `signal` parameter,
  directly or as the value of an `if` in composition whose branches each
  give one, or whose one branch does where it has no `else` (CTRL-3,
  CTRL-13). A branch may itself give the value of such an `if`, as with
  `else if`. A function still declares no `signal` result.
  A `signal` input takes no default but `null`, and is not marked `ref`
  (FN-16): it has no payload to designate.
  `endpoint<T>` is the endpoint of a temporal value of T, for a function
  that takes the endpoint and not its payload (TIME-9). Its source positions
  are the whole type of a fixed parameter of a native value function and
  the endpoint packs of such a function (FN-8). Each pack entry borrows a
  single endpoint. An endpoint type in a local, a result, a collection
  element or a function type rejects (`endpoint.position`).
- **TYPE-13.** Result and error envelopes are ordinary atomic values; their
  [tag/refinement rules](errors-and-diagnostics.md) govern payload access.
  Silence, invalidity, null absence, and an error outcome are distinct.
- **TYPE-16.** A temporal value publishes changes, and a hook or a
  test often needs one change in its hands: what a set gained in a
  cycle, or the one field of a struct that moved. `delta<T>` is the
  type of that change, an ordinary value.

  Accepted illustration, complete module:

  ```hgl
  module examples.deltas

  export struct TimedValue<T> {
      time: datetime
      value: delta<T>
  }

  const fn arrived(change: delta<set<str>>) -> set<str> => change.added

  const fn joined(name: str) -> delta<set<str>> => delta<set<str>>(added: {name,})

  fn arrivals(members: set<str>) -> atomic<set<str>> {
      when { return arrived(delta_value(members)) }
  }

  fn relayed(members: set<str>) -> set<str> {
      when { return delta_value(members) }
  }

  test deltas {
      let ann: set<str> = {"ann",}
      assert arrived(joined("ann")) == ann
      assert eval relayed(members: [{"ann",}, delta<set<str>>(added: {"bob",})]) == [{"ann",}, {"ann", "bob"}]
  }
  ```

  `TimedValue<f64>` has a `value: f64`, and `TimedValue<set<str>>` a
  `value: delta<set<str>>`. `delta_value(members)` is the set's delta
  for this cycle, given to `arrived` as any value is. `joined`
  constructs a delta by its properties. `relayed` publishes the delta
  it reads, as that change (TIME-7).

  1. `delta<T>` is the [ordinary value type](#terms) of what a temporal
     value of T publishes in one cycle.
  2. The tables give it for each T (TYPE-16a, TYPE-16c).
  3. `delta<T>` is written wherever an ordinary value type is: an
     annotation, a parameter or result of a value function, a field, an
     element.
  4. In a generic declaration it stays as written until T is known.
  5. A delta is a value like any other: it is bound, stored, given as an
     argument, and returned.

  | Of a delta | Rejects or fails | Detail |
  | --- | --- | --- |
  | A T whose delta is another type, or that has none | `delta.unsupported_shape` | TYPE-16a |
  | A delta that is a [type of its own](#terms) | | TYPE-16b |
  | The properties of each such delta | `member.unknown` | TYPE-16c |
  | Its constructor | `delta.argument_name`; `delta.duplicate_argument` | TYPE-16d |
  | A list's delta: its size | | TYPE-16e |
  | A list's delta: its positions | `delta.index_bounds`; `value.index_out_of_range` | TYPE-16f |
  | A published null | | TYPE-16g |
  | A [malformed](#terms) delta, and a change that is ignored | `delta.overlap` | TYPE-16h |
  | What lost its value in a struct's and a tuple's delta | `member.unknown`; `value.no_field`; `delta.index_bounds`; `value.index_out_of_range` | TYPE-16i |

  TYPE-16a. **Where the delta is another type, or none.** For most T
  the change is a value the language already has a type for, and
  `delta<T>` is that type.

  1. For most T it is another type the language has: `delta<f64>` is
     `f64`, and `delta<atomic<list<i64>>>` is `list<i64>`.
  2. `delta<tuple<>>` is `tuple<>`: it has no position that could
     change.
  3. The table gives these, and the T that have no delta.

  | T | `delta<T>` |
  | --- | --- |
  | A scalar, an enum, a `result`, an `error`, a native type, a delta that is a type of its own | T itself |
  | `V?`, V no ordinary value type, as `rolling_window<f64, 5>?` | `delta<V>`: the `?` marks an argument or a field that may be left out (TYPE-14), and is no part of what is published |
  | `atomic<V>`, V not nullable | V: an atomic publishes whole |
  | `rolling_window<V, Max, Min>` | V: the value that arrived; for a nullable V, `delta<atomic<V>>`, the [optional](#terms) of the row for `atomic<W?>` (`delta<V>` for a scalar V, by TYPE-9), so that a null that arrives is told from no change (TYPE-11) |
  | `tuple<>` | `tuple<>`: `()` is the value and its delta alike |
  | `signal` | None: `delta.unsupported_shape` |
  | `Type`, or a type that holds one | Proposed, TYPE-19: none, `delta.unsupported_shape` |

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.delta_other_types

  const fn nudged(change: delta<f64>) -> f64 => change + 1.0

  const fn whole(change: delta<atomic<list<i64>>>) -> list<i64> => change

  const fn arrival(change: delta<rolling_window<i64, 2>>) -> i64 => change

  # expect-error(shape, "delta.unsupported_shape")
  const fn ticked(change: delta<signal>) -> i64 => 1

  test delta_other_types {
      assert nudged(1.0) == 2.0
      assert whole([1, 2]) == [1, 2]
      assert arrival(3) == 3
  }
  ```

  Each parameter's type is another type: an `f64`, a `list<i64>` and an
  `i64`, and each call gives a value of it. A `signal` has no delta.

  TYPE-16b. **A delta that is a type of its own.** A collection's
  change is no collection: it says what was added and what was removed.
  Such a delta is a type the language has for that T alone.

  1. A nullable's, an `atomic<W?>`'s, a list's, a set's, a dictionary's
     and a struct's delta, and that of a tuple with a position, is a
     type of its own, which keeps T whole in its identity:
     `delta<dict<str, f64>>` and
     `delta<dict<str, i64>>` are two types, and
     `delta<atomic<list<i64>?>>` and `delta<list<i64>?>` are two.
  2. Such a delta and T are distinct, and neither converts to the
     other. Only a tuple of the type of `updated` widens to a tuple's
     delta (TYPE-16c, TYPE-16d).
  3. It is atomic: it has properties, none is assigned, and as a
     temporal value it publishes whole, so its own delta is itself.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.delta_own_types

  const fn added(change: delta<set<str>>) -> set<str> => change.added

  const fn same(change: delta<delta<set<str>>>) -> delta<set<str>> => change

  const fn held(members: set<str>) -> delta<set<str>> {
      # expect-error(type, "type.mismatch")
      return members
  }

  const fn other(change: delta<dict<str, f64>>) -> delta<dict<str, i64>> {
      # expect-error(type, "type.mismatch")
      return change
  }

  const fn assigned(change: delta<set<str>>) -> delta<set<str>> {
      var next = change
      # expect-error(name, "binding.immutable")
      next.added = {,}
      return next
  }

  test delta_own_types {
      let ann: set<str> = {"ann",}
      assert added(same(delta<set<str>>(added: {"ann",}))) == ann
  }
  ```

  `same` takes the delta of a set's delta, which is that delta. `held`
  gives a set where its delta is expected, and `other` one dictionary's
  delta where another's is: each is a value of another type
  (`type.mismatch`, EXPR-5). `assigned` assigns a property
  (`binding.immutable`, EXPR-3).

  TYPE-16c. **The properties of each.** A delta that is a type of its own is
  read by its properties. The table gives them for each T, and items 4 to 8
  say which children a parent's delta has in it.

  | T | `delta<T>` |
  | --- | --- |
  | `V?`, V an ordinary value type | A type of its own, an optional, with the property `value`, a `delta<V>?`: null for a published null (TYPE-15) |
  | `atomic<W?>`, W an ordinary value type | A type of its own, an optional, with the property `value`, a `W?`: the whole value published, null for a published null |
  | `list<V>`, `list<V, N>` | A type of its own, with the properties `updated`, a `dict<i64, delta<V>>` of each position that has an update, with its delta, `removed`, a `set<i64>` of the positions that lost their value, and `size_modified`, an `i64?`: the new size where the size changed, else null, and as written a negative count to reduce it by |
  | `set<K>` | A type of its own, with the properties `added` and `removed`, each a `set<K>` |
  | `dict<K, V>` | A type of its own, with the properties `updated`, a `dict<K, delta<V>>` of each key whose entry has an update, with its delta, and `removed`, a `set<K>` |
  | A struct | A type of its own, with a property for each field `name: F`, of the same name and of type `delta<F>?`: null where the field has no update, and the property `removed`, a `set<str>` of the names of the fields that lost their value (TYPE-16i) |
  | `tuple<A, B>` | A type of its own, with the properties `updated`, a `tuple<delta<A>?, delta<B>?>` of each position's delta, null where the position has no update, and `removed`, a `set<i64>` of the positions that lost their value (TYPE-16i) |

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.delta_properties

  struct Quote {
      bid: f64
      ask: f64
  }

  const fn changed(change: delta<list<i64>>) -> dict<i64, i64> {
      # expect-error(name, "member.unknown")
      return change.modified
  }

  test delta_properties {
      let listed = delta<list<i64>>(updated: {0: 4}, removed: {1,})
      let gone: set<i64> = {1,}
      assert listed.updated == {0: 4}
      assert listed.removed == gone
      assert listed.size_modified == null
      let keyed = delta<dict<str, i64>>(updated: {"a": 10}, removed: {"b",})
      assert keyed.updated == {"a": 10}
      let quoted = delta<Quote>(bid: 1.0)
      assert quoted.bid == 1.0
      assert quoted.ask == null
      assert delta<i64?>(value: 7).value == 7
      assert delta<atomic<list<i64>?>>(value: [1, 2]).value == [1, 2]
  }
  ```

  `listed` changes position 0 and removes position 1; its size did not
  move. `quoted` changes `bid` alone. `changed` reads `modified`, no
  property of a list's delta.

  1. A scalar W's `atomic<W?>` takes the row for `V?` (TYPE-9): its
     `value` is a `delta<W>?`, a `W?` too, as `delta<W>` is W.
  2. A list's, a dictionary's and a tuple's delta name their changes
     `updated`, and not `modified`, which is the endpoint operation.
  3. A read of a name that is no property rejects (`member.unknown`,
     EXPR-7), and no candidate of `getattr_` gives such a delta another
     member (GEN-19c).
  4. A parent's delta has an update for a child, the child's own delta, only
     where the child ends valid and has a delta in the cycle.
  5. That delta must name a change, or the child must have become valid
     (TIME-7, core's END-5).
     - An equal value published again is a change here (TIME-1).
     - As a branch starts, CTRL-2 counts from an endpoint that holds nothing,
       and where a reader moves to another endpoint, CTRL-13 counts from what
       it held before.
  6. A list or dictionary omits from `updated` a child with no update. A
     struct or tuple gives null in its place.
  7. The parent can tick all the same.
     - A sample of a valid window ticks with no delta, whether or not a value
       arrives in that cycle. The same holds when a value leaves a window and
       none arrives (TYPE-11, CTRL-2).
     - So the parent has no update for that window, even where its first value
       arrives in the cycle of the sample.
     - The window stays valid even where the last value left.
  8. Let a list hold structs, `Box`, each with a window as its one field.
     - Where an already valid box holds only that window and only a departure
       occurs, the box ticks with a delta that names no change. The list ticks
       and omits the box from `updated`.
     - Where the box becomes valid, the list includes its delta even if it
       names no change, as in a branch's first sample.
     - This holds at every depth.

  Accepted illustration, complete module, a window that ticks with no
  delta in a struct (TYPE-11, TYPE-16c):

  ```hgl
  module examples.window_field_delta

  struct Box {
      readings: rolling_window<i64, 3us, 0s>
  }

  fn box(x: i64) -> Box {
      when { return delta<Box>(readings: x) }
  }

  fn observe(b: Box) -> tuple<i64?, bool, bool> {
      when modified(b) {
          return (delta_value(b).readings, valid(b.readings), all_valid(b.readings))
      }
  }

  fn changes(x: i64) -> tuple<i64?, bool, bool> => observe(box(x))

  fn boxes(x: i64) -> list<Box> {
      when { return delta<list<Box>>(updated: {0: delta<Box>(readings: x)}) }
  }

  fn no_update(bs: list<Box>) -> tuple<bool, bool> {
      when modified(bs) { return (delta_value(bs).updated == {:}, valid(bs[0])) }
  }

  fn list_changes(x: i64) -> tuple<bool, bool> => no_update(boxes(x))

  fn sampled_box(open: bool, x: i64) -> tuple<i64?, bool, bool> {
      let b = box(x)
      if open { observe(b) }
  }

  fn empty_update(bs: list<Box>) -> bool {
      when modified(bs) { return delta_value(bs).updated == {0: delta<Box>()} }
  }

  fn sampled_list(open: bool, x: i64) -> bool {
      let bs = boxes(x)
      if open { empty_update(bs) }
  }

  fn start_sample(x: i64, go: bool) -> bool {
      let bs = boxes(x)
      if go { empty_update(bs) } else { false }
  }

  test window_field_delta {
      assert eval changes(x: [1, 2]) == [
          (1, true, true), (2, true, true), _, _,
          (null, true, true), (null, true, false),
      ]
      assert eval list_changes(x: [1, 2]) == [
          (false, true), (false, true), _, _, (true, true), (true, true),
      ]
  }

  test window_first_sample {
      assert eval sampled_box(open: [true], x: [1]) == [
          (null, true, true), _, _, _, (null, true, false),
      ]
      assert eval sampled_list(open: [true], x: [1]) == [true, _, _, _, false]
  }

  test first_sample {
      assert eval start_sample(x: [1, 2], go: [false, _, true, false]) == [
          false, _, true, false,
      ]
  }
  ```

  At 4us and 5us the struct ticks as 1 and 2 leave its window.
  Both times the slot for `readings` is null. The window stays valid.
  When 2 leaves it is empty and no longer `all_valid`. The list ticks
  in the same cycles. At 4us and 5us its box has the delta
  `delta<Box>()`, which names no change, and so the list's `updated`
  has no entry.

  In `window_first_sample` the branch starts as 1 arrives, the window's
  first value. The branch samples the window, which has no delta, so the
  slot for `readings` is null though the window became valid. The box
  became valid too and has a delta, `delta<Box>()`, so the list's
  `updated` has it. At 4us the box is already valid, and there is no
  entry.

  In `first_sample` the branch starts at 2us. The window holds 1 and 2,
  and no value arrives. The list's `updated` has the box here too, with
  the delta `delta<Box>()`. Conformance planned.

  TYPE-16d. **Constructing a delta.** A delta that is a type of its own
  is made by naming its properties. One that is another type is
  written as that type's values are, and has no constructor.

  1. One that is a type of its own is constructed by its properties, by
     name: `delta<set<i64>>(added: {1, 2}, removed: {3,})`,
     `delta<list<i64>>(updated: {0: 4}, removed: {1,})`,
     `delta<dict<i64, i64>>(updated: {7: 10}, removed: {9,})`,
     `delta<Quote>(bid: 1.0)`, `delta<Quote>(bid: 1.0, removed: {"ask",})`,
     `delta<tuple<f64, i64>>(updated: (1.0, null), removed: {1,})`,
     `delta<i64?>(value: 7)`,
     `delta<atomic<list<i64>?>>(value: [1, 2])`.
  2. An argument that names no property of the delta rejects
     (`delta.argument_name`), and one given twice rejects
     (`delta.duplicate_argument`).
  3. A property left out is empty, or null for a struct's field, a
     nullable's or an atomic's `value`, and a list's `size_modified`. A
     tuple's `updated` left out is null at each position.
  4. A delta that is another type the language has (a scalar's, that
     of `tuple<>`, a window's of a non-nullable V, or the delta of an
     `atomic<V>` with a non-nullable V, which is V) has no constructor:
     `delta<T>(...)` for such a T rejects (`delta.argument_name`), where
     it names a property and in the empty form alike, and the value is
     written as its type writes it, `3` or a tuple.
  5. The delta of a window of a nullable V is written as TYPE-11 gives
     it: `delta<f64?>(value: 3.0)` for a scalar V, and
     `delta<atomic<list<i64>?>>(value: [1, 2])` for a composite one.
  6. Where the delta of a tuple with positions is expected, a tuple
     written out takes the type of the delta's `updated` (TYPE-16c).
     For `delta<tuple<A, B>>` each entry is taken as its position's
     type in `tuple<delta<A>?, delta<B>?>` (EXPR-5, EXPR-8). A held
     tuple must already have that type. In either case the tuple
     widens to the delta with that `updated` and nothing removed
     (GEN-5d). For a tuple publication, a `return`, `out = value`,
     `yield` or trace cell (TST-5) first expects the complete tuple
     (TIME-7). Only where the value does not fit that type does the
     place expect the delta, as for `(1.0, null)` given to a
     `tuple<f64, i64>` result.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.delta_constructors

  struct Quote {
      bid: f64
      ask: f64
  }

  const fn unknown() -> delta<list<i64>> {
      # expect-error(name, "delta.argument_name")
      return delta<list<i64>>(modified: [0: 4])
  }

  const fn twice() -> delta<set<str>> {
      # expect-error(name, "delta.duplicate_argument")
      return delta<set<str>>(added: {"a",}, added: {"b",})
  }

  const fn scalar() -> delta<i64> {
      # expect-error(name, "delta.argument_name")
      return delta<i64>(added: 3)
  }

  const fn whole() -> delta<atomic<tuple<i64, str>>> {
      # expect-error(name, "delta.argument_name")
      return delta<atomic<tuple<i64, str>>>(value: (1, "a"))
  }

  const fn window() -> delta<rolling_window<i64, 2>> {
      # expect-error(name, "delta.argument_name")
      return delta<rolling_window<i64, 2>>()
  }

  const fn written() -> delta<rolling_window<i64, 2>> => 3

  const fn arrived() -> delta<rolling_window<f64?, 2>> => delta<f64?>(value: 3.0)

  test delta_constructors {
      let none: set<i64> = {,}
      assert delta<set<i64>>(added: {1, 2}).removed == none
      assert delta<list<i64>>(removed: {1,}).size_modified == null
      assert delta<Quote>(bid: 1.0).ask == null
      assert delta<i64?>().value == null
      assert written() == 3
      assert arrived().value == 3.0
  }
  ```

  `unknown` names `modified`, no property of a list's delta, and `twice`
  gives `added` twice. The other three rejections are the constructor
  form of a delta that is no type of its own: an `i64`, a `tuple<i64, str>` and a window's `i64`,
  written `3` or `(1, "a")`. Deliberate rejection, bounded fragment:
  `delta<rolling_window<i64, 2>>(gone: 3)` rejects alike.

  TYPE-16e. **A list's delta: its size.** A list's delta says which
  positions have an update, which lost their value, and whether the
  list grew or shrank.

  1. A list's delta, for `list<V>` and `list<V, N>` alike, has
     `updated` for each position that has an update (TYPE-16c), `removed`
     for the positions that lost their value, and `size_modified` for the
     new size where it changed. So a fixed list can say a position became
     invalid, and a reader can tell a change of size from the loss of a
     position's value alone.
  2. For `list<V, N>`, a `size_modified` that would change N rejects
     where the argument is a compile-time constant (GEN-8c). Otherwise such a
     change fails the write that publishes the delta, even with no
     positions named. Where both checks fail in the same phase,
     report the position error (TYPE-16f) alone.
     For `list<V>`, a smaller size alone shrinks the list.
  3. A negative `size_modified` written reduces the list by that count:
     `size_modified: -1` drops its last position, and a count more than
     the list holds leaves it empty. Item 2 applies to the resulting size.
  4. An `updated` entry written at the position after a `list<V>`'s
     last, with no `size_modified`, extends the list to hold it.
  5. One written further past it extends the list as well, and the
     positions between hold no value and are not valid (TIME-9, TIME-1):
     `updated: {3: 5}` on `[1, 2]` gives four positions, the third not
     valid.
  6. The delta read gives the new size where it moves, never a negative
     one, and on a shrink names the tail positions it drops in
     `removed`.

  Accepted illustration, complete module:

  ```hgl
  module examples.delta_list_size

  fn held(values: list<i64>) -> list<i64> => values

  fn resized(values: list<i64>) -> i64? {
      when modified(values) { return delta_value(values).size_modified }
  }

  test delta_list_size {
      assert eval held(values: [[1, 2], delta<list<i64>>(updated: {2: 5})]) == [[1, 2], [1, 2, 5]]
      assert eval held(values: [[1, 2, 3], delta<list<i64>>(size_modified: 1)]) == [[1, 2, 3], [1]]
      assert eval held(values: [[1, 2, 3], delta<list<i64>>(size_modified: -1)]) == [[1, 2, 3], [1, 2]]
      assert eval held(values: [[1, 2], delta<list<i64>>(size_modified: -5)]) == [[1, 2], []]
      assert eval resized(values: [[1, 2, 3], delta<list<i64>>(updated: {0: 9}), delta<list<i64>>(size_modified: -1)]) == [3, null, 2]
  }
  ```

  The four evals of `held` extend the list by one, shrink it to one
  position, drop its last and empty it. `resized` reads each cycle's
  delta: a size of 3 as the list arrives, null where one position
  changes, and 2, not -1, where the last is dropped.

  Deliberate execution failure (item 2), bounded declarations.
  The input 1 fails at publication in the first evaluation. Writing
  `size_modified: 1` instead rejects at type checking. ERR-18 proposes
  the size codes. With `updated: {1: 7}` added to the same delta,
  input 1 fails at publication with `value.index_out_of_range`
  (TYPE-16f, items 3 and 7). Conformance planned.

  ```hgl
  fn resize(n: i64) -> list<i64, 2> {
      when { return delta<list<i64, 2>>(size_modified: n) }
  }
  test fixed_size { eval resize([1]) }
  ```

  TYPE-16f. **A list's delta: its positions.** Positions count from
  the start. One is outside the list below zero, past a fixed list's
  bounds, or in `updated` at or past a size the delta gives. Where the
  compiler sees that, the delta rejects; otherwise the write that
  publishes it fails.

  1. A position is [constant](#terms) where what is written for the
     property in the delta's constructor gives it as a compile-time
     constant (GEN-8, UNIT-13), whose value the compiler sees,
     `updated: {0: 5}`. Any other is made as the program runs,
     `updated: {slot: reading}`.
  2. A `list<V, N>` keeps its bounds: a constant entry past them rejects
     (`delta.index_bounds`), and one in a delta made as the program runs
     fails the write that publishes it, as an index outside a list does
     (EXPR-3).
  3. That write, and each other write this rule fails for a position,
     has that index's code, `value.index_out_of_range`.
  4. A delta's positions are absolute: one below zero, in `updated` or
     `removed`, counts from no end and is outside the list, a constant
     one rejecting (`delta.index_bounds`) and one made as the program
     runs failing the write.
  5. It is a position no list can hold, so in `removed` it is not
     ignored as one that holds no value is (TYPE-16h).
  6. Counting from the end is an index's alone, `xs[-1]` read or
     assigned and the call of `getitem_` or `setitem_` each binds
     (EXPR-3, EXPR-7), and a slice's ends (EXPR-35).
  7. An `updated` entry at or past the size that a `size_modified`
     written in the same delta gives contradicts it: where the compiler
     sees both, a constant delta whose size is no reduction, it rejects
     (`delta.index_bounds`), and elsewhere the write that publishes it
     fails.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.delta_list_positions

  const fn past() -> delta<list<i64, 2>> {
      # expect-error(type, "delta.index_bounds")
      return delta<list<i64, 2>>(updated: {2: 5})
  }

  const fn below() -> delta<list<i64>> {
      # expect-error(type, "delta.index_bounds")
      return delta<list<i64>>(removed: {-1,})
  }

  fn placed(slot: i64, reading: i64) -> list<i64, 2> {
      when modified(reading) { return delta<list<i64, 2>>(updated: {slot: reading}) }
  }

  test delta_list_positions {
      assert eval placed(slot: [1], reading: [5]) == [delta<list<i64, 2>>(updated: {1: 5})]
      assert raises("value.index_out_of_range") {
          let got = eval placed(slot: [2], reading: [5])
      }
      assert raises("value.index_out_of_range") {
          let got = eval placed(slot: [-1], reading: [5])
      }
  }
  ```

  `past` and `below` reject. In `placed`, made as the program runs, 1
  is written, and 2 and -1 fail the write.

  TYPE-16g. **A published null.** In a delta's place, null means that
  there is no delta there. So a nullable's delta has to say apart a null
  that was published: it is its empty form.

  1. A nullable's delta is an optional, and so is that of an
     `atomic<W?>`: it holds what was published, a null among them, so
     that null in a delta's place always means that there is no
     delta there, and a published null is its empty form,
     `delta<i64?>()` or `delta<atomic<list<i64>?>>()`.
  2. In a delta written, null in a position of a tuple's `updated`
     or in a struct's field leaves the child alone unless `removed`
     names it (TYPE-16i). `delta<i64?>()` sets it to null, as
     `delta<atomic<list<i64>?>>()` does. In a delta read, a null slot
     means the child has no update (TYPE-16c). The parent delta
     names a child that lost validity in `removed` (TYPE-16i).
  3. A `delta<V>` is a value where a `delta<V?>` is expected, as a T is
     where a `T?` is (TYPE-14).
  4. The atomic's twin is a `delta<atomic<W>>`, which is W, where a
     `delta<atomic<W?>>` is expected: `lines: [1, 2]` is
     `delta<atomic<list<i64>?>>(value: [1, 2])`, and a list's or a
     dictionary's `updated` entry takes it bare, the list's
     `{0: [1, 2]}`, where null is no value of the delta as `{0: null}`
     is none of a `delta<i64?>`.
  5. An atomic's delta is the same type wherever it stands, a
     `delta_value` read of the atomic alone included.

  Accepted illustration and deliberate rejection, complete module:

  ```hgl
  module examples.delta_published_null

  struct Row {
      count: i64?
      label: str
  }

  struct Page {
      lines: atomic<list<i64>?>
      title: str
  }

  const fn cleared() -> delta<f64?> => delta<f64?>()

  const fn counted() -> delta<i64?> => 7

  const fn lines() -> delta<Page> => delta<Page>(lines: [1, 2])

  const fn unset() -> delta<list<i64?>> {
      # expect-error(type, "type.mismatch")
      return delta<list<i64?>>(updated: {0: null})
  }

  fn rows(row: Row) -> Row => row

  test delta_published_null {
      assert cleared().value == null
      assert counted().value == 7
      assert lines().lines == delta<atomic<list<i64>?>>(value: [1, 2])
      assert eval rows(row: [Row(count: 1, label: "a"), delta<Row>(label: "b"), delta<Row>(count: delta<i64?>())]) == [Row(count: 1, label: "a"), Row(count: 1, label: "b"), Row(count: null, label: "b")]
  }
  ```

  `cleared` is the delta of an `f64?` that published a null. `counted`
  gives a `delta<i64>`, an `i64`, where a `delta<i64?>` is expected. In
  `rows`, `delta<Row>(label: "b")` leaves `count` as it was, and
  `delta<Row>(count: delta<i64?>())` sets it to null. For `Page`,
  `delta<Page>()` leaves `lines` as it was,
  `delta<Page>(lines: delta<atomic<list<i64>?>>())` publishes a null,
  and `delta<Page>(lines: [1, 2])` publishes `[1, 2]`; a list of them
  publishes a null at a position,
  `delta<list<atomic<list<i64>?>>>(updated: {0: delta<atomic<list<i64>?>>()})`.
  `unset` rejects (`type.mismatch`, EXPR-5).

  For a `str` field, `delta<str>` resolves to `str` (TYPE-16a), so its
  change slot has type `str?`. For a `str?` field, the slot has type
  `delta<str?>?` (TYPE-16c). Outer `null` means no change, a present
  `delta<str?>()` publishes null, and `delta<str?>(value: "a")`
  publishes `"a"`. The nullable delta's `value` property has type
  `delta<V>?`, here `str?`. In a composite `delta<atomic<W?>>` that
  property holds the whole `W?` (TYPE-16c).

  TYPE-16h. **A malformed delta, and a change that is ignored.** A
  delta cannot both change and remove one thing. One that removes what
  is not there is no error: that removal does nothing.

  1. A delta that names one member, key, position or field both as
     added or updated and as removed is malformed. So is a struct's that
     gives a field a delta and names it in `removed`, and a tuple's
     whose `updated` gives a position one that `removed` names.
  2. The compiler rejects an overlap (`delta.overlap`) where
     [constant](#terms) entries name the same member, key or list
     position both ways. For a struct or tuple it rejects only where a
     constant entry in `removed` names a field or position and the
     compiler can tell that the field's property or the position in
     `updated` cannot be null (TYPE-16g).
  3. A run makes no overlap check. What it does with a malformed delta
     is undefined.
  4. Two keys, or two members, that a delta names are one where its
     collection takes them as one, and not by their sameness as
     constants (UNIT-13).
  5. A `removed` that names a key a dictionary does not hold is ignored,
     and is no failure, as one that names a member a set does not hold
     is.
  6. So is one that names a position of a list that holds no value,
     never set or already removed, and one that names a field of a
     struct or a position of a tuple that is not valid.
  7. Published, a delta that names no change, `delta<set<i64>>()` or one
     whose every entry is so ignored, ticks only where it makes the
     value valid (TIME-7).

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.delta_malformed

  const fn both() -> delta<set<str>> {
      # expect-error(type, "delta.overlap")
      return delta<set<str>>(added: {"a",}, removed: {"a",})
  }

  const fn position() -> delta<list<i64>> {
      # expect-error(type, "delta.overlap")
      return delta<list<i64>>(updated: {0: 5}, removed: {0,})
  }

  fn members(names: set<str>) -> set<str> => names

  fn held(values: list<i64>) -> list<i64> => values

  test delta_malformed {
      assert eval members(names: [{"a",}, delta<set<str>>(removed: {"z",})]) == [{"a",}, _]
      assert eval members(names: [delta<set<str>>(), delta<set<str>>()]) == [{,}, _]
      assert eval held(values: [[1, 2], delta<list<i64>>(removed: {1,}), delta<list<i64>>(removed: {1,})]) == [[1, 2], delta<list<i64>>(removed: {1,}), _]
  }
  ```

  `both` and `position` name one member and one position both ways.
  Removing `"z"`, which the set does not hold, is no tick: `_`. The
  first `delta<set<str>>()` makes the set valid and empty, and ticks;
  the second does not. Removing position 1 a second time is ignored.

  TYPE-16i. **What lost its value in a struct's and a tuple's delta.** A
  field can lose its value while another field keeps its own, and a
  reader that keeps a copy from deltas has to be told. A struct's and a
  tuple's delta name what lost its value in `removed`, as a list's does.

  1. A struct's `removed` holds the name of each field, and a tuple's
     the position of each, that was valid before the cycle and is not
     valid after it.
  2. It is named whatever unset it: `invalidate(out.b)` in a hook
     (TIME-7, core's END-11), a delta written with it in `removed`,
     the connection given for the field or the position becoming not
     valid (TYPE-5, EXPR-8), or the reader moving to another endpoint
     that holds no value there (CTRL-13, TIME-10).
  3. A delta that removes a valid field or position and leaves another
     valid ticks. One that leaves none valid makes the struct or the
     tuple not valid, and is no tick (TIME-7).
  4. A name in a struct's `removed` that is no field of the struct is
     not ignored (TYPE-16h): a [constant](#terms) one rejects
     (`member.unknown`), and one made as the program runs fails the
     write that publishes the delta (`value.no_field`).
  5. A position in a tuple's `removed` is taken as one of a fixed
     list's is (TYPE-16f): a constant one below zero or at or past the
     tuple's size rejects (`delta.index_bounds`), and one made as the
     program runs fails the write (`value.index_out_of_range`).
  6. A tuple's delta is read by its properties, and has no position of
     its own: `change.updated[0]` is the first position's delta.
  7. A struct with a field of its own named `removed` keeps that name
     for the field, in its delta's constructor and in a read. What such
     a delta removed is neither written nor read by name.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.delta_struct_removed

  struct Pair {
      a: i64
      b: i64
  }

  const fn lost(change: delta<Pair>) -> set<str> => change.removed

  const fn remove_b(change: i64?) -> delta<Pair> =>
      delta<Pair>(b: change, removed: {"b",})

  const fn both() -> delta<Pair> {
      # expect-error(type, "delta.overlap")
      return delta<Pair>(b: 2, removed: {"b",})
  }

  const fn stranger() -> delta<Pair> {
      # expect-error(name, "member.unknown")
      return delta<Pair>(removed: {"c",})
  }

  fn src(tick: i64) -> Pair {
      inject out
      when {
          if tick == 1 {
              out = Pair(a: 9, b: 9)
          } else {
              out.a = 1
              invalidate(out.b)
          }
      }
  }

  fn b_valid(pair: Pair) -> bool {
      when modified(pair) { return valid(pair.b) }
  }

  fn b_trace(tick: i64) -> bool => b_valid(src(tick))

  fn dropped(name: str) -> Pair {
      when modified(name) { return delta<Pair>(removed: {name,}) }
  }

  test delta_struct_removed {
      let gone: set<str> = {"b",}
      assert lost(remove_b(null)) == gone
      assert lost(delta<Pair>(a: 1, removed: {"b",})) == gone
      assert delta<Pair>(a: 1, removed: {"b",}).b == null
      assert eval src(tick: [1, 2]) == [Pair(a: 9, b: 9), delta<Pair>(a: 1, removed: {"b",})]
      assert eval b_trace(tick: [1, 2]) == [true, false]
      assert raises("value.no_field") {
          let got = eval dropped(name: ["c"])
      }
  }
  ```

  In cycle 2 `src` sets `a` and unsets `b`, and the cycle's delta names
  both: `a` is 1, and `b` lost its value. `b_valid` reads `b` as not
  valid from then. `remove_b` is accepted because `change` may be null.
  With null it only removes `b`. A non-null argument makes the delta
  malformed (TYPE-16h). `both` gives `b` a value and removes it, and
  `stranger` removes `c`, no field of `Pair`. `dropped` makes its delta
  as the program runs, and its write fails for `"c"`.

  Accepted illustration and deliberate rejections, complete module:

  ```hgl
  module examples.delta_tuple_removed

  const fn lost(change: delta<tuple<f64, i64>>) -> set<i64> => change.removed

  const fn first(change: delta<tuple<f64, i64>>) -> f64? => change.updated[0]

  const fn complete(pair: tuple<f64, i64>) -> delta<tuple<f64, i64>> {
      # expect-error(type, "type.mismatch")
      return pair
  }

  const fn both() -> delta<tuple<f64, i64>> {
      # expect-error(type, "delta.overlap")
      return delta<tuple<f64, i64>>(updated: (1.0, 2), removed: {1,})
  }

  const fn outside() -> delta<tuple<f64, i64>> {
      # expect-error(type, "delta.index_bounds")
      return delta<tuple<f64, i64>>(removed: {2,})
  }

  fn src(tick: i64) -> tuple<f64, i64> {
      inject out
      when {
          if tick == 1 {
              out = (9.0, 9)
          } else {
              out[0] = 1.0
              invalidate(out[1])
          }
      }
  }

  fn second_valid(pair: tuple<f64, i64>) -> bool {
      when modified(pair) { return valid(pair[1]) }
  }

  fn second_trace(tick: i64) -> bool => second_valid(src(tick))

  fn partial(tick: i64) -> tuple<f64, i64> {
      inject out
      when {
          let half: tuple<f64?, i64?> = (1.0, null)
          if tick == 1 { out = (9.0, 9) } else { out = half }
      }
  }

  fn dropped(slot: i64) -> tuple<f64, i64> {
      when modified(slot) { return delta<tuple<f64, i64>>(removed: {slot,}) }
  }

  test delta_tuple_removed {
      let gone: set<i64> = {1,}
      let none: set<i64> = {,}
      assert lost(delta<tuple<f64, i64>>(updated: (1.0, null), removed: {1,})) == gone
      assert lost((1.0, null)) == none
      assert lost((1.0, 2)) == none
      assert first((1.0, null)) == 1.0
      assert eval src(tick: [1, 2]) == [(9.0, 9), delta<tuple<f64, i64>>(updated: (1.0, null), removed: {1,})]
      assert eval second_trace(tick: [1, 2]) == [true, false]
      assert eval partial(tick: [1, 2]) == [(9.0, 9), (1.0, null)]
      assert raises("value.index_out_of_range") {
          let got = eval dropped(slot: [2])
      }
  }
  ```

  In `lost`, both `(1.0, null)` and `(1.0, 2)` take the type of
  `updated`, `tuple<f64?, i64?>`, with nothing removed. `complete`
  rejects because `pair` already has type `tuple<f64, i64>` (TYPE-16d).
  In cycle 2 `src` sets position 0 and unsets position 1, and its delta names
  both. `second_valid` reads position 1 as not valid from then. In
  cycle 2 `partial` gives `out`, which expects a `tuple<f64, i64>`, a
  held `tuple<f64?, i64?>`: it is no such tuple, and is taken as the
  delta (TIME-7), so position 0 is set and position 1 keeps its 9. The
  expectation's `(1.0, null)` is that delta too. `both`
  gives position 1 a value and removes it, and `outside` removes
  position 2 of a tuple of two, as `dropped` does as the program runs.

Accepted illustration, complete module:

```hgl
module examples.types

struct Quote {
    bid: f64
    ask: f64
}

fn quote(bid: f64, ask: f64) -> Quote {
    when { return Quote(bid: bid, ask: ask) }
}
```

The result is a structural temporal Quote. `atomic<Quote>` instead denotes
whole snapshots. Deliberate rejection: a concrete struct used as a parent.
Conformance is planned.

Accepted illustration and deliberate rejection, complete module, lists of
a fixed size given to parameters that declare none (TYPE-10, GEN-5d):

```hgl
module examples.given_list_sizes

const fn first(xs: list<f64>) -> f64 => xs[0]

fn first_seen(xs: list<f64>) -> f64 {
    when valid(xs[0]) { return xs[0] }
}

fn lifted(pair: list<f64, 2>) -> f64 => first(pair)

fn observed(pair: list<f64, 2>) -> f64 => first_seen(pair)

const fn corner(rows: list<list<i64>>) -> i64 => rows[0][0]

const fn sized_corner<const N: i64>(rows: list<list<i64, N>>) -> i64 => rows[0][0]

const fn outer_size(rows: list<list<i64, 2>, 3>) -> i64 => sized_corner(rows)

const fn both_sizes(rows: list<list<i64, 2>, 3>) -> i64 {
    # expect-error(type, "type.mismatch")
    return corner(rows)
}

test given_list_sizes {
    assert eval lifted(pair: [
        delta<list<f64, 2>>(updated: {0: 1.0}),
        delta<list<f64, 2>>(updated: {1: 2.0}),
    ]) == [_, 1.0]
    assert eval observed(pair: [
        delta<list<f64, 2>>(updated: {0: 1.0}),
        delta<list<f64, 2>>(updated: {1: 2.0}),
    ]) == [1.0, 1.0]
    assert outer_size([[1, 2], [3, 4], [5, 6]]) == 1
}
```

`first` is lifted, and waits until both positions of `pair` have a value.
`first_seen` is a node: it reads the `list<f64>` it declares, and runs
when the first position has its value, and again when the second gets one.
`corner` takes a list of any number of rows, each a `list<i64>`, which a
row of `rows` is not; `sized_corner` takes rows of any one fixed size.
Conformance planned.

Accepted illustration, complete module, a window of a duration (TYPE-11):

```hgl
module examples.windows

fn collect(price: f64) -> rolling_window<f64, 3s, 2s> {
    when { return price }
}

fn readiness(prices: rolling_window<f64, 3s, 2s>) -> list<bool, 2> {
    when valid([]) { return [valid(prices), all_valid(prices)] }
}

fn observed(price: f64) -> list<bool, 2> => readiness(collect(price))

fn arrival(prices: rolling_window<f64, 3s, 2s>) -> result<f64, error> {
    when modified(prices) { return delta_value(prices) }
}

fn departure(prices: rolling_window<f64, 3s, 2s>) -> result<f64, error> {
    when modified(prices) { return removed_value(prices) }
}
```

`price` publishes 1.0 at 0s, 2.0 at 1s, 3.0 at 2s, 4.0 at 4s and 5.0 at 9s.
The window ticks at each arrival, and at each exit, one smallest step
(1us) after a value's age is 3s; `readiness` is woken at each:

| Evaluation | Arrives | Leaves | Held | `observed` publishes |
| --- | --- | --- | --- | --- |
| 0s | 1.0 | | 1.0 | `[true, false]` |
| 1s | 2.0 | | 1.0, 2.0 | `[true, false]`: the two span 1s |
| 2s | 3.0 | | 1.0, 2.0, 3.0 | `[true, true]`: they span 2s |
| 3s + 1us | | 1.0 | 2.0, 3.0 | `[true, false]`: the two span 1s |
| 4s | 4.0 | | 2.0, 3.0, 4.0 | `[true, true]`: 2.0, of age 3s, is held |
| 4s + 1us | | 2.0 | 3.0, 4.0 | `[true, true]` |
| 5s + 1us | | 3.0 | 4.0 | `[true, false]` |
| 7s + 1us | | 4.0 | | `[true, false]`: empty, and valid |
| 9s | 5.0 | | 5.0 | `[true, false]` |
| 12s + 1us | | 5.0 | | `[true, false]`, as at 7s + 1us |

At 3s the window holds 1.0, of age 3s, and nothing ticks. Given the
window, `arrival` publishes at each tick `ok` of the value in the Arrives
column, where the window is not all valid as where it is, and an `err`
coded `value.unset_read` where that column is empty, as at 3s + 1us;
`departure` publishes `ok` of the value in the Leaves column, and that
`err` where it is empty. With `rolling_window<f64, 3, 2>` in place of the
duration, the window is all valid from 1s, ticks only at an arrival, and
the arrival of 4.0 drops 1.0: there the delta is 4.0 and `removed_value`
1.0. A handler that reads the value of `prices` where it is not all valid,
at 0s, 1s, 3s + 1us, and from 5s + 1us, fails; one whose result is a
`result<list<f64>, error>`, `when { return prices }`, publishes there an
`err` coded `value.unset_read` instead, and does not fail. Deliberate
rejections: in `arrival`, a result of `f64` in place of the `result`, a
plain read of the delta of a window of a duration, and the same in
`departure`, a plain read of `removed_value` (TYPE-11,
`payload.unguarded`). With the window of ticks the first is admitted,
and the second rejects still. Conformance is planned.

Accepted illustration, complete module (TYPE-11, CTRL-13). A reader
outside a branch observes the selected window.

```hgl
module examples.window_sample

fn selected(open: bool, w: rolling_window<i64, 3>) -> rolling_window<i64, 3> {
    if open { w }
}

fn change(w: rolling_window<i64, 3>) -> i64? {
    when modified(w) { return delta_value(w) }
}

fn outside(open: bool, w: rolling_window<i64, 3>) -> i64? => change(selected(open, w))
```

For `open: [false, _, _, true, _]` and `w: [1, 2, 3, 4, 5]`, `outside`
gives `[_, _, _, null, 5]`. The fourth cycle wakes `change`. It can
read `[2, 3, 4]` as the value, and its delta read gives null. A
`removed_value` read of the selected window gives an `err` coded
`value.unset_read` then and `ok(2)` next. A reader following `w`
from the start gets `ok(1)` and `ok(2)` in those cycles. With
`w: [1, 2, 3, _, 4]` the sample holds `[1, 2, 3]` and `outside` gives
`[_, _, _, null, 4]`. With `w: [_, _, _, 4, 5]`, the first value
arrives at selection. The sample holds just 4. It is valid, below
its minimum, and `outside` gives `[_, _, _, null, 5]`.

Accepted observations (CTRL-2, CTRL-7). A fresh window made in a
child receives 4 and then 5. A reader following that window from
the start gets deltas 4 and 5. If the child produces a new entry
at key 1, the dictionary's `updated` gives 4 and then 5 for that
key. A reader selecting the entry at the fixed key 1 ticks both
times, first with no window delta and then with delta 5. If the
child instead returns an outer window as 4 arrives, the dictionary
ticks with no update for key 1 and then with 5.

Accepted observations (TIME-10). With valid windows at keys 1 and 2,
a key sequence `[1, 2, 1, 1]` samples in the first three cycles.
The last 1 keeps the same selection and gives no tick of its own.
At a fixed key 1 the reader samples again on reinsertion of the entry.
A reader at index 2 samples when a growing list brings that index
into bounds with a valid window, including after shrinking to two
positions and growing again. If position 2 is already selected but
its window is invalid, an arrival of 4 gives delta 4. Clearing it
without shrinking the list leaves it selected, so a later arrival
of 8 gives delta 8. Likewise, if a selected struct has a valid
`tag: i64` and an invalid `prices: rolling_window<f64, 3>`, the first
arrival of 4.0 at `prices` gives the field delta 4.0 and the struct
delta includes `prices: 4.0`.
Conformance planned.

Accepted illustration, complete module (TYPE-2, GEN-19). Conformance
planned. `instant` and `london` denote the same instant. `instant` gives
its UTC day and hour, and `london` gives those in London.

```hgl
module examples.date_parts

fn month_of(trade: date) -> i64 => trade.month

test parts {
    let instant = @2026-09-03T00:30+01:00
    let london = @2026-09-03T00:30+01:00[Europe/London]
    assert instant.day == 2 && instant.hour == 23
    assert london.day == 3 && london.hour == 0
    let clock = @09:30:05.012
    assert clock.second == 5 && clock.microsecond == 12000
    assert getattr_(clock, "minute") == 30
    assert eval month_of([@2024-02-28, @2024-02-29]) == [2, 2]
}
```

Deliberate rejections in the test `parts` of `examples.date_parts`, after
`var trade = @2024-02-29`. The compiler rejects `let x = trade.hour`
and `let y = getattr_(trade, "day_of_week")` with `member.unknown`
(GEN-19), and `trade.month = 3` with `binding.immutable` (GEN-20).

Accepted expression fragments, zoned datetimes (TYPE-2); London's clocks go
forward an hour at 01:00 UTC on 29 March 2026:

| Expression | Value |
| --- | --- |
| `@2026-03-28T12:00+00:00[Europe/London] + 1d` | `@2026-03-29T13:00+01:00[Europe/London]`: 86,400 seconds later (LEX-13), across the change |
| `@2026-09-03T09:30+01:00[Europe/London] == @2026-09-03T08:30+00:00[UTC]` | false: one instant, two zones |
| `@2026-09-03T09:30+01:00[Europe/London] =={utc: true} @2026-09-03T08:30+00:00[UTC]` | true |

Core owns the operators' observations; conformance is planned.

Accepted declaration fragments, structs that hold themselves (TYPE-6):

```hgl
struct Node {
    value: i64
    next: atomic<Node?> = null
}

struct Tree {
    children: atomic<list<Tree>> = []
}

struct Index {
    entries: atomic<dict<str, Index>> = {:}
}

struct Link {
    next: Link?
}

struct Chain {
    next: atomic<Chain>?
}
```

A `Node` holds the next one or null, a `Tree` its children as one snapshot,
a leaf having none, an `Index` its entries by name, a `Link` the next one or
null, and a `Chain` a snapshot of the next one or nothing. A `Tree` may also
be written `children: atomic<list<Tree>?> = null`, which tells a leaf with
no list from one with an empty list. Deliberate rejections:
`children: list<Tree>` and `children: list<tuple<str, atomic<Tree>>>`,
which stand outside an `atomic<...>` and whose elements are none;
`next: atomic<Node>`, which is not optional;
`pair: atomic<tuple<Tree, Tree>>` and `pair: list<atomic<Tree>, 2>`, which
always hold two; `on: lib::Instrument? = null` in a struct that inherits
from the abstract struct `lib::Instrument` of another module, which it names
outside an `atomic<...>`; in the same struct,
`pair: tuple<lib::Instrument, atomic<lib::Instrument>>? = null`, whose first
position names it so;
`children: atomic<list<Tree>> = [Tree()]`, a default that holds a struct of
its cycle; `size: i64 = null`, a null default on a field that is not
optional; and, in a generic `Node<T>`, `next: atomic<Node<list<T>>?> = null`,
which names a new type at every step. Conformance is planned.

Accepted illustration, complete module, a struct that holds itself in a
dictionary of `atomic` entries (TYPE-6, TYPE-9):

```hgl
module examples.recursive_entries

struct Folder {
    size: i64
    folders: dict<str, atomic<Folder>> = {:}
}

const fn total(folder: Folder) -> i64 {
    var sum = folder.size
    for name, inner in folder.folders { sum += total(inner) }
    return sum
}

fn totals(folder: Folder) -> dict<str, i64> =>
    map(fn(inner: atomic<Folder>) => total(inner), folder.folders)

test recursive_entries {
    let small = Folder(size: 1)
    let large = Folder(size: 3, folders: {"c": small})
    let root = Folder(size: 2, folders: {"a": small, "b": large})
    let change = delta<Folder>(
        folders: delta<dict<str, atomic<Folder>>>(updated: {"a": large})
    )
    assert eval totals(folder: [root, change]) == [
        {"a": 1, "b": 4}, delta<dict<str, i64>>(updated: {"a": 4})
    ]
}
```

`folder.folders` has a child for each key, where an
`atomic<dict<str, Folder>>` ticks as one value. The second cycle gives `"a"`
another folder, whole, and `"b"` does not tick. Conformance planned. The
modules `examples.instruments` and `examples.options` of
[GEN-39g](generics-and-operators.md#rules) show a struct that holds itself by
way of another module's.

Accepted illustration and deliberate rejections, complete module, the
structs that are ordinary value types (TYPE-12, TYPE-16a):

```hgl
module examples.ordinary_structs

struct TimedValue<T> {
    time: datetime
    value: delta<T>
}

struct Box<T> {
    value: T
}

struct Page {
    lines: atomic<list<i64>>
}

struct Recent {
    prices: rolling_window<i64, 2>
}

const fn held(change: TimedValue<atomic<list<i64>>>) -> list<i64> => change.value

const fn lines(page: Page) -> list<i64> => page.lines

# expect-error(type, "type.not_ordinary")
const fn boxed(box: Box<atomic<list<i64>>>) -> i64 => 1

# expect-error(type, "type.not_ordinary")
const fn newest(recent: Recent) -> i64 => 1

test ordinary_structs {
    assert held(TimedValue<atomic<list<i64>>>(time: @2026-03-02T09:30+00:00, value: [1, 2])) == [1, 2]
    assert lines(Page(lines: [3])) == [3]
}
```

The `T` of `TimedValue` stands only in `delta<T>`, so an `atomic` given
for it leaves the struct an ordinary value type, and `value` is a
`list<i64>`. The `T` of `Box` is the field's own type. `Page` writes its
`atomic` itself, and as a value its field is the list. `Recent` has a
window in a field. Conformance planned.

Accepted illustration and deliberate rejections, complete module, an
`atomic` of a struct given for one of its parent (TYPE-3):

```hgl
module examples.atomic_parents

abstract struct Shape {
    id: i64
}

struct Round : Shape {
    radius: f64
}

fn id_of(shape: atomic<Shape>) -> i64 {
    when { return shape.id }
}

fn given(round: atomic<Round>) -> i64 => id_of(round)

fn returned(round: atomic<Round>) -> atomic<Shape> => round

fn narrowed(shape: atomic<Shape>) -> atomic<Round> {
    # expect-error(type, "type.mismatch")
    return shape
}

fn listed(rounds: atomic<list<Round>>) -> atomic<list<Shape>> {
    # expect-error(type, "type.mismatch")
    return rounds
}

test atomic_parents {
    assert eval given(round: [Round(id: 1, radius: 2.0), Round(id: 3, radius: 0.5)]) == [1, 3]
}
```

`given` and `returned` each take the `atomic<Round>` where an
`atomic<Shape>` is expected, as an argument and as a graph's result.
`narrowed` would take a `Shape` that may be no `Round`, and `listed`
would take one list type for another. Conformance planned.

Accepted illustration, complete module:

```hgl
module examples.enums

export enum Side { buy, sell }

const fn opposite(side: Side) -> Side {
    if side == .buy { return .sell }
    return .buy
}

test members {
    assert Side.buy != Side.sell
    assert convert<str>(Side.sell) == "sell"
    assert opposite(.buy) == Side.sell
    assert Side(1) == Side.sell
    assert Side("buy") == Side.buy
}
```

`Side.buy` and `Side.sell` name the members. A module that imports `Side`
names them the same way. In `opposite`, the parameter, the result, and the
other operand each give `.buy` and `.sell` the type `Side`; in a `switch` on
a `Side`, `case .buy:` takes it from the selector. `Side(1)` constructs the
member numbered 1, `sell`, and `Side("buy")` the member named `buy`.
`Side(n)` for a parameter `n` that is 2 fails as it is evaluated
(`enum.no_member`).
Deliberate source rejections: `let side = .buy`, where nothing gives a type;
`Side(2)` and `Side("BUY")`, constants that are no member's number or name;
and `Side(1.5)`, which is neither an `i64` nor a `str`. Conformance is
planned.

Accepted declaration fragments, a struct, a tuple and a list made of
connections (TYPE-5, EXPR-8, EXPR-9):

```hgl
struct Quote {
    bid: f64
    ask: f64
}

const fn quote_of(bid: f64, ask: f64) -> Quote => Quote(bid: bid, ask: ask)

fn wired(bid: f64, ask: f64) -> f64 => Quote(bid: bid, ask: ask).bid
fn lifted(bid: f64, ask: f64) -> f64 => quote_of(bid, ask).bid
fn second(bid: f64, ask: f64) -> f64 => (bid, ask)[1]
fn part_fixed(bid: f64) -> Quote => Quote(bid: bid, ask: 101.0)

struct NotedQuote {
    bid: f64
    note: str?
}

fn unnoted(bid: f64) -> NotedQuote => NotedQuote(bid: bid)
fn noted_null(bid: f64) -> NotedQuote => NotedQuote(bid: bid, note: null)
fn both(bid: f64, ask: f64) -> list<f64, 2> => [bid, ask]

struct Depth {
    bid: f64
    levels: atomic<list<i64>?>?
}

fn no_levels(bid: f64) -> Depth => Depth(bid: bid, levels: null)
fn with_levels(bid: f64, levels: atomic<list<i64>?>) -> Depth => Depth(bid: bid, levels: levels)
```

In `wired` the constructor makes no node, and the `bid` of what it
describes is the connection `bid`:
`eval wired(bid: [99.0, _, 98.0], ask: [_, 101.0])` is `[99.0, _, 98.0]`.
`eval lifted(bid: [99.0, _, 98.0], ask: [_, 101.0])` is `[_, 99.0, 98.0]`:
the lifted `quote_of` is a node, which publishes a whole `Quote` and
none until both inputs are valid (FN-11). `second` gives the ticks of
`ask`, `[_, 101.0]` for the same inputs. In `part_fixed` the result's
`ask` is the constant 101.0, published once when the graph starts
(FN-3): the result is valid from then, and all valid once `bid` is.
In `unnoted` the result's `note` is left out and is never valid
(UNIT-8): the result is valid and all valid once `bid` is, `valid` of
its `note` is false in every cycle, and read whole its `note` is null.
In `noted_null` the `note` is the constant null, valid from when the
graph starts. `both` is a connection of `list<f64, 2>` whose entries are
`bid` and `ask` (EXPR-9), so `both(bid, ask)[1]` is `ask`.
In `no_levels` the `null` is that of the field's own `?`, though an
`atomic<list<i64>?>` publishes a null too: the `levels` is left out, as
the `note` of `unnoted` is, and `valid` of the result's `levels` is
false in every cycle. In `with_levels`, given a `levels` that publishes
a null in the first cycle, `valid` of the result's `levels` is true from
that cycle, and it holds null.
Deliberate source rejections:
`fn held(bid: f64, ask: f64) -> atomic<Quote> => Quote(bid: bid, ask: ask)`,
a structural connection where an atomic one is expected
(`type.mismatch`);
`fn wired_ask(ask: f64, maybe_bid: f64?) -> f64 => Quote(bid: maybe_bid, ask: ask).ask`,
a connection of `f64?` given to a field of `f64`, though nothing reads
the `bid` (`type.mismatch`, ERR-12);
`(tick, bid)` and `[tick, tick]` for a `tick` that is
a `signal` or a `signal?`, and `OptBox(value: tick)` for
`struct OptBox<T> { value: T? }` (`signal.position`); and
`Quote(bid: tick, ask: ask)`, a signal given to a field of `f64`
(`type.mismatch`). The field's type is the one GEN-2 resolves: for
`struct Box<T> { value: T }`, `Box(value: tick)` leaves T to the
signal (`signal.position`), and `Box<i64>(value: tick)` and
`let b: Box<i64> = Box(value: tick)` give a signal to a field that is
an `i64` (`type.mismatch`). Conformance is planned.

Accepted illustration, complete module, a field's default from another
declaration (TYPE-4, TYPE-5):

```hgl
module examples.inherited_defaults

abstract struct A { x: i64 = 1 }
abstract struct B { x: i64 }
struct M : A, B {}
struct N : B, A {}
struct M2 : A { x: i64 }

test inherited_defaults {
    assert M().x == 1
    assert N().x == 1
    assert M2().x == 1
}
```

`M` and `N` have one field `x`, reached from `A` and `B` in either parent
order; `M2`'s own `x: i64` and `A`'s declaration reach the same field.
`A` writes the default `1`, and `B`'s declaration and `M2`'s write none
and remove none, so `M()`, `N()` and `M2()` each leave `x` out and it has
that default: each result's `x` is `1`. Conformance is planned.

Accepted declaration fragments, a set, a dictionary and an enum member
made of connections (EXPR-9, EXPR-33, TYPE-7):

```hgl
enum Side { buy, sell }

fn members(bid: i64, ask: i64) -> set<i64> => {bid, ask}
fn keyed(bid: f64, ask: f64) -> dict<str, f64> => {"bid": bid, "ask": ask}
fn named(name: str, bid: f64) -> dict<str, f64> => {name: bid}
fn side_of(n: i64) -> Side => Side(n)

const fn feed_name() -> str => "bid"

fn fed(bid: f64) -> dict<str, f64> => {feed_name(): bid}
```

`members` is the call `make_set_(bid, ask)` (EXPR-33), lifted (FN-6):
`eval members(bid: [1, _, 2], ask: [_, 1])`
is `[_, {1,}, {1, 2}]`, nothing until both inputs are valid (FN-11), and
in the second cycle one member for two entries of one value.
`eval members(bid: [1, 2, 3], ask: [2, 1, _])` is `[{1, 2}, _, {1, 3}]`:
in the second cycle both entries tick and the set is the one held, so
its write is no tick (TIME-7). `keyed`
makes no node: both keys are present from when the graph starts, and
`keyed(bid, ask)["ask"]` is `ask`. So does `fed`, whose key is
evaluated where the graph is built (FN-3): `"bid"` is present from
when the graph starts. `named` is `make_dict_((name, bid))`, lifted:
`eval named(name: ["a", _, "b"], bid: [1.0, 2.0, _])` is
`[{"a": 1.0}, {"a": 2.0}, {"b": 2.0}]`. `side_of` is lifted:
`eval side_of(n: [0, 1, 2])` publishes `Side.buy`, then `Side.sell`,
and fails in the third cycle (`enum.no_member`).
Deliberate source rejections:
`fn held_keys(bid: f64, ask: f64) -> atomic<dict<str, f64>> => {"bid": bid, "ask": ask}`,
a structural connection where an atomic one is expected
(`type.mismatch`); and `{tick, tick}` and `{"a": tick}` for a `tick`
that is a `signal` or a `signal?` (`signal.position`). Conformance is
planned.

Accepted value-function fragment:

```hgl
const fn value_or_zero(value: f64?) -> f64 {
    if value == null { return 0.0 }
    return value
}
```

The immutable parameter is nullable despite the function being non-temporal.
The terminating null branch permits the later return as f64. `value_or_zero(null)`
returns 0.0; `value_or_zero(3.0)` returns 3.0. Core owns executable observations;
conformance is planned.

Accepted type fragments in an ordinary value parameter or result position:

| Type | Admitted value shape |
| --- | --- |
| `f64?` | A floating-point value or null |
| `list<f64?>` | A list with nullable elements |
| `list<f64>?` | A list of non-nullable floats, or null for the whole list |

These list forms are distinct: a null element is not a null list. Deliberate
source type rejections: `null` written as the argument of an f64 parameter,
though an ordinary `f64?` argument is read there and fails for a null
(ERR-12);
`set<str?>` and `dict<str?, f64>`, whose keys take no `?`; and
`set<f64>` and `dict<f64, str>`, whose member and key are `f64`s
(TYPE-1), where `dict<str, f64>`, an `f64` only in its values, is
admitted. The suffix admits only ordinary
value types; applying it to `signal` there rejects under TYPE-12/14
rather than creating a nullable endpoint handle.

Accepted illustration, complete module, a generic struct's type text and
`Type` in a set (TYPE-18, EXPR-9):

```hgl
module examples.type_text

enum TextMode { on, off }

struct Tagged<const Kind: Type> { value: i64 }

struct Timed<const span: duration> { value: i64 }

struct Scaled<const ratio: f64> { value: i64 }

struct Moded<const mode: TextMode> { value: i64 }

struct Named<const key: str> { value: i64 }

struct Keyed<const names: list<str>> { value: i64 }

struct Paired<const pair: tuple<str, i64>> { value: i64 }

test type_text {
    assert convert<str>(type(Tagged<type(1)>(value: 1))) == "Tagged<i64>"
    assert convert<str>(type(Timed<5m>(value: 1))) == "Timed<5m>"
    assert convert<str>(type(Scaled<1>(value: 1))) == "Scaled<1.0>"
    assert convert<str>(type(Moded<TextMode.on>(value: 1))) == "Moded<TextMode.on>"
    assert convert<str>(type(Named<"cost">(value: 1))) == "Named<\"cost\">"
    assert convert<str>(type(Named<"a, b">(value: 1))) == "Named<\"a, b\">"
    assert convert<str>(type(Named<"say \"hi\"">(value: 1))) == "Named<\"say \\\"hi\\\"\">"
    assert convert<str>(type(Keyed<["bid", "ask"]>(value: 1))) == "Keyed<[\"bid\", \"ask\"]>"
    assert convert<str>(type(Paired<("bid", 1)>(value: 1))) == "Paired<(\"bid\", 1)>"

    let integer: Type = type(1)
    let keys: set<Type> = {integer, type(2), type(1.0)}
    assert keys == {type(1), type(1.0)}
}
```

`Timed<5m>` and `Scaled<1>` format their value arguments with no
specifier (`"Timed<5m>"`, `"Scaled<1.0>"`), `Moded<TextMode.on>` includes
the enum's name, and `Tagged<type(1)>` writes its `Type` argument by
the same rule (`"Tagged<i64>"`). `Named`, `Keyed` and `Paired` write
each `str` as its literal. In `keys`, `integer` is a local, not a
UNIT-13 constant, so `[integer, type(2), type(1.0)]` is accepted and
holds `type(1)` once. Conformance is planned.

## Agreed tables

- **FRAME-1.** `frame<Row>` is a fixed, read-only table. Each row is a value of
  the struct `Row`, and the fields of `Row` are the columns, in their order,
  those from its parents included.

  1. It is a native type with one type parameter (NATIVE-8), which core
     declares.
  2. A table is always typed. `frame` without a row type rejects
     (`generic.argument_count`), and no type of a table is found out as the
     program runs.
  3. Two frames are of one type where their row types are one type (TYPE-3).
     A `frame<Bid>` is no `frame<Ask>`, for the structs of
     [`examples.frame_rejections`](#agreed-tables), though both have the same
     fields.
  4. Tables have a module of their own in core and are not in the prelude
     (UNIT-11). `frame` without a `use` is `name.unknown`.

  Accepted illustration, complete module. The name `core.table` is proposed
  (FRAME-11):

  ```hgl
  module examples.frames

  use core.table::{frame}

  enum Side { buy, sell }

  struct Venue {
      name: str
      fee: f64?
  }

  struct Trade {
      at: datetime
      symbol: str
      side: Side
      price: f64
      limit: f64?
      venue: Venue
      routed_from: atomic<Venue?>
  }

  struct Book {
      day: date
      trades: frame<Trade>
  }

  const fn trades_of(book: Book) -> frame<Trade> => book.trades

  const fn unchanged(before: frame<Trade>, after: frame<Trade>) -> bool => before == after

  const fn first_of<R>(a: frame<R>, b: frame<R>) -> frame<R> => a

  const fn earlier(a: Book, b: Book) -> frame<Trade> => first_of(a.trades, b.trades)

  fn latest(trades: frame<Trade>) -> frame<Trade> {
      when { return trades }
  }
  ```

  `frame<Trade>` has seven columns, of which `limit` and `routed_from` may be
  null (FRAME-7). It is the type of a field, a parameter, a
  result and a connection. In `earlier`, R is `Trade`. Conformance planned.
- **FRAME-2.** The `Row` of a `frame<Row>` is a concrete struct (TYPE-3), a
  generic one with its arguments in place, each of whose fields has a type
  that a row may hold (FRAME-3).

  1. Any other type rejects where the frame's type is written: a type that is
     no struct, a struct with a `?`, and an abstract struct. The columns of an
     abstract struct would be those of the struct that each value is, known
     only as the program runs (FRAME-1).
  2. So does a struct with a field that a row may not hold. The report
     names the field by its path from the row, its type and the reason:
     `Order.fill.venues`, of
     [`examples.frame_rejections`](#agreed-tables).
  3. This is asked in place of what a native type asks of an argument
     (NATIVE-9). So a struct that is no ordinary value type, for a window in
     a field (TYPE-12), has this report too, with the field.
  4. In a generic declaration a type parameter may stand as the row with no
     `requires`. Its argument is asked this where it is known: in a
     signature at the call (GEN-1a), and in a body in the instance
     (GEN-7s).
- **FRAME-3.** Proposed: these are all the types that a field of a row may
  have. Each may have a `?`.

  | Type | Condition |
  | --- | --- |
  | `str`, `bool`, `i64`, `f64` | |
  | `date`, `time`, `datetime`, `duration`, `civil_datetime`, `timezone`, `zoned_datetime`, `zoned_time` | |
  | An enum | |
  | A concrete struct | Each of its fields has a type of this table, at any depth, and it does not hold itself (TYPE-6) |
  | `atomic<V>` | V is a type of this table, with a `?` or without. Read as a value, the field is a V (TYPE-9) |

  A column holds one value of one known type for each row. Every other type
  rejects:

  | Type of the field | Why it is refused | Instead |
  | --- | --- | --- |
  | A list, a set, a dictionary, a window, a `frame` | It holds a number of values of its own in each row: a table within a table | A second frame, with a row for each value and a column that says which row it belongs to |
  | A tuple | Its positions have no names, and a column has one | A struct |
  | `any`, an abstract struct | What type it holds is known only as the program runs (FRAME-1) | A field of `T?` for each type |
  | `result<T, E>`, `error`, a `delta<T>` that is a type of its own (TYPE-16b) | A failure or a change is no value of a column, and no kind of missing value (FRAME-7) | A `T?`, and the reason in a field of its own |
  | A struct that holds itself | Its columns would have no end | A column that names the other row |
  | `bytes`, `tenor`, `Type`, another native type | None is a text, a number, a date or time, or an enum | |
- **FRAME-4.** A frame is a value, and it never changes.

  1. No row, field or column of one is assigned. A `var` that holds a frame
     is assigned another one whole.
  2. A frame that is bound, given, returned, stored in a field or published
     is shared. None of these, and no read, copies its rows.
  3. It ticks whole. A connection of a `frame<Row>` has no children, and
     `delta<frame<Row>>` is `frame<Row>` (TYPE-16a): each tick publishes one
     whole frame, also where a single row is new.
- **FRAME-5.** The order of its rows is part of a frame's value.

  1. Two frames of one row type are equal, by `==`, where lists of their rows
     would be: they have the same number of rows, and each row is equal to
     the one in its place, by the rule for lists (core's
     [OPS-14](https://github.com/hhenson/hgl_core/blob/main/spec/scalar-operators.md#contract)).
  2. A set and a dictionary promise no order (CTRL-12). So whatever makes a
     frame from one states in its contract the order of the rows.

  With `a` and `b` two rows that are not equal, and each equal to itself:

  | Rows of one frame | Rows of the other | `==` |
  | --- | --- | --- |
  | `a`, `b` | `a`, `b` | `true` |
  | `a`, `b` | `b`, `a` | `false` |
  | `a` | `a`, `a` | `false` |
  | None | None | `true` |
- **FRAME-6.** A frame has no order and is no key.

  1. `<`, `<=`, `>` and `>=` of two frames reject, as those of any type with
     no order do (GEN-44b).
  2. A frame is no member of a set and no key of a dictionary, whatever its
     row holds, and nor is a type that holds one. TYPE-1 says of it what it
     says of an `f64`, with the same code (`key.unstable`). A struct with a
     frame in a field can go by its other fields: `Report with key {.name}`
     (TYPE-25), for the `Report` of
     [`examples.frame_rejections`](#agreed-tables).
- **FRAME-7.** An optional field (TYPE-4) may be null in a row: one of type
  `T?`, or of `atomic<T?>`, whose value is a `T?` (TYPE-9). That is the one
  kind of missing value a frame has. Every other field has a value in every
  row, and no field of a row is silent or not valid.
- **FRAME-8.** A function over any table takes a `frame<R>` with R a type
  parameter. It says what it needs of R, and not of the frame.

  1. It asks for the fields it reads with `requires R has S`. Which R has the
     fields of S, and what the body may then read, is for
     [GEN-59](generics-and-operators.md#rules) alone. `R is S` (GEN-3e) asks
     for a struct by its name, and is not the form for this.
  2. A row made from the rows of other tables has a struct without a name,
     `struct{...L, ...R}`, or a declared struct whose body takes fields from
     others, by `...S` and by a loop over names. Each is a concrete struct for
     FRAME-2, and is judged by the fields it then has.
  3. This rule defines neither form of condition 2. Their grammar and rules
     belong to the [struct rules](#agreed-value-rules), and no production of
     this rule admits either.
  4. A frame type has no parent, and no frame is taken where one of another
     row type is expected (FRAME-1).
- **FRAME-9.** An expression whose type is a frame has that frame as its value
  once it is evaluated. There is no lazy table, and no plan that is built by
  calls and run by a later one. A compiler may merge steps when it builds the
  program. That changes no result and no failure (RUN-5).
- **FRAME-10.** The `hgl-rust` target has tables, and the HGraph target has
  none. A program with a table is refused when it is built for the HGraph
  target.

  1. The report names the table's type with its arguments, and its place in
     the program. It says that this target has no tables, and that `hgl-rust`
     has.
  2. The source is not at fault. The same program is accepted for the
     `hgl-rust` target. Nothing else is put in the table's place, and no part
     of the program runs (NATIVE-7).

  For a program that uses `trades_of` of
  [`examples.frames`](#agreed-tables), the report names `frame<Trade>`.
- **FRAME-11.** Proposed: core's module for tables is `core.table`, and it
  exports `frame`.
- **FRAME-12.** Proposed: for FRAME-10 a program has a table where its run
  reaches one. A table that the run does not reach refuses nothing.

  1. The run reaches what the program calls, as GEN-39d, condition 5, defines
     it, and of a mesh that is called each implementation (SVC-11, condition
     7). To that this rule adds:
     - the own statements of the application or the test that is built
       (UNIT-14, TST-1), with what they call in the same way;
     - each instance of an adaptor that is bound for it, native or not, called
       or not (SVC-11, condition 10): its options, given by the `bind` or
       not, the interfaces it serves, and its body, where it has one;
     - each type and constant that something reached uses, with what that
       uses.
  2. It reaches a table where something it reaches has one as a value, a
     parameter, a result, a struct's field or an element, as in
     `list<frame<Row>>`. An import of `frame` is no table.
  3. The source and the bindings decide this, and no value of the run does. A
     use of a type or a constant counts in the branches in which a call counts
     (GEN-39d, condition 5).
  4. The program is refused before any part of it is built. A check of the
     source for no target reports no table.
  5. The report stands at the first place in the program's own source, that
     of its project (GEN-4d), that leads to the table: a type `frame<Row>`
     that is written, an expression that has a table, or a use of a
     declaration from outside the project that reaches one. First is by the
     order of the statements, with each use followed before what comes after
     it. What one call can choose is followed in the order of the modules'
     paths, and in one module in
     [file order](errors-and-diagnostics.md#diagnostic-catalog).
  6. Beside the table's type the report names the call by which the run
     reached that place, where there is one.

  Proposed illustration, a complete module and two complete applications,
  built for the HGraph target. The name `core.table` is FRAME-11's:

  ```hgl
  module examples.frame_reach

  use core.table::{frame}

  struct Bid { price: f64 }

  const fn size(bids: frame<Bid>?) -> i64 => 0

  const fn one() -> i64 => 1

  export fn plain() -> i64 => one()

  export fn listed() -> i64 => size(null)
  ```

  ```hgl
  application examples.frame_reach.accepted

  use examples.frame_reach::{plain}

  eval plain()
  ```

  ```hgl
  application examples.frame_reach.refused

  use examples.frame_reach::{listed}

  eval listed()
  ```

  The first is accepted, though its program holds `size` and `listed`. The
  second is refused: the report stands at `frame<Bid>` in the signature of
  `size` and names the call `size(null)`. Were the module of a library outside
  the project, it would stand at the call `listed()`. For the `hgl-rust`
  target both are accepted. Conformance planned.

  Proposed illustration, complete module, of what a choice reaches. Each test
  is a program of its own:

  ```hgl
  module examples.frame_choices

  use core.table::{frame}

  abstract struct Shape { name: str }

  struct Round : Shape {}

  struct Square : Shape {}

  const fn size(rows: frame<Round>?) -> i64 => 0

  const fn by_type<T>(value: T) -> i64 {
      if T is Round { return size(null) }
      return 1
  }

  dispatch counted(shape: atomic<Shape>) -> i64

  impl fn counted(shape: atomic<Round>) -> i64 => size(null)

  impl fn counted(shape: atomic<Square>) -> i64 => 1

  fn of_any(shape: atomic<Shape>) -> i64 => counted(shape)

  fn of_square(shape: atomic<Square>) -> i64 => counted(shape)

  subscribe spot_of(id: str) -> f64

  test type_square { assert by_type(Square(name: "a")) == 1 }

  test type_round { assert by_type(Round(name: "a")) == 0 }

  test shape_square { assert eval of_square(shape: [Square(name: "a")]) == [1] }

  test shape_any { assert eval of_any(shape: [Square(name: "a")]) == [1] }

  test bound_uncalled {
      adaptor fixed{rows: frame<Round>? = null} serves spot_of { spot_of = {"a": 5.0} }
      bind fixed
      assert eval of_square(shape: [Square(name: "a")]) == [1]
  }
  ```

  | Test, for the HGraph target | Build | Why |
  | --- | --- | --- |
  | `type_square` | Accepted | The instance does not compose the branch with `size` |
  | `type_round` | Refused | Its instance composes that branch |
  | `shape_square` | Accepted | The call can choose the candidate for `Square` alone |
  | `shape_any` | Refused | The call can choose the candidate for `Round`, though no `Round` is given |
  | `bound_uncalled` | Refused | The adaptor is bound and has the option `rows`, though the `bind` leaves it out and nothing calls `spot_of` |

  The reports of `type_round` and `shape_any` stand at `frame<Round>` in the
  signature of `size` and name the call `size(null)`. That of
  `bound_uncalled` stands at `frame<Round>` in the option of `fixed`, which
  the project declares, and names no call. Were `fixed` of a library outside
  the project, it would stand at the `bind`. For the `hgl-rust` target all
  five are accepted. Conformance planned.
- **FRAME-13.** Proposed: a rejection by FRAME-2 has the code
  `frame.row_type`, in category `type`, at the row type, or at the call that
  gives it (GEN-1a, GEN-7s).
- **FRAME-14.** Proposed: the refusal of FRAME-10 has the code `frame.target`,
  in category `build`, at the place that FRAME-12 gives.

Proposed illustration, deliberate rejections, complete module. The name
`core.table` is FRAME-11's, and each expectation of `frame.row_type` is
FRAME-13's. The rejections are those of FRAME-1, FRAME-2 and FRAME-6, and for
`Order`, `Tagged`, `Recent` and `Node` of FRAME-3, which is proposed:

```hgl
module examples.frame_rejections

use core.table::{frame}

abstract struct Instrument { id: str }

struct Share : Instrument {}

struct Bid { price: f64 }

struct Ask { price: f64 }

struct Fill { venues: list<str> }

struct Order {
    id: i64
    fill: Fill
}

struct Tagged { tag: any }

struct Recent { prices: rolling_window<i64, 2> }

struct Node {
    id: i64
    next: Node?
}

struct Report {
    name: str
    bids: frame<Bid>
}

const fn shares(rows: frame<Share>) -> frame<Share> => rows

const fn named(reports: set<Report with key {.name}>) -> i64 => len(reports)

const fn noted<T>(value: T, rows: frame<T>? = null) -> T => value

const fn hinted<T>(value: T) -> T {
    let rows: frame<T>? = null
    return value
}

# expect-error(type, "frame.row_type")
const fn numbers(rows: frame<f64>) -> i64 => 0

# expect-error(type, "frame.row_type")
const fn instruments(rows: frame<Instrument>) -> i64 => 0

# expect-error(type, "frame.row_type")
const fn maybe(rows: frame<Bid?>) -> i64 => 0

# expect-error(type, "frame.row_type")
const fn orders(rows: frame<Order>) -> i64 => 0

# expect-error(type, "frame.row_type")
const fn tagged(rows: frame<Tagged>) -> i64 => 0

# expect-error(type, "frame.row_type")
const fn nodes(rows: frame<Node>) -> i64 => 0

# expect-error(type, "frame.row_type")
const fn recents(rows: frame<Recent>) -> i64 => 0

# expect-error(type, "generic.argument_count")
const fn untyped(rows: frame) -> i64 => 0

# expect-error(type, "type.mismatch")
const fn swapped(rows: frame<Bid>) -> frame<Ask> => rows

# expect-error(type, "key.unstable")
const fn distinct(found: set<frame<Share>>) -> i64 => len(found)

# expect-error(type, "key.unstable")
const fn whole(reports: set<Report>) -> i64 => len(reports)

test frame_rows {
    assert noted(Bid(price: 1.0)).price == 1.0
    assert hinted(Bid(price: 2.0)).price == 2.0
}

test signature_rejects {
    # expect-error(type, "frame.row_type")
    assert noted(1) == 1
}

test body_rejects {
    # expect-error(type, "frame.row_type")
    assert hinted(1) == 1
}
```

The report of `orders` names `Order.fill.venues`, a `list<str>`, that of
`nodes` `Node.next`, and that of `recents` `Recent.prices`.
`frame<Share>` is accepted: it has the column `id`, from `Instrument`.
`noted(1)` rejects by its signature, and `hinted(1)` in its instance.
Conformance planned.

## Proposed connection restriction

- **TYPE-19.** Proposed: no connection carries a `Type`, alone or held in
  another value, so a `Type` and a type that holds one have no delta
  (TYPE-16): `delta<T>` of such a T rejects (`delta.unsupported_shape`).
  As an ordinary value a struct with a `Type` field is whole (TYPE-18).

Proposed illustration, bounded fragments (TYPE-19), with
`struct Described { kind: Type }`: `delta<Type>`, `delta<list<Type>>` and
`delta<Described>` each reject (`delta.unsupported_shape`), and a
temporal parameter `kind: Type` or `row: Described` is a connection this
rule does not admit. `Described(kind: type(42))` is an ordinary value,
whole.

## Proposed ordinary storage extensions

These storage proposals add no `mut` type qualifier. Explicit nullable value
annotations follow TYPE-14/15 independently of these proposals.

- **TYPE-20.** Proposed: data formation grants no publication admission.
- **TYPE-21.** Proposed: views/borrows do not outlive their supplying hook.
- **TYPE-22.** Proposed: typed empty-list construction supports
  replay/record storage.
- **TYPE-23.** Proposed: retained end growth supports replay/record
  storage.

## Core boundary

Core owns storage, publication, reference, window, and native-value interfaces.
This chapter defines source types and relationships, not their physical layout.
A field's hints are for whoever holds its data: core says how native code is
given them, and declares the hints of its own.
