# Python Learning Roadmap (From Absolute Zero)

> **Goal:** Build Python confidence from the very first line (`print("hello")`) all the way to reading and writing real code at work without relying on Copilot.
>
> **Environment:** Workspace `python-test` running **Python 3.14.7**.
> **Style:** Bite-sized, simple, one concept at a time — with a tiny hands-on exercise after every lesson. Turn Copilot **off** while practicing.

---

## How Each Lesson Works

1. **Tiny Lesson (1 min):** Just one concept with simple examples (and a 1-line Java comparison when useful).
2. **Small Exercise:** You write a few lines in a `.py` file inside `python-test` (or in chat).
3. **Run & Check:** Tell me when you're done — I'll run it, check your output, and give simple feedback.

---

## Step-by-Step Roadmap

### Stage 1 — The Absolute Basics *(Start here)*
- [x] **Lesson 1:** `print()`, comments (`#`), variables, basic types (`int`, `float`, `str`, `bool`), f-strings
- [x] **Lesson 2:** Basic operators (`+`, `-`, `*`, `/`, `==`, `!=`, `>`, `<`, `and`, `or`, `not`)
- [x] **Lesson 3:** Conditions (`if`, `elif`, `else`) and indentation
- [x] **Lesson 4:** Loops (`for` with `range()`, `while`, `break`, `continue`)
- [x] **Lesson 5:** Functions (`def`, parameters, `return`, default values)
- [x] **Lesson 6:** Imports (`import math`, `from random import randint`, using your own `.py` file)

### Stage 2 — Working with Data
- [x] **Lesson 7:** Strings (indexing, slicing, `.lower()`, `.strip()`, `.split()`, `.join()`)
- [x] **Lesson 8:** Lists (`[]`, `.append()`, looping over items, `len()`)
- [x] **Lesson 9:** Tuples `()` and Sets `{}` (when to use them)
- [x] **Lesson 10:** Dictionaries (`{key: value}`, reading/adding/updating, `.items()`, `.get()`)

### Stage 3 — Reading Everyday Python
- [x] **Lesson 11:** List & dict comprehensions (the one-liners Copilot loves)
- [x] **Lesson 12:** Error handling (`try / except / finally`)
- [x] **Lesson 13:** Reading & writing files and JSON (`with open(...)`)
- [x] **Lesson 14:** `None` and truthy/falsy values + `==` vs `is` (common surprises)

### Stage 4 — Bigger Building Blocks
- [x] **Lesson 15:** Classes & objects (`class`, `__init__`, `self`, methods, `@dataclass`)
- [x] **Lesson 16:** `*args`, `**kwargs`, and simple decorators (`@something`)
- [x] **Lesson 17:** Type hints (`name: str`, `age: int`), project layout (`__main__`, `venv`, `pip`, `pyproject.toml`)
- [x] **Lesson 17B:** Hands-on `.venv`, package (`__init__.py`), cross-folder imports & `pyproject.toml`
- [x] **Lesson 18:** Mini-project: read, debug, and rewrite a real work-style Python file without Copilot

