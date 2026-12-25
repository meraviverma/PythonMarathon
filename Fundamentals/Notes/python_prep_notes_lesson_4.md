# Python Interview Prep: Notes for Lesson 4 (Dicts and Sets)

Dicts and sets use **hashing**, which makes lookups O(1). Most "make it faster" interview questions are solved by adding a dict or a set. Every code block runs as-is; expected output is shown under it.

---

## 1. Dict basics: keys map to values

```python
emp = {"name": "Ravi", "age": 30, "city": "Noida"}

print(emp["name"])                 # Ravi
print(emp.get("salary"))           # None   (missing key, no error)
print(emp.get("salary", 0))        # 0      (missing key, default)
# emp["salary"]                    # KeyError: 'salary'

emp["salary"] = 90000              # add a new key
emp["age"] = 31                    # update an existing key
print(emp)
# {'name': 'Ravi', 'age': 31, 'city': 'Noida', 'salary': 90000}

print("city" in emp, "Noida" in emp, len(emp))   # True False 4

removed = emp.pop("city")          # remove AND return the value
print(removed)                     # Noida
del emp["salary"]                  # remove, no return
print(emp.pop("zzz", "not found")) # not found  (no error with a default)
```

| Operation | Missing key | Use when |
| --- | --- | --- |
| `d[key]` | `KeyError` | the key **must** exist (a missing key is a bug) |
| `d.get(key, default)` | returns `default` (or `None`) | a missing key is normal |
| `d.setdefault(key, default)` | **inserts** `key: default`, returns it | grouping |
| `d.pop(key)` | `KeyError` | remove and use the value |
| `d.pop(key, default)` | returns `default` | remove safely |

- `in` checks **keys**, not values. `"Noida" in emp.values()` searches values, but that's O(n).
- Keys are unique: assigning to an existing key replaces its value.

---

## 2. Looping over a dict

```python
scores = {"asha": 88, "ravi": 72, "meena": 95}

for name in scores:                  # keys
    print(name, end=" ")             # asha ravi meena
print()

for name, score in scores.items():   # key AND value (most common)
    print(f"{name}={score}", end=" ")   # asha=88 ravi=72 meena=95
print()

print(list(scores.keys()), list(scores.values()))
# ['asha', 'ravi', 'meena'] [88, 72, 95]

print(max(scores, key=scores.get))   # meena   (key with the highest value)
print(sum(scores.values()))          # 255
```

- Dicts keep **insertion order** (Python 3.7+).
- `max(d, key=d.get)` is the one-liner for "which key has the biggest value?"

### Trap: changing a dict while looping over it

```python
scores = {"asha": 88, "ravi": 72, "meena": 95}
for name in scores:
    if scores[name] < 80:
        del scores[name]
# RuntimeError: dictionary changed size during iteration
```

**Fix 1: loop over a snapshot of the keys**

```python
scores = {"asha": 88, "ravi": 72, "meena": 95}
for name in list(scores):            # loop over a COPY of the keys
    if scores[name] < 80:
        del scores[name]             # change the real dict
print(scores)                        # {'asha': 88, 'meena': 95}
```

**Fix 2: build a new dict**

```python
scores = {"asha": 88, "ravi": 72, "meena": 95}
scores = {k: v for k, v in scores.items() if v >= 80}
print(scores)                        # {'asha': 88, 'meena': 95}
```

### How `list(scores)` makes a copy

`list(x)` loops over `x` and puts each item into a **brand-new list**. Looping over a dict gives its keys, so `list(scores)` is a new list of the keys. It is the same as:

```python
manual = []
for key in scores:
    manual.append(key)
```

The snapshot is a separate object (a photo). `scores.keys()` is a **live view** (a camera) that always shows the dict as it is now:

```python
scores = {"asha": 88, "ravi": 72, "meena": 95}
snapshot = list(scores)
view = scores.keys()

del scores["ravi"]

print(snapshot)   # ['asha', 'ravi', 'meena']   unchanged
print(view)       # dict_keys(['asha', 'meena'])  follows the dict
```

