from datetime import datetime, timezone

TIPS = [
    "Use `enumerate()` instead of manual index counters in Python loops.",
    "Use `with open(...)` context managers so files always close safely.",
    "Use `dict.get(key, default)` to avoid `KeyError` crashes.",
    "Use `pytest` to write clean, automated unit tests for every function.",
    "Use list comprehensions `[x for x in items]` for readable transformations.",
    "Use `re.search()` with raw strings `r'...'` for clean pattern matching.",
    "Use `f-strings` (`f'{var}'`) for fast, readable string formatting.",
]

now = datetime.now(timezone.utc)
date_str = now.strftime("%Y-%m-%d")
tip = TIPS[now.toordinal() % len(TIPS)]

readme_content = f"""### Hi there 👋 I'm ThePerspicacious

- 🔭 Currently working through **CS50's Introduction to Programming with Python (CS50P)**
- 🌱 Practicing Python, automation, and software fundamentals
- 📅 Last synced: **{date_str} (UTC)**

---

### 💡 Daily Python Note
> {tip}
"""

with open("README.md", "w", encoding="utf-8") as f:
    f.write(readme_content)