### Stage 5 — Real-World Production Python
- [x] **Lesson 19:** `pytest` (Python's JUnit: `assert`, `pytest.raises`, `@pytest.mark.parametrize`, fixtures)
- [x] **Lesson 20:** Everyday Standard Library (`datetime`, `Counter`, `defaultdict`, `Decimal`, `logging`, `re`)
- [x] **Lesson 21:** `async` / `await` & `asyncio` *(learn before FastAPI!)*
- [x] **Lesson 22:** Pydantic (request/response DTOs & runtime validation — like Jackson + `@Valid`)
- [x] **Lesson 23:** FastAPI + `uv` (routes, path/query params, `HTTPException`, `Depends`, `uv add`/`uv run`, testing with `pytest` + `TestClient`)

---

## Java ↔ Python Quick Glance (Only the Essentials)

| Java | Python |
|---|---|
| `System.out.println("hi");` | `print("hi")` |
| `// comment` | `# comment` |
| `String name = "Vikas";` | `name = "Vikas"` |
| `int age = 32;` | `age = 32` |
| `boolean active = true;` | `active = True` *(capital T/F)* |
| `{ ... }` curly braces | Indentation (4 spaces) + `:` |
| Semicolons `;` | None needed |

---

## Java ↔ Python Prebuilt Types & Standard Library (Rosetta Stone)

**1. Always Available (no `import` needed — like `java.lang.*`):**

| Java | Python | Quick Example |
|---|---|---|
| `String` | `str` | `"hello"` |
| `int` / `long` / `BigInteger` | `int` | `42` *(arbitrary size — no overflow!)* |
| `double` | `float` | `3.14` |
| `boolean` | `bool` | `True` / `False` |
| `null` | `None` | `x = None` |
| `ArrayList<T>` | `list` | `[1, 2, 3]` |
| `List.of(...)` (fixed) | `tuple` | `(1, 2, 3)` |
| `HashMap` / `LinkedHashMap` | `dict` | `{"a": 1}` *(keeps insertion order!)* |
| `HashSet<T>` | `set` | `{1, 2, 3}` *(empty is `set()`)* |
| `Set.of(...)` (immutable) | `frozenset` | `frozenset({1, 2})` |
| `byte[]` | `bytes` | `b"hello"` |

**Where do `len()`, `sorted()`, `print()`, `sum()`, `type()` come from?**
- They live in Python's **`builtins`** module, which Python **automatically loads in every file** — just like Java automatically imports `java.lang.*`!
- To see all of them: `python3 -c "import builtins; print(dir(builtins))"`.
- **Why `len(x)` instead of `x.length()`?** Under the hood, `len(x)` calls `x.__len__()`. It gives one consistent function across everything — unlike Java's `arr.length` vs `str.length()` vs `list.size()`!
- **Top built-in functions you'll see daily:**
  - **Inspect & output:** `print()`, `type()`, `isinstance()`, `dir()`, `help()`, `id()`
  - **Size & math:** `len()`, `sum()`, `min()`, `max()`, `abs()`, `round()`
  - **Convert / construct:** `int()`, `float()`, `str()`, `bool()`, `list()`, `tuple()`, `set()`, `dict()`
  - **Loop & sort:** `range()`, `enumerate()`, `zip()`, `sorted()`, `reversed()`, `any()`, `all()`
  - *(Note: that's why you shouldn't name variables `sum`, `list`, `dict`, `id`, or `type` — you'd shadow the built-in!)*

**2. Everyday Standard Library Modules (built in — just `import`):**

| Java | Python Module / Class | What it does |
|---|---|---|
| `LocalDate` | `datetime.date` | Date without time (`date.today()`) |
| `LocalTime` | `datetime.time` | Time without date |
| `LocalDateTime` | `datetime.datetime` | Date + time (`datetime.now()`) |
| `Duration` / `Period` | `datetime.timedelta` | Time differences (`timedelta(days=7)`) |
| `ZoneId` | `zoneinfo.ZoneInfo` | Timezones (`ZoneInfo("Asia/Kolkata")`) |
| `BigDecimal` | `decimal.Decimal` | Exact decimal math (use for money!) |
| `UUID` | `uuid.uuid4()` | Generate UUIDs |
| `Enum` | `enum.Enum` | Enums |
| `record` / Lombok `@Data` | `dataclasses.dataclass` | Data holder with `__init__`, `__repr__`, `__eq__` |
| `ArrayDeque` | `collections.deque` | Fast double-ended queue |
| *(manual count map)* | `collections.Counter` | Instant frequency counter (`Counter(words)`) |
| `computeIfAbsent` map | `collections.defaultdict` | Dict with auto-default factory (`defaultdict(list)`) |
| `Files` / `Path` | `pathlib.Path` + `shutil` | Paths, read/write, copy/delete folders |
| `Jackson` / `Gson` | `json` | Built-in JSON parse/serialize |
| `Pattern` / `Matcher` | `re` | Regex (`re.search`, `re.findall`, `re.sub`) |
| `SLF4J` / `Log4j` | `logging` | Structured logging (`INFO`, `WARNING`, `ERROR`) |
| `System.getenv()` | `os.environ` / `os.getenv()` | Environment variables |
| `ExecutorService` | `concurrent.futures.ThreadPoolExecutor` | Thread/process pools |
| `Math` | `math` | `sqrt`, `ceil`, `floor`, `pi` |
| `Random` | `random` | `randint`, `choice`, `shuffle` |
| `Optional<T>` | `X \| None` (type hint) | Nullable return type |
| `interface` | `abc.ABC` / `typing.Protocol` | Abstract base class / structural interface |
| `String.csv` / OpenCSV | `csv` | Read/write CSV files |
| `ProcessBuilder` | `subprocess.run()` | Run shell commands |
| `HttpClient` | `urllib.request` *(orgs usually install `requests` or `httpx`)* | HTTP calls |

---

## Revision Notes

### Intro — What is Python, Java vs Python & When to Use It

**What is Python?**
- A **high-level, general-purpose programming language** designed to read almost like plain English.
- Minimal boilerplate: no required class wrapper, no semicolons, no curly braces, no explicit types required.
- Just like Java runs on the **JVM**, Python runs on the **Python interpreter** (`python3` on your machine).

**How is Python different from Java?**

| Feature | Java | Python |
|---|---|---|
| **Code style** | Strict, verbose (`{ }`, `;`, classes required) | Short, clean (indentation defines blocks) |
| **How it runs** | Compiled to `.class` bytecode, then run on JVM | Interpreted directly line by line from `.py` files |
| **Types** | **Statically typed** (`int age = 32;`, checked at compile time) | **Dynamically typed** (`age = 32`, type determined at runtime) |
| **Speed** | Very fast (JVM + JIT optimization) | Slower raw execution (heavy libs like NumPy use C/C++ underneath) |
| **OOP** | Everything *must* live inside a class | Supports OOP, **plus** plain scripts & standalone functions |
| **Errors** | Many bugs caught at compile time | Type/name errors often show up only when that line runs |

**Hello World comparison:**
```java
// Java
public class Main {
    public static void main(String[] args) {
        System.out.println("Hello");
    }
}
```
```python
# Python
print("Hello")
```

**When to use Python vs Java:**
- **Use Python when:**
  - Development speed matters more than raw CPU speed (less boilerplate).
  - **Data, AI & ML** (pandas, NumPy, PyTorch, LangChain, notebooks).
  - **Automation, scripts & glue code** (AWS Lambdas, CI/CD, CSV/JSON/file processing).
  - **Lightweight APIs & prototypes** (FastAPI, Flask, Django).
- **Stick with Java when:**
  - Large, long-lived enterprise systems benefiting from compile-time safety & refactoring tools.
  - High-throughput / low-latency backends (payments, trading, heavy concurrency).
  - Android apps (Java/Kotlin) and Spring Boot ecosystems.

> **Mental model:** Java = **cargo truck** (strict, heavy, reliable for huge enterprise loads). Python = **Swiss Army knife** (light, fast to write, ideal for scripts, quick APIs, and AI/data).

---

## Side Notes (Outside Lessons)

- **`python3` vs `python`:** Historically, macOS/Linux mapped `python` to Python 2 and `python3` to Python 3. Even though Python 2 is retired, Homebrew/macOS still exposes `python3` only. On this Mac, `python3` → `/opt/homebrew/bin/python3` (Python 3.14.7), and `python` is not found. (`python` usually works on Windows, inside a `venv`, or with a shell alias.)
- **`-m` flag (e.g. `python3 -m venv .venv`):** Stands for **"module"** — tells Python to run a module by name as a script using *that exact* Python interpreter. That's why `python3 -m pip` / `python3 -m pytest` are safer than bare `pip` / `pytest`.
- **PEP 8:** Python's official **style guide** (*Python Enhancement Proposal #8*) — like Google Java Style Guide / Checkstyle. It only affects formatting/readability, not behavior. You don't need to memorize it now; tools like `ruff` or `black` auto-format it for you.
- **Method `()` vs Property (no `()`):**
  - **Property (no `()`):** Usually a **noun** / simple data already on the object (`p.name`, `p.stem`, `p.suffix`, `p.parent`).
  - **Method (with `()`):** Usually a **verb / action**, or something doing real work like checking the disk/OS (`p.exists()`, `p.is_file()`, `p.read_text()`, `p.glob(...)`).
  - **Fast error clues:** Forgot `()` → `<bound method ...>`. Added extra `()` → `TypeError: ... is not callable`. You can also check `callable(obj.attr)` or look at IDE autocomplete icons!
- **`[]` vs `.get()` across collections:**

  | Collection | `[]` access | `.get()` method | Notes |
  |---|---|---|---|
  | `list` / `tuple` | ✅ `items[0]` (by index; `IndexError` if out of range) | ❌ None | Ordered sequence — access by position |
  | `set` | ❌ None (`TypeError`) | ❌ None | Unordered — check membership with `x in s` |
  | `dict` | ✅ `d["k"]` (`KeyError` if missing) | ✅ `d.get("k", default)` | Use `d["k"]` when key **must** exist; `.get()` when it's **optional** |
- **`lambda`:** One-line anonymous function (like Java `x -> x * 2`), e.g. `users.sort(key=lambda u: u["age"])`. Mostly used for quick sorting/key functions.
- **Operators vs methods (`today + timedelta(days=7)` vs Java's `today.plusDays(7)`):** Python supports **operator overloading** (`+` actually calls `__add__` under the hood!). Rule of thumb: **math, comparison, membership, and size** use operators/built-ins (`+`, `-`, `==`, `<`, `in`, `len()`); **actions/mutations/formatting** use methods (`.append()`, `.strip()`, `.strftime()`).
- **`global` keyword:** Reading a module-level variable inside a function works automatically, and mutating a dict/list (`tasks[1] = ...`) works too. **Only** *reassigning* it (`next_id += 1`) requires `global next_id` inside the function so Python updates the outer variable instead of creating a new local one (avoiding `UnboundLocalError`). *(In real FastAPI apps, use a DB/service class instead of `global`!)*
- **No Java compiler? How Python teams catch bugs before prod:**
  - True **syntax errors** (e.g. missing `:`) fail at file load/import before line 1 runs.
  - **Type / attribute / branch bugs** (like `list[tasks.values]` inside an untested `if`) *can* slip into prod unless you run:
    1. **`ruff`** (linter/formatter, by the `uv` team) — catches unused imports, bare `except:`, undefined names.
    2. **`mypy` / `pyright`** (static type checker) — closest thing to `javac`; catches bad types, missing `()`, and `None` bugs before running!
    3. **`pytest`** — exercises every branch (`if` and `else`) in CI.

---

### Lesson 1 — `print()`, Comments, Variables, Basic Types & f-strings

```python
# This is a comment (like // in Java)

name = "Vikas"       # str   (text)
age = 32             # int   (whole number)
height = 5.8         # float (decimal)
likes_java = True    # bool  (capital True or False)

print(name)
print(f"Hi, I am {name} and I am {age} years old.")  # f-string
print(type(age))     # <class 'int'>
```

**Key takeaways:**
1. No semicolons `;`, and no type declaration before variable names.
2. Booleans are capitalized: `True` / `False` (not `true` / `false`).
3. Put `f` before quotes (`f"..."`) to embed variables inside `{}`.
4. `type(x)` prints the runtime data type of `x`.

---

### Lesson 2 — Basic Operators

**Arithmetic:**
```python
a = 10
b = 3

print(a + b)   # 13
print(a - b)   # 7
print(a * b)   # 30
print(a / b)   # 3.3333...  (always returns a float! Unlike Java int/int)
print(a // b)  # 3          (floor / integer division)
print(a % b)   # 1          (remainder)
print(a ** b)  # 1000       (power — instead of Math.pow)
```

**Comparison (always returns `True` or `False`):**
- `==` (equal), `!=` (not equal), `>`, `<`, `>=`, `<=`

**Logical (plain English words instead of Java symbols):**

| Java | Python |
|---|---|
| `&&` | `and` |
| `\|\|` | `or` |
| `!` | `not` |

**Shortcut update operators:** `+=`, `-=`, `*=` work just like Java. *(Note: Python does NOT have `++` or `--` — write `count += 1`. Also, `a and b` returns the actual value `a` if falsy, else `b` — not always `True`/`False`!)*

---

### Lesson 3 — Conditions (`if`, `elif`, `else`) & Indentation

```python
score = 75

if score >= 90:
    print("Grade A")
elif score >= 60:
    print("Grade B")
else:
    print("Fail")
```

**Differences from Java:**
1. **No parentheses** `()` needed around the condition.
2. **Colon `:`** at the end of `if`, `elif`, `else` lines.
3. **No curly braces `{}`** — code inside each block is **indented by 4 spaces**.
4. `else if` in Java is shortened to **`elif`** in Python.

---

### Lesson 4 — Loops (`for`, `range()`, `while`, `break`, `continue`)

**`for` loop with `range()` (instead of Java's `for (int i = 0; i < 5; i++)`):**
```python
for i in range(5):         # 0, 1, 2, 3, 4  (stops BEFORE 5)
    print(i)

for i in range(1, 6):      # 1, 2, 3, 4, 5  (start inclusive, end exclusive)
    print(i)

for i in range(0, 10, 2):  # 0, 2, 4, 6, 8  (step of 2)
    print(i)
```

**`while` loop:**
```python
count = 0
while count < 3:
    print(count)
    count += 1
```

**`break` and `continue`:** Work the exact same way as Java (`break` exits the loop; `continue` skips to the next iteration).

---

### Lesson 5 — Functions (`def`, parameters, `return`, default values)

In Java, methods must live inside a class. In Python, you can write standalone functions anywhere using `def`:

```python
def greet(name="World"):       # default value if caller passes nothing
    return f"Hello, {name}!"

print(greet("Vikas"))          # Hello, Vikas!
print(greet())                 # Hello, World!
```

**Key points:**
1. Starts with `def`, ends the header line with `:`, body is indented 4 spaces.
2. No return type or parameter types required.
3. A function without `return` automatically returns `None` (like `void` in Java).
4. You can pass arguments by name (**keyword arguments**): `greet(name="Vikas")`.
   - With multiple defaults, keyword arguments let you **skip any default you want**:
     ```python
     def greet(name, greeting="Hello", company="Google"):
         return f"{greeting}, {name} from {company}!"

     greet("Vikas")                           # uses both defaults
     greet("Vikas", "Hi")                     # overrides greeting, keeps company
     greet("Vikas", "Hi", "Meta")             # overrides both by position
     greet("Vikas", company="Meta")           # skips greeting, overrides company!
     greet(company="Meta", name="Vikas")      # any order when named
     ```
   - **2 rules:** (a) in `def`, parameters *without* defaults must come before parameters *with* defaults; (b) in a call, positional arguments must come before keyword arguments (`greet(company="Meta", "Vikas")` is a syntax error).
   - **Passing `None` does NOT use the default!** `greet("Vikas", None, "Meta")` literally passes `None` (`"None, Vikas from Meta!"`). To keep a default, omit it and use keyword arguments. *(If you want `None` to fall back to a default, handle it inside the function: `if greeting is None: greeting = "Hello"`.)*
5. Avoid naming variables after built-in functions like `sum` (use `total` instead).

---

### Lesson 6 — Imports

There are 3 common ways to import code in Python (like `import` in Java, except you can also import individual functions directly):

```python
# 1. Import the whole module
import math
print(math.sqrt(16))           # 4.0

# 2. Import only what you need
from math import sqrt, pi
print(sqrt(25))                # 5.0
print(pi)                      # 3.14159...

# 3. Import with an alias (short nickname)
import datetime as dt
print(dt.date.today())
```

**Importing your own file:**
If `helper.py` is in the same folder with a function `say_hi()`:
```python
from helper import say_hi
say_hi()
```
*(Don't name your own files after standard library modules like `math.py` or `random.py` — it will shadow the real one!)*

*(Watch out: importing a file **runs all top-level code** inside it! Even `from ex05_functions import factorial` executes the whole `ex05_functions.py` top to bottom first, then hands you `factorial`. Unlike Java, importing doesn't skip `main()` — Python has no automatic `main()`!)*

**How to prevent that (`if __name__ == "__main__":`):**
```python
if __name__ == "__main__":
    print(add(10, 25))   # runs ONLY when executed directly, NOT when imported!
```
- Run `python3 ex05_functions.py` → `__name__` is `"__main__"` → block **runs**.
- Import from another file → `__name__` is `"ex05_functions"` → block is **skipped**.

*(Quick detail: `random.randint(a, b)` is inclusive on **both** ends, unlike `range()`.)*

---

### Lesson 7 — Strings (Indexing, Slicing & Common Methods)

Strings in Python work like immutable sequences of characters (just like Java `String` is immutable, except you can index & slice them directly with `[]`):

```python
text = "  Hello Python  "

print(text[2])           # 'H' (0-based index)
print(text[-1])          # ' ' (negative index counts from the end!)
print(len(text))         # length (instead of text.length())

clean = text.strip()     # "Hello Python"  (removes leading/trailing spaces)
print(clean.lower())     # "hello python"
print(clean.upper())     # "HELLO PYTHON"
print(clean[0:5])        # "Hello"  (slice: start inclusive, stop exclusive)
print(clean[::-1])       # "nohtyP olleH" (reverse string!)
print(clean.replace("Python", "Java"))   # "Hello Java"

words = clean.split(" ")      # ["Hello", "Python"]  (string -> list)
print("-".join(words))        # "Hello-Python"       (list -> string)
print("Py" in clean)          # True  (substring check — like .contains())
```

---

### Lesson 8 — Lists (`[]`)

Think of a Python `list` like Java's `ArrayList`, except with way less syntax (and it can mix types if needed, though usually you keep one type):

```python
fruits = ["apple", "banana", "cherry"]

print(fruits[0])          # "apple"   (first item)
print(fruits[-1])         # "cherry"  (last item)
print(len(fruits))        # 3         (instead of .size())

fruits.append("mango")    # adds to the end (like .add())
fruits.remove("banana")   # removes first matching value
last = fruits.pop()       # removes & returns the last item (or pop(index))

print("apple" in fruits)  # True  (like .contains())

for fruit in fruits:      # clean loop — no index variable needed!
    print(fruit)

nums = [5, 2, 9, 1]
nums.sort()               # sorts in place & returns None! (like Java's void Collections.sort)
sorted_nums = sorted(nums)  # returns a NEW sorted list, leaves original unchanged
print(sum(nums))          # 17 (also min(nums), max(nums); average = sum(nums) / len(nums))
```

**Classic Python gotcha:** `print(scores.sort())` prints `None`! Call `scores.sort()` first, then `print(scores)` — OR use `print(sorted(scores))`.

---

### Lesson 9 — Tuples `()` and Sets `{}`

**Tuple `()` — a locked (immutable) list:**
```python
point = (10, 20)         # cannot add, remove, or change items!
print(point[0])          # 10

x, y = point             # unpacking — super common in Python!
print(x, y)              # 10 20

single = (5,)            # note the trailing comma for a 1-item tuple!
```
*Use a tuple when data shouldn't change (coordinates, RGB colors, returning multiple values from a function).*

**Set `{}` — like Java's `HashSet` (unique values, no guaranteed order):**
```python
nums = {1, 2, 2, 3, 3}   # duplicates automatically removed -> {1, 2, 3}
empty = set()            # MUST use set(), NOT {} (that's an empty dict!)

nums.add(4)
nums.remove(2)
print(3 in nums)         # True  (very fast lookup!)

a = {1, 2, 3}
b = {3, 4, 5}
print(a | b)             # union:        {1, 2, 3, 4, 5}
print(a & b)             # intersection: {3}
print(a - b)             # difference:   {1, 2}
```

---

### Lesson 10 — Dictionaries (`{key: value}`)

Think of a Python `dict` like Java's `HashMap` (except it preserves insertion order, and you use `{}` directly):

```python
user = {
    "name": "Vikas",
    "age": 33,
    "city": "Bengaluru",
}

print(user["name"])               # "Vikas" (crashes with KeyError if missing!)
print(user.get("role", "dev"))    # "dev"   (safe lookup with default value)

user["age"] = 34                  # update existing key
user["role"] = "engineer"         # add new key
del user["city"]                  # delete a key

print("name" in user)             # True (checks KEYS, not values!)

for key, value in user.items():   # clean loop over key & value (unpacking!)
    print(f"{key}: {value}")
```

*(Also handy: `user.keys()` and `user.values()`. Empty dict is `{}` or `dict()` — NOT `map()`, which is a different built-in function. No `.put()` method — assign directly with `d[key] = value`.)*

**Classic word-counter pattern:**
```python
count = {}
for word in words:
    count[word] = count.get(word, 0) + 1
```

---

### Lesson 11 — List & Dict Comprehensions *(the one-liners Copilot loves!)*

A comprehension is just a compact `for` loop inside `[]` or `{}` (like a short Java Stream `.filter().map().toList()`):

**Normal loop vs List comprehension:**
```python
nums = [1, 2, 3, 4, 5]

# Normal loop:
squares = []
for n in nums:
    squares.append(n * n)

# List comprehension (same result, 1 line!):
squares = [n * n for n in nums]                 # [1, 4, 9, 16, 25]

# With a filter condition at the end:
evens = [n for n in nums if n % 2 == 0]         # [2, 4]
```

**Dict comprehension (same idea with `key: value` inside `{}`):**
```python
word_lengths = {w: len(w) for w in ["hi", "python"]}   # {"hi": 2, "python": 6}
```

**How to read ANY comprehension:** Read it in **English** as:
`[ <what to keep/compute>  for <item> in <collection>  if <condition> ]`

---

### Lesson 12 — Error Handling (`try / except / else / finally` & `raise`)

Same idea as Java's `try / catch / finally` + `throw`, just renamed:

| Java | Python |
|---|---|
| `catch (Exception e)` | `except Exception as e:` |
| `finally` | `finally:` |
| `throw new ValueError(...)` | `raise ValueError(...)` |
| *(no equivalent)* | `else:` (runs only if **no** error occurred) |

```python
try:
    result = 10 / int(user_input)
except ZeroDivisionError:
    print("Cannot divide by zero!")
except ValueError as e:
    print(f"Invalid number: {e}")
else:
    print(f"Result is {result}")      # runs ONLY if try succeeded
finally:
    print("Done!")                    # ALWAYS runs (even if error happened)
```

**Raising your own error:**
```python
if age < 0:
    raise ValueError("Age cannot be negative")
```
*(Avoid bare `except:` — always catch specific exception types like `ValueError`, `KeyError`, `ZeroDivisionError`, etc., so bugs aren't silently hidden.)*

**Why `else:` instead of putting code inside `try` or after `try/except`?**
- **Inside `try`:** Runs only on success, *but* any bug inside that extra code gets accidentally caught by `except`.
- **After `try/except`:** Runs *even if an error happened* (unless `except` returned early) — risking `NameError` if `result` was never created.
- **In `else:`:** Runs *only* when `try` succeeded, and is *not* wrapped by `except` (cleanest separation!).

**Two styles you'll see in real code (`LBYL` vs `EAFP`):**
- **LBYL ("Look Before You Leap"):** Check first (`if b == 0:`) — very common in Java.
- **EAFP ("Easier to Ask Forgiveness than Permission"):** Just run it inside `try:` and handle the error in `except ZeroDivisionError:` — very common in Python for files, dicts, and parsing like `int(text)`.

---

### Lesson 13 — Reading & Writing Files and JSON (`with open(...)`)

In Python, `with open(...)` is like Java's **`try-with-resources`** — it **automatically closes the file** even if an error happens!

**Text files:**
```python
# Write ("w" creates or overwrites the file)
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("Hello Python!\n")
    f.write("Line 2\n")

# Append ("a" adds to the end without erasing)
with open("notes.txt", "a", encoding="utf-8") as f:
    f.write("Line 3\n")

# Read ("r" is the default mode)
with open("notes.txt", "r", encoding="utf-8") as f:
    content = f.read()           # whole file as one string

with open("notes.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()        # list of lines (each still ends with '\n'!)

with open("notes.txt", "r", encoding="utf-8") as f:
    for line in f:               # best for LARGE files (reads one line at a time)
        print(line.strip())
```

**Modern file paths with `pathlib.Path` (like Java's `Path` / `Files`):**
```python
from pathlib import Path

p = Path("data") / "notes.txt"          # builds "data/notes.txt" safely on any OS

p.parent.mkdir(parents=True, exist_ok=True)  # create folders if missing (like mkdir -p)
p.write_text("hello\n", encoding="utf-8")    # quick write shortcut
text = p.read_text(encoding="utf-8")         # quick read shortcut

print(p.exists())       # True / False
print(p.is_file())      # True if it's a file (also .is_dir())
print(p.name)           # "notes.txt"
print(p.stem)           # "notes"     (filename without extension)
print(p.suffix)         # ".txt"      (extension)

# List all .py files in current folder:
for file in Path(".").glob("*.py"):
    print(file.name)

# Delete a file without crashing if it doesn't exist:
p.unlink(missing_ok=True)
```

**Handling missing files:**
```python
try:
    with open("missing.txt", "r", encoding="utf-8") as f:
        print(f.read())
except FileNotFoundError:
    print("File does not exist!")
```

**JSON (built-in `json` module — no Jackson/Gson needed!):**
```python
import json

user = {"name": "Vikas", "years": 9, "active": True}

# Python dict -> JSON file
with open("user.json", "w", encoding="utf-8") as f:
    json.dump(user, f, indent=2)

# JSON file -> Python dict
with open("user.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)

# String versions (extra "s" stands for string):
json_str = json.dumps(user, indent=2)   # dict -> JSON string
back = json.loads(json_str)             # JSON string -> dict

# Safe nested lookup (super common with API responses):
city = loaded.get("address", {}).get("city", "Unknown")

# Catching broken / invalid JSON:
try:
    data = json.loads("{bad json")
except json.JSONDecodeError:
    print("Invalid JSON!")

# Update a JSON file (read -> modify -> write back):
with open("user.json", "r", encoding="utf-8") as f:
    data = json.load(f)
data["years"] += 1
with open("user.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)
```

**Quick cheat sheet — `dump` vs `dumps`, `load` vs `loads`:**
- No `s` (`dump` / `load`) → works with a **file** object (`f`).
- With `s` (`dumps` / `loads`) → works with a **string**.

---

### Lesson 14 — `None`, Truthy / Falsy Values & `==` vs `is`

Three of the most important differences from Java:

**1. `==` vs `is` (OPPOSITE of Java!):**

| Check | Java | Python |
|---|---|---|
| Same **value** (equals) | `a.equals(b)` | `a == b` |
| Same **object in memory** (identity) | `a == b` | `a is b` |

```python
a = [1, 2, 3]
b = [1, 2, 3]

print(a == b)     # True   (same values!)
print(a is b)     # False  (two different list objects in memory)
```

**2. Checking `None`:**
Always use **`is None`** or **`is not None`** (never `== None`).
```python
user = None
if user is None:
    print("No user")
```

**3. Truthy vs Falsy values (used inside `if`):**
In Python, these values automatically count as **`False`** in an `if`:
- `False`, `None`
- `0`, `0.0`
- Empty collections/text: `""`, `[]`, `()`, `{}`, `set()`

Everything else (non-empty string/list/dict, non-zero number) counts as **`True`**.
```python
items = []
if not items:          # Pythonic! (instead of len(items) == 0)
    print("List is empty")
```
**Common bug to watch out for:**
```python
discount = 0
if discount:           # BUG! 0 is falsy, so discount = 0 is skipped!
    print(f"Discount: {discount}%")

if discount is not None:   # SAFE! prints "Discount: 0%"
    print(f"Discount: {discount}%")
```

**Golden rule — `if items:` vs `if x is not None:`:**
- `if items:` → Python's shortcut for Java's `items != null && !items.isEmpty()` (great for lists, dicts, strings).
- `if x is not None:` → use when `0`, `0.0`, `False`, or `""` are **valid values** that must NOT be skipped.
- *(Never write `x is []` — that compares memory identity to a brand-new list and is always `False`!)*

---

### Lesson 15 — Classes & Objects (`class`, `__init__`, `self`, `@dataclass`)

**1. Regular class (compared to Java):**
```python
class Person:
    def __init__(self, name, age):    # constructor (runs on Person("Vikas", 33))
        self.name = name              # `self` = Java's `this` (MUST be 1st parameter!)
        self.age = age

    def greet(self):
        return f"Hi, I am {self.name}"

p = Person("Vikas", 33)               # NO `new` keyword!
print(p.name)                         # Vikas
print(p.greet())                      # Hi, I am Vikas  (Python passes `self` automatically)
```

**Key differences from Java:**
1. **No `new` keyword** when creating an object: `Person("Vikas", 33)`.
2. The constructor is always named **`__init__`**.
3. **`self`** is Python's `this` — and you **must** write it as the first parameter of every instance method (Python fills it in automatically when you call `p.greet()`).
4. **No `private` / getters / setters boilerplate** — access `p.name` directly.
5. **Why `self`?** Python translates `account.deposit(500)` into `BankAccount.deposit(account, 500)` under the hood. Making `self` explicit also separates **instance fields** (`self.owner`) from **local variables** (`owner`) without needing to pre-declare fields like Java! *(Fun fact: `self` is just a convention, not a keyword.)*
6. **`__init__` is a real Python hook (NOT just a convention!):** Unlike `self`, Python specifically looks for the exact name `__init__` when creating an object. Methods with double underscores on both sides (`__init__`, `__repr__`, `__eq__`, `__str__`) are called **dunder methods** (*double underscore*) — hooks that Python calls automatically.

**2. Printable object (`__repr__` / `__str__` — like Java's `toString()`):**
Without them, `print(p)` prints `<Person object at 0x...>`.
- **`__repr__`:** For **developers / debugging** — unambiguous, detailed (e.g. `Book(title='Clean Code', ...)`). Used inside lists (`print([book1])`) and as the **fallback** if `__str__` is missing.
- **`__str__`:** For **end users / friendly display** — used by `print(obj)` and `str(obj)` (e.g. `Clean Code by Robert Martin`).
- *Rule of thumb:* If you only define one (or use `@dataclass`), use **`__repr__`**!

**3. `@dataclass` (like Java's `record` / Lombok `@Data` — Copilot loves this!):**
```python
from dataclasses import dataclass

@dataclass
class User:
    name: str
    age: int
    active: bool = True

u1 = User("Vikas", 33)
u2 = User("Vikas", 33)
print(u1)          # User(name='Vikas', age=33, active=True)  (auto __repr__!)
print(u1 == u2)    # True                                     (auto __eq__!)
```
*(One decorator auto-generates `__init__`, `__repr__`, and `__eq__`!)*

---

### Lesson 16 — `*args`, `**kwargs` & Decorators (`@something`)

**1. `*args` (variable positional arguments — like Java's `int... nums`):**
Packs any extra positional arguments into a **tuple** named `args`.
```python
def add_all(*args):
    return sum(args)

print(add_all(1, 2, 3))        # 6   (args is (1, 2, 3))
print(add_all(10, 20, 30, 40)) # 100
```

**2. `**kwargs` (variable keyword arguments — packs named args into a `dict`):**
```python
def show_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key} = {value}")

show_info(name="Vikas", role="dev")   # kwargs is {'name': 'Vikas', 'role': 'dev'}
```
*(Note: the words `args` and `kwargs` are conventions — it's the `*` and `**` symbols that do the work!)*

**3. Decorators (`@something` — like Java annotations, except they wrap a function!):**
In Python, functions can be **passed into** and **returned from** other functions. A decorator wraps a function to add behavior before/after it without editing the function itself:
```python
def log_call(func):
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}...")
        result = func(*args, **kwargs)
        print("Done!")
        return result
    return wrapper

@log_call
def say_hi(name):
    print(f"Hi, {name}!")

say_hi("Vikas")
# Calling say_hi...
# Hi, Vikas!
# Done!
```
**What `@log_call` really means:** Python literally rewrites it as `say_hi = log_call(say_hi)`.
*(Java `@Annotation` vs Python `@decorator`: visually both use `@`, and Spring AOP annotations like `@Transactional` have a similar *goal*, **but** a Java annotation is passive metadata until a framework/compiler reads it. A Python decorator is active code that runs immediately to wrap/replace the function — no framework needed!)*

**Decorators — what is FIXED vs what you can rename:**

| Part | Can you change it? | Rule |
|---|---|---|
| Outer function name (`announce`) | Yes | Becomes the `@name` you use |
| Outer parameter (`func`) | Yes (`fn`, `f`, etc.) | Must take **exactly 1 parameter** (the decorated function) |
| Inner function name (`wrapper`) | Yes | Must match what you `return` at the bottom |
| Inner params (`*args, **kwargs`) | Yes (keep `*` and `**`) | Use `*args, **kwargs` to accept *any* function's args |
| `return wrapper` (no `()`) | Structure is **fixed** | Must return the function itself, **not** call it |
| `@announce` | Must match outer name | Literally does `add = announce(add)` |

**Packing vs Unpacking with `*` / `**`:**
- In `def wrapper(*args, **kwargs):` → **packs** incoming args into a tuple & dict.
- In `func(*args, **kwargs)` → **unpacks** that tuple & dict back into normal arguments!

---

### Lesson 17 — Type Hints & Real-World Project Layout

**1. Type hints (modern Python 3.10+ syntax):**
```python
def greet(name: str, times: int = 1) -> str:
    return (f"Hi {name}! " * times).strip()

scores: list[int] = [90, 85, 88]
user: dict[str, str] = {"name": "Vikas"}

def find_user(user_id: int) -> str | None:   # might return str OR None (like Optional)
    return None
```
*(Remember **`param: str | None = None`**: `| None` means `None` is an allowed value; `= None` makes the argument **optional** so callers can skip it — applies in plain Python, Pydantic, AND FastAPI!)*
**BIG difference from Java:** Type hints are **NOT enforced at runtime!**
Python happily runs `greet(123)` without crashing. Type hints exist for:
- **Readability** (huge help when reading Copilot code!)
- **IDE autocomplete** (VS Code / PyCharm)
- **External checkers** like `mypy` / `pyright` (and runtime validators like **Pydantic** in FastAPI)

**2. Real-world Python project layout (Java ↔ Python):**

| Java | Python | Purpose |
|---|---|---|
| `pom.xml` / `build.gradle` | `pyproject.toml` (or older `requirements.txt`) | Project metadata & dependencies |
| `.m2` / Gradle deps | `.venv/` (virtual environment) | Isolated per-project Python + installed packages |
| `mvn install` | `pip install -r requirements.txt` or `uv sync` | Install dependencies |
| `public static void main` | `if __name__ == "__main__":` | Entry point when file is run directly (skipped on import!) |
| Java package folder | Folder with `__init__.py` | Python package (so you can `from pkg.mod import fn`) |

**Creating & activating a virtual environment (`venv`):**
```bash
python3 -m venv .venv          # create isolated env
source .venv/bin/activate      # activate it (macOS/Linux) — now `python` works!
pip install requests           # install into .venv only
deactivate                     # exit .venv
```

---

### Lesson 18 — Capstone: Read & Debug a Real Work-Style Python File
Put **Lessons 1–17** together inside `ex18_capstone.py`: read every line of a Copilot-style user-report script (with `@dataclass`, `@decorator`, comprehensions, `json`, `pathlib`, type hints, and `__main__`), find and fix all **5 classic bugs**, and verify the output matches the expected report!

---

### Lesson 19 — `pytest` (Python's JUnit)

Install inside your active `.venv`:
```bash
python -m pip install pytest
python -m pytest              # auto-discovers all test_*.py files & test_* functions!
```

**JUnit ↔ `pytest` Cheat Sheet:**

| JUnit (Java) | `pytest` (Python) |
|---|---|
| `@Test void testAdd()` | `def test_add():` *(just start with `test_`!)* |
| `assertEquals(4, add(2, 2))` | `assert add(2, 2) == 4` *(plain `assert`!)* |
| `assertThrows(ValueError.class, ...)` | `with pytest.raises(ValueError): ...` |
| `@ParameterizedTest` + `@CsvSource` | `@pytest.mark.parametrize("a, b", [(1, 2), (3, 6)])` |
| `@BeforeEach` setup | `@pytest.fixture` (passed by parameter name!) |

**Examples:**
```python
import pytest

def test_basic():
    assert 2 + 2 == 4

def test_error():
    with pytest.raises(ValueError):
        int("abc")

@pytest.mark.parametrize("n, expected", [(2, 4), (5, 10), (0, 0)])
def test_double(n, expected):
    assert n * 2 == expected

@pytest.fixture
def sample_users():
    return {"vikas": "v@example.com"}

def test_find_email(sample_users):      # pytest injects the fixture by name!
    assert sample_users.get("vikas") == "v@example.com"
```
*(No test class required! Just name files `test_*.py` and functions `test_*`.)*
*(Watch out: forgetting `assert` — e.g. `average(nums) == expected` — creates a **fake green test** that passes silently!)*

---

### Lesson 20 — Everyday Standard Library *(No `pip install` needed!)*

**1. `datetime` (like Java's `java.time`):**
```python
from datetime import date, datetime, timedelta

today = date.today()                          # LocalDate.now()
now = datetime.now()                          # LocalDateTime.now()
next_week = today + timedelta(days=7)         # today.plusDays(7)
print(now.strftime("%Y-%m-%d %H:%M"))         # format -> string
parsed = datetime.strptime("2026-12-29", "%Y-%m-%d")  # string -> datetime
```

**2. `collections` — `Counter` & `defaultdict`:**
```python
from collections import Counter, defaultdict

counts = Counter(["python", "java", "python"])  # Counter({'python': 2, 'java': 1})
print(counts.most_common(1))                    # [('python', 2)]

groups = defaultdict(list)       # like Java's computeIfAbsent(k, _ -> new ArrayList<>())
groups["backend"].append("java")
groups["backend"].append("python")
```

**3. `decimal.Decimal` (like Java's `BigDecimal` — ALWAYS use for money!):**
```python
from decimal import Decimal

print(0.1 + 0.2)                          # 0.30000000000000004 (float rounding bug!)
print(Decimal("0.1") + Decimal("0.2"))    # 0.3  (ALWAYS pass strings, not floats!)
```

**4. `logging` (like SLF4J / Log4j — use instead of `print` in production):**
```python
import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger(__name__)
logger.info("Server started")
logger.warning("Low disk space")
logger.error("Request failed")
```

**5. `re` (regex — like Java's `Pattern` / `Matcher`):**
```python
import re

emails = re.findall(r"\S+@\S+", "Contact a@b.com or c@d.org")  # ['a@b.com', 'c@d.org']
masked = re.sub(r"\d", "*", "OTP: 4829")                       # 'OTP: ****'
```
*(Put `r"..."` raw string prefix before regex patterns so `\d`, `\s`, `\S` aren't treated as escape characters!)*

---

### Lesson 21 — `async` / `await` & `asyncio` Deep Dive *(Core Prerequisite for FastAPI & Office Code!)*

**Scenario #1 — The Pain (Sync / No Async) & Why Not Just Threads?**
- **What:** Calling independent slow I/O operations one after another in regular Python (no `async`).
- **Why:** Shows the waste — 3 independent 1s API calls take **3.00s** instead of **1.00s**, and throwing thousands of OS threads at I/O wastes RAM & hits thread/context-switch overhead (plus Python's **GIL** stops threads from speeding up CPU work, unlike Java).
- **How:** Just write normal `def` + `time.sleep(1)` (or `requests.get()`) sequentially and measure with `time.perf_counter()` to feel the pain first.
```python
import time

def fetch_api(name: str) -> str:
    print(f"Start {name}")
    time.sleep(1)          # simulates waiting for HTTP / DB
    print(f"Done {name}")
    return f"{name} data"

start = time.perf_counter()
r1 = fetch_api("users")
r2 = fetch_api("orders")
r3 = fetch_api("payments")
print(f"Elapsed: {time.perf_counter() - start:.2f}s")
# Output: Start users -> Done users -> Start orders -> Done orders -> Start payments -> Done payments (3.00s!)
```
- **The Mental Model (Java → Python):**
  - Imagine a **single waiter (1 thread = the event loop)** serving 10 tables.
  - **Sync:** Waiter stands frozen outside the kitchen for 3s on Table 1 before going to Table 2.
  - **Async:** Waiter drops Order 1 at the kitchen (**`await`**) and immediately takes Orders 2, 3, 4 while the kitchen cooks!
- **Python's GIL note:** Standard Python only lets **1 thread execute Python bytecode at a time** (GIL is released during I/O waits, NOT CPU loops — unlike Java). *(Python 3.13/3.14 added an optional free-threaded build without the GIL, though most orgs still run standard GIL Python.)*
- **When to use what:**

| Workload | Best Python Tool | Java Equivalent |
|---|---|---|
| **I/O-bound** (async HTTP, async DB, Redis, queues) | `asyncio` (`async`/`await`) | `CompletableFuture` / Netty / Virtual Threads |
| **I/O-bound with legacy blocking libs** (`requests`, `psycopg2`, `boto3`) | `asyncio.to_thread(...)` or `ThreadPoolExecutor` | `ExecutorService` thread pool |
| **CPU-bound** (image resize, heavy math, ML) | `ProcessPoolExecutor` | ForkJoinPool / parallel streams |

**Scenario #2 — First Win (`async` + `await` + `gather`) & Forgetting `await`:**
- **What:** Running multiple independent I/O calls concurrently on a single event loop thread.
- **Why:** Turns **3.00s → 1.00s** with almost zero extra memory — one thread handles thousands of simultaneous waits.
- **How:** Mark functions with `async def`, pause on non-blocking waits with `await`, run calls together with `await asyncio.gather(...)`, and start from sync code via `asyncio.run(main())`.
```python
import asyncio

async def fetch_user(user_id: int) -> dict:
    await asyncio.sleep(1)
    return {"id": user_id}

coro = fetch_user(1)      # DOES NOT RUN! Just creates a coroutine object (RuntimeWarning)

# Sequential (~2s): waits for u1 BEFORE starting u2
u1 = await fetch_user(1)
u2 = await fetch_user(2)

# Concurrent (~1s): starts BOTH together!
u1, u2 = await asyncio.gather(fetch_user(1), fetch_user(2))
```
- **Honest drawbacks of `async` / `await`:**
  - **Forgetting `await`:** returns a coroutine object without running it (`RuntimeWarning`).
  - **"Function coloring" (viral):** callers of an `async def` usually must become `async def` too.
  - **Single-threaded:** CPU-heavy loops still run 1 at a time and freeze the event loop.
  - **Harder debugging/stack traces** than straight-line sync code.

**Scenario #3 — The #1 Office Trap (Blocking Call Inside Async):**
- **What:** Calling a normal synchronous blocking function inside an `async def` function.
- **Why:** Because there's only **1 event loop thread**, a blocking call freezes **every** concurrent user/request on the server until it finishes (back to sequential 3s!).
- **How:** Never call `time.sleep(...)` or `requests.get(...)` directly inside `async def` — switch to async equivalents (`await asyncio.sleep(...)`, `httpx.AsyncClient`), or wrap with `asyncio.to_thread(...)` (Scenario #4).

**Scenario #4 — Calling Blocking Sync Code Safely (`asyncio.to_thread`):**
- **What:** Running a synchronous, blocking function in a background worker thread without freezing the event loop.
- **Why:** Many real-world org libraries (`requests`, `boto3`, older DB drivers) don't support `async`/`await` — calling them directly stalls the whole app.
- **How:** Pass the sync function (without calling it!) and its arguments to `await asyncio.to_thread(fn, arg1, arg2)`.
```python
import time

def legacy_blocking_call():
    time.sleep(1)                   # blocking! (like requests.get or boto3)
    return "legacy done"

# Runs in a background thread so the event loop stays responsive!
res = await asyncio.to_thread(legacy_blocking_call)
```

**Scenario #5 — One Failure Shouldn't Kill Everything (`return_exceptions=True`):**
- **What:** Collecting partial successes when one or more concurrent tasks raise an error.
- **Why:** By default, `asyncio.gather` immediately raises the first error — causing you to lose all successful results from the other APIs.
- **How:** Pass `return_exceptions=True` to `asyncio.gather(...)`, then loop through `results` and check `isinstance(r, Exception)` to separate failures from valid data.
```python
results = await asyncio.gather(
    fetch_user(1),
    failing_call(),
    fetch_user(2),
    return_exceptions=True,    # returns the Exception object inside the list instead of crashing!
)
for r in results:
    if isinstance(r, Exception):
        print(f"Failed: {r}")
    else:
        print(f"OK: {r}")
```

**Scenario #6 — All-or-Nothing (`asyncio.TaskGroup`, Python 3.11+):**
- **What:** Modern structured concurrency where all spawned tasks live together inside an `async with` block.
- **Why:** Safer than `gather` when **all tasks must succeed** — if one fails, the rest are cancelled automatically instead of leaking zombie work in the background.
- **How:** Open `async with asyncio.TaskGroup() as tg:`, start each call with `t = tg.create_task(...)`, and read `t.result()` after the `async with` block exits.
```python
async with asyncio.TaskGroup() as tg:
    t1 = tg.create_task(fetch_user(1))
    t2 = tg.create_task(fetch_user(2))
# When the block exits, both are guaranteed finished!
print(t1.result(), t2.result())
```

**Scenario #7 — Timeouts (`asyncio.wait_for`):**
- **What:** Putting a hard maximum wait time on an async call.
- **Why:** Prevents one slow or hanging downstream API from tying up your service/request forever.
- **How:** Wrap the call in `await asyncio.wait_for(coro, timeout=seconds)` inside `try / except TimeoutError:` and return a fallback or clean error.
```python
try:
    data = await asyncio.wait_for(slow_api(), timeout=1.5)
except TimeoutError:
    print("API timed out!")
```

**Scenario #8 — Concurrency Limit / Rate Limiting (`asyncio.Semaphore`):**
- **What:** A counter-based gate that limits how many async tasks can run at the exact same moment.
- **Why:** Protects downstream APIs/DBs from being crushed (e.g., fetching 100 items at **max 5 in flight** instead of firing all 100 at once).
- **How:** Create `sem = asyncio.Semaphore(5)` and wrap the awaited call inside `async with sem:` so extra tasks queue politely.
```python
sem = asyncio.Semaphore(5)

async def safe_fetch(i: int):
    async with sem:                 # waits if 5 are already running
        return await fetch_user(i)

# `*` unpacks all coroutines as separate args (do NOT `await` inside a for loop!)
results = await asyncio.gather(*(safe_fetch(i) for i in range(100)))
```
*(Best practice: create `asyncio.Semaphore(...)` **inside** an `async def` function, not at module level — avoids cross-event-loop issues in `pytest`!)*

**Scenario #9 — Start Early, Collect Later (`asyncio.create_task`):**
- **What:** Scheduling a coroutine immediately in the background and holding a `Task` handle to await later.
- **Why:** Lets you kick off a slow call at the start of a function, do other work meanwhile, and pause only when you actually need the result.
- **How:** Call `task = asyncio.create_task(coro)` (starts immediately — don't `await` yet), run other work, then call `result = await task` when needed.
```python
task1 = asyncio.create_task(fetch_user(1))   # schedules immediately in background
task2 = asyncio.create_task(fetch_user(2))   # also starts immediately!
do_other_work()
u1 = await task1
u2 = await task2
```

**Scenario #10 — Safe Cleanup of Async Resources (`async with`):**
- **What:** The async version of `with open(...)` (Java's `try-with-resources`) for resources whose setup/close require `await`.
- **Why:** Guarantees HTTP clients, DB sessions, and locks are always closed cleanly — even when an exception happens — without leaking connections.
- **How:** Use `async with SomeAsyncClient() as client:` (implements `__aenter__` / `__aexit__` under the hood) and `await` calls inside the block.
```python
async with httpx.AsyncClient() as client:
    response = await client.get("https://example.com")
```

**Common Office Gotchas:**
1. **`await` only works inside `async def`.**
2. **Never call `time.sleep(...)` or `requests.get(...)` directly inside `async def`** — it freezes *every* concurrent request on that event loop! Use `await asyncio.sleep(...)`, `httpx.AsyncClient`, or wrap with `await asyncio.to_thread(...)`.
3. **Never call `asyncio.run(...)` inside an already-running `async def`** (e.g. inside a FastAPI endpoint or Jupyter notebook — just `await` directly!).

---

### Lesson 22 — Pydantic (DTOs & Runtime Validation — FastAPI's Backbone!)

Install inside your active `.venv`:
```bash
python -m pip install pydantic
```

**Java ↔ Pydantic mental model:**

| Java (Spring Boot) | Pydantic (Python) |
|---|---|
| DTO class / `record` | `class User(BaseModel):` |
| Jackson JSON parsing (`ObjectMapper`) | `User.model_validate_json(raw)` / `User(**dict)` |
| `@NotNull`, `@Min`, `@Email` (`@Valid`) | `Field(gt=0, min_length=2)` & `ValidationError` |
| `objectMapper.writeValueAsString(u)` | `user.model_dump()` (dict) / `user.model_dump_json()` (JSON string) |

**Unlike plain type hints (Lesson 17), Pydantic *ACTUALLY enforces types at runtime!***
```python
from pydantic import BaseModel, Field, ValidationError

class CreateUserRequest(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    age: int = Field(gt=0, le=120)
    email: str | None = None
    active: bool = True

# 1. From dict (also converts compatible values like "33" -> 33!)
u = CreateUserRequest(name="Vikas", age="33")
print(u.age, type(u.age))          # 33 <class 'int'>
print(u.model_dump())              # {'name': 'Vikas', 'age': 33, 'email': None, 'active': True}

# 2. Invalid data raises ValidationError with exact field details:
try:
    CreateUserRequest(name="A", age=-5)
except ValidationError as e:
    print(e.errors())          # structured list of dicts: [{'loc': ..., 'msg': ..., 'type': ...}]
    # print(e.json(indent=2))  # JSON string version
```
*(Note: Pydantic validates **automatically** inside `Model(...)` — no need to call `.model_validate()` on an already-created instance!)*
*(In **FastAPI**, you just put `user: CreateUserRequest` as a route parameter — FastAPI parses JSON, validates it with Pydantic, and automatically returns HTTP `422` if invalid!)*

---

### Lesson 23 — FastAPI + `uv` (Python's Spring Boot + Maven/Gradle!)

**What is `uv`?** One super-fast tool (already installed on your Mac: `uv 0.11.26`) that replaces `python -m venv`, `pip`, and manual `requirements.txt` — **closest thing to Maven/Gradle in Python!**

| Old way (`venv` + `pip`) | Modern way (`uv`) | What it does |
|---|---|---|
| `python3 -m venv .venv` | *(automatic!)* | Creates/reuses `.venv` automatically |
| `python -m pip install fastapi` | `uv add fastapi uvicorn httpx` | Installs package **AND** records it in `pyproject.toml` + `uv.lock` |
| `python -m pip install -r requirements.txt` | `uv sync` | Installs exact locked versions for your whole team |
| `source .venv/bin/activate && python app.py` | `uv run python app.py` | Runs inside `.venv` without manually activating! |
| `python -m pytest` | `uv run pytest` | Runs `pytest` inside `.venv` |
| `python -m uvicorn ex23_fastapi:app --reload` | `uv run uvicorn ex23_fastapi:app --reload` | Starts FastAPI server inside `.venv` |

*(You'll also see **`uv.lock`** generated in your project folder — commit it to Git just like `package-lock.json` or Gradle lockfiles so everyone gets identical versions!)*

Install packages for this lesson with `uv`:
```bash
uv add fastapi uvicorn httpx
```
**What each package does (Java / Spring Boot equivalent):**
- **`fastapi`** → Web framework (routes, Pydantic validation, auto Swagger `/docs`) — like **Spring Web / MVC**.
- **`uvicorn`** → ASGI server that actually runs your app & listens on a port — like **embedded Tomcat / Netty**.
- **`httpx`** → Modern sync + async HTTP client — like **Spring `WebClient` / `RestClient`** (also required by FastAPI's `TestClient` in `pytest`!).

**Spring Boot ↔ FastAPI Cheat Sheet:**

| Spring Boot (Java) | FastAPI (Python) |
|---|---|
| `@RestController` | `app = FastAPI()` |
| `@GetMapping("/items/{id}")` | `@app.get("/items/{item_id}")` |
| `@PostMapping("/items")` | `@app.post("/items", status_code=201)` |
| `@PathVariable` | Function param matching `{item_id}` |
| `@RequestParam` | Any other simple function param (e.g. `limit: int = 10`) |
| `@RequestBody @Valid ItemDto` | Param typed with a **Pydantic** `BaseModel`! |
| `ResponseStatusException(404)` | `raise HTTPException(status_code=404, detail="Not found")` |
| `Depends` / `@Autowired` | `user = Depends(get_current_user)` |
| Swagger / OpenAPI (extra setup) | **Built in automatically** at `/docs`! |
| `MockMvc` | `from fastapi.testclient import TestClient` + `pytest` |

**How FastAPI decides where each parameter comes from (3 simple rules):**
1. **Name matches `{param}` in the URL path** → **Path parameter** (`@PathVariable`).
2. **Type is a Pydantic `BaseModel`** → **JSON request body** (`@RequestBody`).
3. **Anything else (simple type like `int`, `str`, `bool | None`)** → **Query parameter** (`@RequestParam`, e.g. `?done=true`).
*(You can freely combine all 3 in a single endpoint — it does NOT depend on having only 1 argument!)*
```python
@app.put("/tasks/{task_id}")
async def update_task(task_id: int, task: TaskCreate, notify: bool = False):
    #                 ^ path        ^ JSON body        ^ query param (?notify=true)
```

**Minimal FastAPI app:**
```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name: str
    price: float

@app.get("/items/{item_id}")
async def get_item(item_id: int, verbose: bool = False):
    if item_id <= 0:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"id": item_id, "verbose": verbose}

@app.post("/items", status_code=201)
async def create_item(item: Item):
    return item
```

**Run live server (with auto-reload):**
```bash
uv run uvicorn ex23_fastapi:app --reload
# Then open http://127.0.0.1:8000/docs for interactive Swagger UI!
```
