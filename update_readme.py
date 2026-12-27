from datetime import datetime, timezone

PUZZLES = [
    {
        "tag": "MUTABILITY TRAP",
        "code": "def append_item(val, box=[]):\n    box.append(val)\n    return box\n\nprint(append_item(1), append_item(2))",
        "answer": "[1, 2] [1, 2]",
        "why": "Default mutable arguments are evaluated once at function definition, so both calls share the exact same list object in memory."
    },
    {
        "tag": "GENERATOR EXHAUSTION",
        "code": "nums = (x * 2 for x in range(3))\nprint(4 in nums, 4 in nums)",
        "answer": "True False",
        "why": "Generator expressions are single-use iterators. The first `in` check consumes values up to 4; the second check finds the generator exhausted."
    },
    {
        "tag": "FLOAT PRECISION",
        "code": "print(0.1 + 0.2 == 0.3, round(0.1 + 0.2, 1) == 0.3)",
        "answer": "False True",
        "why": "IEEE 754 binary floating-point cannot represent 0.1 or 0.2 exact base-10 fractions, producing 0.30000000000000004."
    },
    {
        "tag": "CHAINED COMPARISON",
        "code": "print((False == False) in [False], False == False in [False])",
        "answer": "False True",
        "why": "Python chains comparison operators: `False == False in [False]` evaluates as `(False == False) and (False in [False])`."
    },
    {
        "tag": "BOOLEAN SUBCLASSING",
        "code": "data = {True: 'yes', 1: 'no', 1.0: 'maybe'}\nprint(len(data), data[True])",
        "answer": "1 maybe",
        "why": "`bool` is a subclass of `int` (`True == 1 == 1.0`), and all three share the same hash, overwriting the dictionary value in place."
    },
    {
        "tag": "LATE BINDING CLOSURES",
        "code": "funcs = [lambda: i for i in range(3)]\nprint([f() for f in funcs])",
        "answer": "[2, 2, 2]",
        "why": "Closures look up `i` when the function is called, not when it is created—by which time the loop has finished with `i = 2`."
    },
    {
        "tag": "SLICE ASSIGNMENT",
        "code": "items = [1, 2, 3, 4]\nitems[1:3] = [9]\nprint(items)",
        "answer": "[1, 9, 4]",
        "why": "Slice assignment replaces the entire selected range `[2, 3]` with the new iterable `[9]`, dynamically resizing the list."
    },
    {
        "tag": "WALRUS OPERATOR",
        "code": "words = ['python', 'code', 'async']\nres = [n for w in words if (n := len(w)) > 4]\nprint(res)",
        "answer": "[6, 5]",
        "why": "The assignment expression `:=` binds `n` inside the `if` filter so the length is computed once and reused in the output."
    },
    {
        "tag": "TUPLE IMMUTABILITY",
        "code": "t = ([1, 2], [3, 4])\nt[0].append(99)\nprint(t)",
        "answer": "([1, 2, 99], [3, 4])",
        "why": "Tuples store immutable object references, not immutable values—mutating a list inside a tuple succeeds without raising TypeError."
    },
    {
        "tag": "STRING INTERNING",
        "code": "a = 'hello_world'\nb = 'hello_world'\nprint(a is b, ''.join(['hello', '_world']) is a)",
        "answer": "True False",
        "why": "Python interns compile-time identifier-like string literals, whereas runtime-constructed strings allocate a fresh object."
    }
]

now = datetime.now(timezone.utc)
idx = now.toordinal() % len(PUZZLES)
prev_idx = (now.toordinal() - 1) % len(PUZZLES)

today = PUZZLES[idx]
yesterday = PUZZLES[prev_idx]
date_str = now.strftime("%b %d, %Y")

readme_content = f"""<div align="center">

### ⚡ `ThePerspicacious` // Daily Python & Logic Lab
`STATUS: ACTIVE` • `FOCUS: PYTHON & ASYNC SYSTEMS` • `UPDATED: {date_str}`

</div>

---

### 🧩 Today's Python Edge-Case · `[{today['tag']}]`
*What does the following snippet output?*

```python
{today['code']}
