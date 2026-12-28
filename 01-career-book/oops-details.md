
[⬅ Back to Roadmap](../README.md)

## OOPs Details (Object-Oriented Programming in Python)

### Side-by-Side Video Reference (Apna College vs. CampusX)

| Topic | Apna College (Shradha Khapra) | CampusX |
| :--- | :--- | :--- |
| **Core Building Blocks (Classes, Objects, `self`, Constructors)** | <a href="https://www.youtube.com/watch?v=HeW-D6KpDwY" target="_blank" rel="noopener noreferrer">Lecture 8: OOPs in Python — Classes & Objects</a> | <a href="https://www.youtube.com/watch?v=Trvqq5w7-0Q&t=1214s" target="_blank" rel="noopener noreferrer">OOP Part 1: Class, Object, Constructor & `self` (20:14)</a> |
| **Encapsulation, Static Variables & Methods** | <a href="https://www.youtube.com/watch?v=bAwmZVJeO5s" target="_blank" rel="noopener noreferrer">Lecture 9: OOPs Part 2 (Private, `@classmethod`, `@property`)</a> | <a href="https://www.youtube.com/watch?v=P4xizq3CiJg&t=4420s" target="_blank" rel="noopener noreferrer">OOP Part 2: Encapsulation & Static Methods (1:13:40)</a> |
| **Inheritance, `super()`, MRO & Polymorphism** | <a href="https://www.youtube.com/watch?v=bAwmZVJeO5s" target="_blank" rel="noopener noreferrer">Lecture 9: OOPs Part 2 (Inheritance & Polymorphism)</a> | <a href="https://www.youtube.com/watch?v=bEWwM4hXZg8&t=2042s" target="_blank" rel="noopener noreferrer">OOP Part 3: Inheritance, `super()` & Polymorphism (34:02)</a> |
| **Dunder / Magic Methods & Operator Overloading** | <a href="https://www.youtube.com/watch?v=bAwmZVJeO5s" target="_blank" rel="noopener noreferrer">Lecture 9: OOPs Part 2 (Dunder & Overloading)</a> | <a href="https://www.youtube.com/watch?v=Mf2RdpEiXjU&t=3978s" target="_blank" rel="noopener noreferrer">Fraction Class


### 1. Core Building Blocks
- **Classes & Objects:** Blueprints (`class`) vs. instances, instantiating objects ([📝 046073](notes/oops/046073.md)) ([📝 046074](notes/oops/046074.md)) ([📝 046075](notes/oops/046075.md)) ([📝 046076](notes/oops/046076.md)) `🟡 Open`
- **Attributes & Methods:** Instance variables, class variables, instance methods (`self`), `@classmethod` (`cls`), `@staticmethod` `🟡 Open`
- **Constructors & Destructors:** `__init__()` for setup, `__del__()` basics `🟡 Open`

### 2. The Four Pillars of OOP
- **Encapsulation:** Bundling data and methods, naming conventions (`public`, `_protected`, `__private`), `@property` getters and setters `🟡 Open`
- **Inheritance:** Single, multilevel, and multiple inheritance, `super()`, Method Resolution Order (MRO) `🟡 Open`
- **Polymorphism:** Method overriding, duck typing, operator overloading (`+`, `==`, `len()`) `🟡 Open`
- **Abstraction:** Abstract Base Classes (`abc` module, `ABC`, `@abstractmethod`) to enforce interfaces `🟡 Open`

### 3. Python-Specific OOP Features
- **Dunder (Magic) Methods:** `__str__`, `__repr__`, `__len__`, `__getitem__`, `__eq__`, `__call__` `🟡 Open`
- **Composition vs. Inheritance:** "Has-a" vs. "Is-a" relationships (preferred for clean, modular design) `🟡 Open`
- **Dataclasses & Protocols:** `@dataclass` for clean data containers, `typing.Protocol` for structural subtyping `🟡 Open`
- **Mixins & Context Managers:** Reusable mixin classes, `__enter__` and `__exit__` `🟡 Open`

### 4. Practical Mini-Projects (Build Without AI Help)
- **Library / Inventory Management System:** Classes for `Book`, `Member`, and `Library` using encapsulation and composition ([📝 046077](notes/oops/046077.md)) `🟡 Open`
- **Bank Account Simulator:** Abstract `Account` base class with `SavingsAccount` and `CheckingAccount` subclasses `🟡 Open`
- **Custom Data Pipeline Wrapper:** A reusable class that loads, validates, and transforms CSV/JSON files using `@property` and dunder methods `🟡 Open`

---

[⬅ Back to Roadmap](../README.md)
