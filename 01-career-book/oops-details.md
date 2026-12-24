## OOPs Details (Object-Oriented Programming in Python)

### 1. Core Building Blocks
* **Classes & Objects:** Blueprints (`class`) vs. instances, instantiating objects
* **Attributes & Methods:** Instance variables, class variables, instance methods (`self`), `@classmethod` (`cls`), `@staticmethod`
* **Constructors & Destructors:** `__init__()` for setup, `__del__()` basics

### 2. The Four Pillars of OOP
* **Encapsulation:** Bundling data and methods, naming conventions (`public`, `_protected`, `__private`), `@property` getters and setters
* **Inheritance:** Single, multilevel, and multiple inheritance, `super()`, Method Resolution Order (MRO)
* **Polymorphism:** Method overriding, duck typing, operator overloading (`+`, `==`, `len()`)
* **Abstraction:** Abstract Base Classes (`abc` module, `ABC`, `@abstractmethod`) to enforce interfaces

### 3. Python-Specific OOP Features
* **Dunder (Magic) Methods:** `__str__`, `__repr__`, `__len__`, `__getitem__`, `__eq__`, `__call__`
* **Composition vs. Inheritance:** "Has-a" vs. "Is-a" relationships (preferred for clean, modular design)
* **Dataclasses & Protocols:** `@dataclass` for clean data containers, `typing.Protocol` for structural subtyping
* **Mixins & Context Managers:** Reusable mixin classes, `__enter__` and `__exit__`

### 4. Practical Mini-Projects (Build Without AI Help)
* **Library / Inventory Management System:** Classes for `Book`, `Member`, and `Library` using encapsulation and composition
* **Bank Account Simulator:** Abstract `Account` base class with `SavingsAccount` and `CheckingAccount` subclasses
* **Custom Data Pipeline Wrapper:** A reusable class that loads, validates, and transforms CSV/JSON files using `@property` and dunder methods

---

[⬅ Back to Roadmap](../README.md)
