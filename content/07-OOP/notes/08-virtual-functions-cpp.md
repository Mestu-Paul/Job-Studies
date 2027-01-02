# 08. Virtual Functions in C++

## Understand first

### Without and with `virtual`

In C++, a call through a base-class **pointer or reference** is bound by the **pointer's type** unless the function is `virtual`.

```cpp
class Shape {
public:
    void name()          { cout << "Shape "; }
    virtual void draw()  { cout << "Shape::draw "; }
};
class Circle : public Shape {
public:
    void name()          { cout << "Circle "; }
    void draw() override { cout << "Circle::draw "; }
};

Shape* s = new Circle();
s->name();
s->draw();
```

Output: `Shape Circle::draw`.
- `name()` is not virtual → **static binding** → chosen by the pointer type `Shape*`.
- `draw()` is virtual → **dynamic binding** → chosen by the object type `Circle`.

Dynamic binding needs **both**: a `virtual` function **and** a call through a pointer or reference. Calling on an object directly (`Circle c; c.draw();`) is bound at compile time.

Once a function is virtual in the base, it stays virtual in all derived classes, with or without the keyword.

### How it works: vtable and vptr

- Every class that has (or inherits) virtual functions gets one **vtable** (virtual table): an array of pointers to that class's versions of the virtual functions.
- Every **object** of such a class holds a hidden pointer, the **vptr**, pointing to its class's vtable. It is set by the constructor.
- A virtual call does: object → vptr → vtable → function address → call. One extra indirection, so slightly slower than a normal call and it prevents inlining.
- The vptr makes each object bigger by one pointer (8 bytes on 64-bit). `sizeof` an empty class is **1** byte; with one virtual function it becomes the size of a pointer.

### Pure virtual function and abstract class

```cpp
class Payment {
public:
    virtual void pay(double amount) = 0;
    virtual ~Payment() {}
};
```

- `= 0` makes `pay` a **pure virtual function**: it has no implementation in this class (it may still be given a body outside, rarely used).
- A class with **at least one** pure virtual function is an **abstract class**: you **cannot create objects** of it (`Payment p;` is an error), but you **can** have `Payment*` pointers and `Payment&` references.
- A derived class must override **every** pure virtual function, or it is abstract too.
- An abstract class can still have constructors, data members and normal functions.
- A class with **only** pure virtual functions (and no data) is C++'s version of an **interface**.

### Virtual destructor

```cpp
class Base {
public:
    ~Base() { cout << "~Base "; }
};
class Derived : public Base {
    int* data = new int[100];
public:
    ~Derived() { delete[] data; cout << "~Derived "; }
};

Base* p = new Derived();
delete p;
```

Because `~Base()` is **not virtual**, `delete p` is **undefined behaviour**; in practice only `~Base` runs, and `Derived`'s memory leaks. Making it `virtual ~Base()` fixes it: output becomes `~Derived ~Base`.

Rule: **a class meant to be used as a base through pointers must have a virtual destructor.**

- **Constructors cannot be virtual.** The vptr is set by the constructor, and to construct you must already know the exact type.
- **Static member functions** cannot be virtual (no object, no `this`).
- **Friend functions** cannot be virtual (they are not members).

### Virtual call inside a constructor

In C++, a virtual function called inside a **base constructor** runs the **base** version, because while the base part is being built the object's type is still the base. (Java does the opposite, note 07.)

### Object slicing

Assigning a derived object to a base **object** (not pointer or reference) copies only the base part; the derived part is "sliced off".

```cpp
Circle c;
Shape s = c;
s.draw();
```

Output: `Shape::draw`. Pass polymorphic objects by pointer or reference to avoid slicing.

### C++11 `override` and `final`

- `void draw() override;` asks the compiler to check that it really overrides a base virtual function.
- `void draw() final;` stops further overriding. `class Circle final { };` stops inheritance.

### Run-time type information (RTTI) and casts

| Cast | Use |
|---|---|
| `static_cast<T>` | Compile-time checked conversion (numeric types, upcasts, unchecked downcasts) |
| `dynamic_cast<T>` | Safe **downcast** checked at run time. Needs a polymorphic base (at least one virtual function). Returns `nullptr` for pointers, throws `std::bad_cast` for references |
| `const_cast<T>` | Adds or removes `const` |
| `reinterpret_cast<T>` | Reinterprets bits (pointer ↔ integer); unsafe |

`typeid(*p).name()` gives the dynamic type when the class is polymorphic.

## Revision sheet

| Item | Remember |
|---|---|
| Dynamic binding needs | `virtual` + call through pointer/reference |
| Non-virtual call via `Base*` | Base version (pointer type) |
| vtable | One per class with virtual functions |
| vptr | One per object; set by constructor |
| Pure virtual | `virtual void f() = 0;` |
| Abstract class | ≥ 1 pure virtual; no objects; pointers/references allowed |
| Derived not overriding all pure virtuals | Also abstract |
| Virtual destructor | Needed to `delete` a derived object via base pointer |
| Can't be virtual | Constructor, static member function, friend function |
| Virtual call in base constructor (C++) | Base version runs |
| Object slicing | Derived → base **by value**; derived part lost |
| `override` / `final` | C++11 checks / stop overriding or inheriting |
| Safe downcast | `dynamic_cast` (nullptr or `bad_cast`) |
| `sizeof` empty class | 1 |

## Self-check (without looking)

- [ ] What two conditions are needed for run-time polymorphism in C++?
- [ ] Explain vtable and vptr in 3 lines.
- [ ] What makes a class abstract in C++? Can you declare a pointer to it?
- [ ] Why should a base class have a virtual destructor? What goes wrong without it?
- [ ] Why can't a constructor be virtual?
- [ ] What is object slicing?
- [ ] `dynamic_cast` on a pointer fails: what does it return?

## Practice

- [ ] MCQ: [set 2](../mcq-02.md) question 20–27
- [ ] Written: [written-01](../written/written-01.md) Q8

---

[← Polymorphism 2: Overriding and Dynamic Binding](07-overriding-dynamic-binding.md) · [Index](../README.md) · [Abstract Class vs Interface →](09-abstract-class-interface.md)
