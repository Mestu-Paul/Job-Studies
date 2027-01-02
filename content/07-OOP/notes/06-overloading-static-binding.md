# 06. Polymorphism 1: Overloading and Static Binding

## Understand first

**Polymorphism** ("many forms") means one name or one interface can behave in different ways depending on the types involved.

### Kinds of polymorphism

| Kind | Decided at | How | Also called |
|---|---|---|---|
| **Compile-time** | Compile time | Method overloading, operator overloading, templates/generics | Static polymorphism, **early binding** |
| **Run-time** | Run time | Method overriding called through a parent reference (virtual functions in C++) | Dynamic polymorphism, **late binding**, dynamic method dispatch |

Textbook names (Cardelli–Wegner):
- **Ad hoc polymorphism:** different code for different types under one name: overloading, and **coercion** (automatic type conversion, `int` → `double`).
- **Parametric polymorphism:** one piece of code that works for any type: generics, templates (note 13).
- **Subtype (inclusion) polymorphism:** a child object used where a parent is expected: overriding (note 07).

### Method overloading

**Overloading** means several methods in the same class (or inherited into it) have the **same name but different parameter lists**. The compiler picks the version from the arguments, so it is decided at **compile time**.

```java
class Calculator {
    int add(int a, int b)          { return a + b; }
    int add(int a, int b, int c)   { return a + b + c; }
    double add(double a, double b) { return a + b; }
}
```

The parameter list must differ in at least one of:
- **number** of parameters,
- **type** of parameters,
- **order** of parameter types (`f(int, String)` vs `f(String, int)`).

What does **not** count:
- **Return type alone.** `int get()` and `double get()` together is a compile error, because a call `get();` would be ambiguous.
- Access modifier, `static`, thrown exceptions, or parameter **names**.

Other facts:
- **Constructors** can be overloaded (note 02).
- **Static methods** can be overloaded.
- **`main`** can be overloaded; the JVM still calls only `main(String[] args)`.
- Overloading can happen across inheritance: a subclass method with the same name but different parameters **overloads** (does not override) the parent's.

### How Java chooses an overloaded method

The compiler tries, in order, and stops at the first phase that finds a match:
1. **Exact match** of types.
2. **Widening** of primitives: `byte → short → int → long → float → double` (and `char → int`).
3. **Boxing / unboxing**: `int ↔ Integer`.
4. **Varargs**: `f(int... x)`.

```java
static void show(long x)    { System.out.println("long"); }
static void show(Integer x) { System.out.println("Integer"); }

show(5);
```

Output: `long`. Widening (int → long) wins over boxing (int → Integer).

If two methods match equally well, the call is **ambiguous** → compile error. Example: `f(int, double)` and `f(double, int)` called as `f(1, 1)`.

With `null`, the **most specific** type wins: given `f(Object o)` and `f(String s)`, `f(null)` calls `f(String)`. With `f(String)` and `f(Integer)`, `f(null)` is ambiguous.

### Operator overloading

Giving an operator a new meaning for user-defined types: `a + b` where `a`, `b` are `Money` objects.
- **C++** supports it (`operator+`, note 11). **Python** supports it (`__add__`). **C#** supports it.
- **Java does not** support user-defined operator overloading. The only built-in overload is `+` for **String concatenation**.

### Static (early) binding

**Binding** links a method call to the method body that will run.

**Static binding** happens at compile time. In Java it is used for:
- overloaded method selection,
- `static` methods,
- `private` methods,
- `final` methods,
- **fields** (variables are never polymorphic).

Everything else (non-static, non-private, non-final instance methods) uses **dynamic binding** (note 07).

In C++, every non-`virtual` function call is statically bound.

## Revision sheet

| Item | Remember |
|---|---|
| Overloading = | Same name, different **parameter list**, same class |
| Differ by | Number, type or order of parameters |
| Not enough | **Return type alone**, parameter names, access modifier |
| Resolved | Compile time (static/early binding) |
| Can overload | Constructors, static methods, `main` |
| Java phases | Exact → widening → boxing → varargs |
| Java operator overloading | **Not supported** (only built-in `+` for String) |
| Compile-time polymorphism | Overloading, operator overloading, templates |
| Run-time polymorphism | Overriding + virtual functions |
| Statically bound in Java | static, private, final methods, fields, overload choice |
| Ad hoc / parametric / subtype | Overloading & coercion / generics & templates / overriding |

## Self-check (without looking)

- [ ] When is method overloading resolved?
- [ ] Can two methods differ only in return type? Why not?
- [ ] `show(long)` and `show(Integer)`: which runs for `show(5)`?
- [ ] Does Java support operator overloading?
- [ ] List 5 things that are statically bound in Java.
- [ ] Name the three textbook kinds of polymorphism.

## Practice

- [ ] MCQ: [set 2](../mcq-02.md) question 1–8
- [ ] Written: [written-01](../written/written-01.md) Q6

---

[← Inheritance and Class Relationships](05-inheritance.md) · [Index](../README.md) · [Polymorphism 2: Overriding and Dynamic Binding →](07-overriding-dynamic-binding.md)
