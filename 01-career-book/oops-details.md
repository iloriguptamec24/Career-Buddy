## OOPs Details (Object-Oriented Programming in Python)

### 1. Core Building Blocks
- **Classes & Objects:** Blueprints (`class`) vs. instances, instantiating objects `🟡 Open`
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
- **Library / Inventory Management System:** Classes for `Book`, `Member`, and `Library` using encapsulation and composition `🟡 Open`
- **Bank Account Simulator:** Abstract `Account` base class with `SavingsAccount` and `CheckingAccount` subclasses `🟡 Open`
- **Custom Data Pipeline Wrapper:** A reusable class that loads, validates, and transforms CSV/JSON files using `@property` and dunder methods `🟡 Open`

---

[⬅ Back to Roadmap](../README.md)