| Code | New object? | Changes to the original show up? |
| --- | --- | --- |
| `b = a` | no, a second name | yes |
| `v = d.keys()` | no, a live view | yes |
| `b = a[:]` / `a.copy()` | yes | no |
| `s = list(d)` | yes, a new list of keys | no |

Rule: to change a collection while looping, **loop over a copy** and change the original.

---

## 3. The core patterns: counting and grouping

```python
# COUNTING
words = ["spark", "kafka", "spark", "delta", "spark", "kafka"]
counts = {}
for w in words:
    counts[w] = counts.get(w, 0) + 1
print(counts)        # {'spark': 3, 'kafka': 2, 'delta': 1}

# GROUPING
orders = [("delhi", 120), ("noida", 80), ("delhi", 50), ("pune", 30), ("noida", 20)]
by_city = {}
for city, amount in orders:
    by_city.setdefault(city, []).append(amount)
print(by_city)       # {'delhi': [120, 50], 'noida': [80, 20], 'pune': [30]}

# GROUP-BY SUM  (= SQL: SELECT city, SUM(amount) ... GROUP BY city)
totals = {}
for city, amount in orders:
    totals[city] = totals.get(city, 0) + amount
print(totals)        # {'delhi': 170, 'noida': 100, 'pune': 30}
```

- **Counting**, read right to left: current count (or 0) → add 1 → save back. No `if key in` check needed.
- **Grouping:** `setdefault(city, [])` creates an empty list the first time, then always returns the list for `city`, so `.append()` works. It replaces:

```python
if city not in by_city:
    by_city[city] = []
by_city[city].append(amount)
```

Lesson 26 shortens these with `Counter` and `defaultdict`, but interviewers often want the hand-written version first.

---

## 4. Comprehensions, sorting by value, merging

```python
prices = {"apple": 120, "kiwi": 40, "mango": 90}

print({n: n * n for n in range(1, 5)})              # {1: 1, 2: 4, 3: 9, 4: 16}
print({k: v for k, v in prices.items() if v < 100}) # {'kiwi': 40, 'mango': 90}
print({v: k for k, v in prices.items()})            # {120: 'apple', 40: 'kiwi', 90: 'mango'}

print(sorted(prices.items(), key=lambda kv: kv[1]))
# [('kiwi', 40), ('mango', 90), ('apple', 120)]
print(dict(sorted(prices.items(), key=lambda kv: kv[1], reverse=True)))
# {'apple': 120, 'mango': 90, 'kiwi': 40}

a = {"x": 1, "y": 2}
b = {"y": 20, "z": 30}
print(a | b)         # {'x': 1, 'y': 20, 'z': 30}   new dict, right side wins
print({**a, **b})    # same result
a.update(b)          # changes a itself

print(dict(zip(["id", "name"], [7, "Ravi"])))   # {'id': 7, 'name': 'Ravi'}
```

- Inverting a dict loses data if two keys share a value (keys must be unique).
- `sorted(d.items(), ...)` returns a **list of tuples**; wrap in `dict()` to get a dict back.
- `dict(zip(header, row))` turns a CSV header and row into a record.

---

## 5. Keys must be hashable

```python
dist = {("delhi", "noida"): 25, ("delhi", "pune"): 1450}   # tuple keys are fine
print(dist[("delhi", "noida")])                            # 25

# {["delhi", "noida"]: 25}   -> TypeError: unhashable type: 'list'

print({1: "int", 1.0: "float", True: "bool"})              # {1: 'bool'}
```

- Keys must be immutable: str, int, float, tuple (of immutable items). Convert a list with `tuple(lst)`.
- Tuple keys are great for composite keys: `(row, col)`, `(user_id, date)`.
- `1 == 1.0 == True` and they hash the same, so they are **one key**: the first key is kept, the last value wins.

---

## 6. Sets

