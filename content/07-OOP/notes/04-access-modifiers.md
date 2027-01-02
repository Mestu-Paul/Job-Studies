# 04. Access Modifiers

## Understand first

An **access modifier** (access specifier) says **who may use** a class member. It is the tool that makes encapsulation work.

### Java: four levels

From most open to most closed: `public` → `protected` → default → `private`.

| Modifier | Same class | Same package | Subclass in another package | Any class, any package |
|---|---|---|---|---|
| `public` | ✔ | ✔ | ✔ | ✔ |
| `protected` | ✔ | ✔ | ✔ (through inheritance) | ✘ |
| **default** (no keyword, "package-private") | ✔ | ✔ | ✘ | ✘ |
| `private` | ✔ | ✘ | ✘ | ✘ |

- **`private` members are not accessible in a subclass.** The subclass object still contains the parent's private fields, but its code cannot touch them by name; it must use the parent's public/protected methods.
- **default** has no keyword. Writing `default` as an access modifier is wrong (that keyword is for `switch` and interface default methods).
- `protected` = package access **plus** subclasses in other packages. In another package, the subclass can use it only through inheritance (on `this` or its own subclass type), not on an arbitrary parent-type object.
- A **top-level class** can only be `public` or default. Only nested (inner) classes can be `private` or `protected`.
- A `.java` file can have **at most one public top-level class**, and the file must be named after it.
- When **overriding**, you may keep or widen access, never narrow it (a `public` method cannot become `protected` in a subclass).
- Interface members are `public` by default.

### C++: three levels

| Specifier | Same class | Derived class | Outside |
|---|---|---|---|
| `public` | ✔ | ✔ | ✔ |
| `protected` | ✔ | ✔ | ✘ |
| `private` | ✔ | ✘ | ✘ |

- Default access: `class` → **private**; `struct` → **public**. That is the **only** difference between `class` and `struct` in C++.
- A **friend** function or class can access private and protected members (note 11).
- Access is per **class**, not per object: a member function can read the private fields of **another** object of the same class (used by copy constructors).

### C++ inheritance mode

`class Derived : public Base`, `: protected Base` or `: private Base` changes how the base's members appear in the derived class.

| Member in base | `public` inheritance | `protected` inheritance | `private` inheritance |
|---|---|---|---|
| public | public | protected | private |
| protected | protected | protected | private |
| private | not accessible | not accessible | not accessible |

Default inheritance mode: `class` → **private**, `struct` → **public**. Only `public` inheritance models "is-a".

### Python

Python has no enforced access control; it uses naming conventions.
- `name`: public.
- `_name`: "protected" by convention (please don't touch).
- `__name`: **name mangling**: Python renames it to `_ClassName__name`, making accidental access harder, but still possible.

### C#

`public`, `private` (default for class members), `protected`, `internal` (same assembly), `protected internal`, `private protected`.

## Revision sheet

| Question | Answer |
|---|---|
| Parent member a subclass can't access | `private` |
| Java modifier with no keyword | default (package-private) |
| Java order, open → closed | public > protected > default > private |
| `protected` in Java | Package + subclasses anywhere |
| Top-level Java class can be | `public` or default only |
| Public classes per `.java` file | At most one, same name as file |
| Overriding and access | Same or wider, never narrower |
| C++ `class` default | private (members and inheritance) |
| C++ `struct` default | public (members and inheritance) |
| C++ private inheritance | Base public/protected → private in derived |
| Python `__x` | Name mangling → `_Class__x` |
| C# `internal` | Visible within the same assembly |

## Self-check (without looking)

- [ ] Fill the Java access table (4 modifiers × 4 places) from memory.
- [ ] Can a subclass in another package use a `protected` field? A default one?
- [ ] What is the only difference between `class` and `struct` in C++?
- [ ] Base has a public member; what is it in a privately derived class?
- [ ] Can a `public` method be overridden as `protected`?

## Practice

- [ ] MCQ: [set 1](../mcq-01.md) question 23–28
- [ ] Written: [written-01](../written/written-01.md) Q4

---

[← Four Pillars, Encapsulation, Abstraction](03-pillars-encapsulation-abstraction.md) · [Index](../README.md) · [Inheritance and Class Relationships →](05-inheritance.md)
