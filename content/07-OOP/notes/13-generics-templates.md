# 13. Generics and Templates

## Understand first

**Generic programming** means writing a class or method once with a **type parameter**, and using it with many types. It is **parametric polymorphism** (note 06).

### Java generics (Java 5)

Without generics, a list holds `Object`, so you must cast and mistakes show up only at run time:

```java
List list = new ArrayList();
list.add("Rahim");
list.add(42);
String name = (String) list.get(1);
```

This compiles but throws `ClassCastException` at run time.

With generics, the compiler knows the element type:

```java
List<String> names = new ArrayList<>();
names.add("Rahim");
names.add(42);
String name = names.get(0);
```

`names.add(42)` is now a **compile error**, and `get` needs no cast.

Benefits: **type safety at compile time**, **no casts**, reusable code.

Writing your own:

```java
class Box<T> {
    private T value;
    void set(T value) { this.value = value; }
    T get() { return value; }
}

static <T> void printTwice(T item) {
    System.out.println(item + " " + item);
}

Box<Integer> box = new Box<>();
box.set(10);
```

- `T` is a **type parameter**. Conventions: `T` type, `E` element, `K` key, `V` value, `N` number.
- `<>` on the right is the **diamond operator** (Java 7): the type is inferred.
- A **generic method** declares its own type parameter before the return type: `<T> void printTwice(T item)`.
- **Bounded type:** `<T extends Number>` accepts only Number or its subclasses, so you can call `doubleValue()` on `T`. `extends` is used for interfaces too: `<T extends Comparable<T>>`.

### Restrictions

- **No primitives:** `List<int>` is a compile error; use the **wrapper** `List<Integer>` (autoboxing does the conversion).
- **Type erasure:** generic types exist only at **compile time**. The compiler checks them, inserts casts, then **erases** them: at run time `List<String>` and `List<Integer>` are both just `List` (same class). So:
  - you can't write `new T()` or `new T[10]`,
  - you can't use `instanceof List<String>`,
  - you can't overload `f(List<String>)` and `f(List<Integer>)` (same erasure),
  - static fields can't use the type parameter.
- A **raw type** is a generic class used without a type: `List list`. It works only for old code and gives warnings.

### Invariance and wildcards

`List<Integer>` is **not** a subtype of `List<Number>`, even though `Integer` is a subtype of `Number` (generics are **invariant**). Otherwise you could add a `Double` into a list of Integers.
Arrays are **covariant**: `Number[] arr = new Integer[3];` compiles, but `arr[0] = 1.5;` throws **`ArrayStoreException`** at run time.

**Wildcards** (`?`) add flexibility:

| Wildcard | Accepts | Use |
|---|---|---|
| `List<?>` | A list of any type | Read as Object only |
| `List<? extends Number>` | List of Number or any subclass (Integer, Double) | **Read** (producer); can't add |
| `List<? super Integer>` | List of Integer or any superclass (Number, Object) | **Write** Integers (consumer) |

**PECS:** "**P**roducer **E**xtends, **C**onsumer **S**uper".

```java
static double sum(List<? extends Number> numbers) {
    double total = 0;
    for (Number n : numbers) total += n.doubleValue();
    return total;
}
```

`sum` accepts `List<Integer>`, `List<Double>` and `List<Number>`.

### C++ templates

```cpp
template <typename T>
T maxOf(T a, T b) {
    return (a > b) ? a : b;
}

template <class T>
class Stack {
    vector<T> items;
public:
    void push(T x) { items.push_back(x); }
    T pop() { T x = items.back(); items.pop_back(); return x; }
};

maxOf(3, 7);
maxOf<double>(2.5, 1);
Stack<string> s;
```

- **Function template** and **class template**. `typename` and `class` mean the same in the parameter list.
- The compiler **generates a separate copy of the code for each type used** (**template instantiation**, at compile time). Fast at run time, but can cause **code bloat** and long compile times.
- Works with primitives (`Stack<int>`).
- **Non-type parameters:** `template <int N> class Buffer { char data[N]; };`
- **Template specialization:** a special version for one type: `template <> class Stack<bool> { ... };` (**full**), or for a group of types (**partial**, class templates only).
- The **STL** (Standard Template Library) is built on templates: containers (`vector`, `list`, `map`, `set`, `stack`, `queue`), iterators, algorithms (`sort`, `find`).
- Templates are **compile-time polymorphism**.

### Java generics vs C++ templates

| | Java generics | C++ templates |
|---|---|---|
| Implementation | **Type erasure**: one compiled class for all types | **Instantiation**: separate code per type |
| Primitives | Not allowed (use wrappers) | Allowed |
| Type info at run time | Erased | Fully known |
| Non-type parameters | No | Yes (`template<int N>`) |
| Specialization | No | Yes |
| Code size | No bloat | Possible bloat |

C# generics are **reified**: the type is kept at run time, and primitives (value types) are allowed.

## Revision sheet

| Item | Remember |
|---|---|
| Generics added | Java 5 |
| Main benefit | Compile-time type safety, no casts |
| Diamond `<>` | Java 7, type inference |
| Primitives in generics | Not allowed → wrappers |
| Type erasure | Generic types removed after compile; `List<String>` = `List<Integer>` at run time |
| Can't do | `new T()`, `new T[]`, `instanceof List<String>`, overload by type argument |
| Bounded | `<T extends Number>` |
| `List<Integer>` → `List<Number>`? | No: generics invariant |
| Arrays | Covariant → `ArrayStoreException` |
| `? extends` / `? super` | Read (producer) / write (consumer): PECS |
| C++ template | Code generated per type at compile time |
| Template specialization | Custom version for one type |
| STL | Built on templates |
| Polymorphism kind | Parametric; compile-time |

## Self-check (without looking)

- [ ] What problem do generics solve? Show it with a raw `List`.
- [ ] Why is `List<int>` illegal in Java?
- [ ] What is type erasure? Name 3 things it forbids.
- [ ] Is `List<Integer>` a subtype of `List<Number>`? Is `Integer[]` a subtype of `Number[]`?
- [ ] Explain PECS with `? extends` and `? super`.
- [ ] Write a C++ function template `maxOf`.
- [ ] Give 4 differences between Java generics and C++ templates.

## Practice

- [ ] MCQ: [set 3](../mcq-03.md) question 29–35
- [ ] Written: [written-01](../written/written-01.md) Q12

---

[← Exception Handling](12-exception-handling.md) · [Index](../README.md) · [JDK, JRE, JVM and Garbage Collection →](14-jvm-garbage-collection.md)