```python
print(type(set()), type({}))         # <class 'set'> <class 'dict'>   {} is a DICT

tags = {"python", "sql", "spark"}
tags.add("kafka")
tags.add("python")                   # duplicate: ignored
print(len(tags), "sql" in tags)      # 4 True
tags.discard("java")                 # missing: no error
# tags.remove("java")                # missing: KeyError: 'java'
print(sorted(tags))                  # ['kafka', 'python', 'spark', 'sql']

yesterday = {101, 102, 103, 104}
today = {103, 104, 105}
print(sorted(yesterday & today))     # [103, 104]                 in both
print(sorted(yesterday | today))     # [101, 102, 103, 104, 105]  in either
print(sorted(yesterday - today))     # [101, 102]                 dropped
print(sorted(today - yesterday))     # [105]                      new
print(sorted(yesterday ^ today))     # [101, 102, 105]            in exactly one
print({103, 104} <= yesterday)       # True                       subset
print(yesterday.isdisjoint({200}))   # True                       nothing shared
```

| Operator | Meaning | Data question it answers |
| --- | --- | --- |
| `a & b` | intersection | Which IDs are in both loads? |
| `a \| b` | union | All IDs seen on either day? |
| `a - b` | difference | Who dropped out? |
| `b - a` | difference | Who's new? |
| `a ^ b` | symmetric difference | Which IDs don't match between source and target? |
| `a <= b` | subset | Are all these IDs in the master list? |

- Sets are **unordered**: print them with `sorted()` for stable output.
- Set items must be hashable, same as dict keys.

---

## 7. Which one to use

| Need | Use |
| --- | --- |
| Look up a value by key | `dict` |
| Count things | `dict` + `d.get(k, 0) + 1` |
| Group things | `dict` of lists + `setdefault` |
| "Have I seen this?" | `set` |
| Remove duplicates, order doesn't matter | `set(items)` |
| Remove duplicates, keep order | `seen` set + list, or `list(dict.fromkeys(items))` |
| Compare two collections | set operators |

**Habit:** `if x in some_list` inside a loop? Ask: "Should this be a set or a dict?" That turns O(n²) into O(n).

### Speed proof (from the dedupe exercise)

| Version | Time on 40,000 items |
| --- | --- |
| check `x not in result` (list) | ~1.7 s |
| check `x not in seen` (set) | ~0.002 s |

---

## Gotchas

1. `d[key]` raises `KeyError`; `d.get(key, default)` doesn't.
2. `in` on a dict checks keys, not values.
3. Never add or delete keys while looping over a dict: loop over `list(d)` or build a new dict.
4. `{}` is an empty dict; an empty set is `set()`.
5. Keys and set items must be hashable: tuples yes, lists no.
6. `1`, `1.0` and `True` are the same key.
7. In `a | b`, the right side wins on duplicate keys.
8. `remove` raises `KeyError` for a missing item; `discard` doesn't.

---

## Interview questions and model answers

**1. Why is dict lookup O(1) but `x in list` O(n)?**
A dict stores each key at a position computed from its hash, so Python jumps straight to it (O(1) on average). A list has no index by value, so `in` compares `x` with each item from the start (O(n)).

**2. `d[key]` vs `d.get(key)` vs `d.setdefault(key, default)`?**
`d[key]` returns the value or raises `KeyError`. `get` returns the value or a default without changing the dict. `setdefault` returns the value if present; otherwise it inserts `key: default` and returns `default`, which is why it's used for grouping.

**3. Why can a tuple be a dict key but a list can't?**
A key must never change, or the dict couldn't find it by its hash. Tuples are immutable, so their hash is fixed. Lists are mutable, so Python makes them unhashable.

---

## Exercises (to solve)

1. `char_count(s)`: count each character using the counting pattern (no `Counter`).
   `"banana"` → `{'b': 1, 'a': 3, 'n': 2}`, `""` → `{}`
2. `first_unique(s)`: index of the first character that appears exactly once, else `-1`.
   `"leetcode"` → `0`, `"loveleetcode"` → `2`, `"aabb"` → `-1`
   Hint: two passes (count, then walk the string in order). Aim for O(n).
