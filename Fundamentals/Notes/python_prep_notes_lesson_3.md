# Python Interview Prep: Notes for Lesson 3 (Lists and Tuples)

Lists are the data structure you'll use most in coding rounds. Tuples are fixed records, multiple return values and dict keys. Every code block runs as-is; expected output is shown under it.

---

## 1. Lists are mutable, and variables point to them

```python
nums = [10, 20, 30]
nums[0] = 99                      # lists CAN change in place
print(nums)                       # [99, 20, 30]

mixed = [1, "two", 3.0, [4, 5]]   # any types, even a nested list
print(mixed[3][1], len(mixed))    # 5 4

a = [1, 2, 3]
b = a                             # b is the SAME list, not a copy
b.append(4)
print(a, b, a is b)               # [1, 2, 3, 4] [1, 2, 3, 4] True

c = a[:]                          # a slice makes a NEW list
c.append(5)
print(a, c, a is c)               # [1, 2, 3, 4] [1, 2, 3, 4, 5] False
```

```
a ──┐
    ├──► [1, 2, 3, 4]      b = a  →  two names, ONE list
b ──┘
```

- Copy a list with `a[:]`, `a.copy()` or `list(a)`.
- Passing a list to a function passes the **same list**: the function can change the caller's list.

---

## 2. Adding and removing

```python
items = ["a", "b"]
items.append("c")            # ['a', 'b', 'c']
items.extend(["d", "e"])     # ['a', 'b', 'c', 'd', 'e']
items.append(["x", "y"])     # ['a', 'b', 'c', 'd', 'e', ['x', 'y']]   nested!
items.insert(0, "start")     # ['start', 'a', 'b', 'c', 'd', 'e', ['x', 'y']]
items.remove("b")            # ['start', 'a', 'c', 'd', 'e', ['x', 'y']]
last = items.pop()           # ['x', 'y']
first = items.pop(0)         # 'start'
print(items)                 # ['a', 'c', 'd', 'e']
print(items.index("c"), items.count("a"))   # 1 1
# items.remove("zzz")        # ValueError: list.remove(x): x not in list
print(items.append("f"))     # None
```

| Method | What it does | Returns | Cost |
| --- | --- | --- | --- |
| `append(x)` | adds `x` as ONE item at the end | `None` | O(1) |
| `extend(lst)` | adds EACH item of `lst` | `None` | O(k) |
| `insert(i, x)` | puts `x` at position `i` | `None` | O(n) |
| `remove(x)` | deletes first item equal to `x` (by **value**) | `None` / `ValueError` | O(n) |
| `pop()` | removes the last item | the item | O(1) |
| `pop(i)` | removes the item at `i` (by **position**) | the item | O(n) for `pop(0)` |
| `index(x)` | position of first `x` | int / `ValueError` | O(n) |
| `count(x)` | how many `x` | int | O(n) |

- `append` + `pop()` = a **stack** (last in, first out).
- For a queue, use `collections.deque` (`popleft()` is O(1)); `pop(0)` is O(n).
- Methods that change the list return `None`: `items = items.append(x)` sets `items` to `None`.

---

## 3. Sorting: `sort()` vs `sorted()`, and `key=`

```python
scores = [70, 95, 82, 60]
result = scores.sort()               # in place
print(result, scores)                # None [60, 70, 82, 95]

scores = [70, 95, 82, 60]
print(sorted(scores), scores)        # [60, 70, 82, 95] [70, 95, 82, 60]
print(sorted(scores, reverse=True))  # [95, 82, 70, 60]

words = ["banana", "kiwi", "apple", "fig"]
print(sorted(words, key=len))        # ['fig', 'kiwi', 'apple', 'banana']

employees = [("Asha", 30, 90000), ("Ravi", 25, 85000), ("Meena", 30, 70000)]
print(sorted(employees, key=lambda e: e[2]))
# [('Meena', 30, 70000), ('Ravi', 25, 85000), ('Asha', 30, 90000)]
print(sorted(employees, key=lambda e: (e[1], -e[2])))   # age asc, salary desc
# [('Ravi', 25, 85000), ('Asha', 30, 90000), ('Meena', 30, 70000)]
```

| | `list.sort()` | `sorted(x)` |
| --- | --- | --- |
| Changes the original? | yes | no |
| Returns | `None` | a new list |
| Works on | lists only | any iterable |

- `key=` takes a function; Python sorts by its result. `lambda e: e[2]` means "for each e, sort by e[2]".
- Sort by several things: return a tuple from the key. Negate a number to reverse just that part.
- Python's sort is **stable** (equal items keep their order) and O(n log n).

---

## 4. Trap: multiplying a list of lists

```python
print([0] * 3)                       # [0, 0, 0]

grid_bad = [[0] * 3] * 3
grid_bad[0][0] = 1
print(grid_bad)                      # [[1, 0, 0], [1, 0, 0], [1, 0, 0]]

grid_good = [[0] * 3 for _ in range(3)]
grid_good[0][0] = 1
print(grid_good)                     # [[1, 0, 0], [0, 0, 0], [0, 0, 0]]
```

`[[0] * 3] * 3` makes ONE inner list and three references to it. The comprehension makes three separate lists.

---

## 5. Tuples

```python
point = (3, 4)
print(point[0], len(point))          # 3 2
# point[0] = 10                      # TypeError: 'tuple' object does not support item assignment

print(type((5)), type((5,)), type(5,))   # int, tuple, tuple   -> the COMMA makes a tuple

x, y = point                         # unpacking
print(x, y)                          # 3 4

a, b = 1, 2
a, b = b, a                          # swap, no temp variable
print(a, b)                          # 2 1

first, *middle, last = [1, 2, 3, 4, 5]
print(first, middle, last)           # 1 [2, 3, 4] 5

name, _, salary = ("Ravi", 25, 85000)   # _ = "don't need it"
print(name, salary)                  # Ravi 85000

t = (1, [2, 3])
t[1].append(4)                       # the list INSIDE can still change
print(t)                             # (1, [2, 3, 4])

print({(28.6, 77.2): "Delhi"}[(28.6, 77.2)])   # Delhi   tuples can be dict keys
# {[1, 2]: "x"}                      # TypeError: unhashable type: 'list'
```

- `return total, count` returns ONE tuple; the caller unpacks it.
- Unpacking needs the same number of names as values, or `ValueError`.
- "Immutable" means the tuple's slots can't be reassigned, not that everything inside is frozen.

| | List | Tuple |
| --- | --- | --- |
| Can change? | yes | no |
| Use for | many items of the same kind: `orders`, `scores` | one record of several parts: `(name, age, salary)` |
| Dict key / set item? | no | yes (if contents are immutable) |

---

## 6. Swapping values

```python
a = 5
b = 9
temp = a          # classic way: a third "glass"
a = b
b = temp
print(a, b)       # 9 5

a, b = 5, 9
a, b = b, a       # Python way: right side becomes the tuple (9, 5) first, then unpacks
print(a, b)       # 9 5

nums = [10, 20, 30, 40]
nums[0], nums[2] = nums[2], nums[0]     # swap two positions
print(nums)                              # [30, 20, 10, 40]

nums = [10, 20, 30, 40]
nums[0] = nums[2]                        # WRONG: the 10 is overwritten
nums[2] = nums[0]
print(nums)                              # [30, 20, 30, 40]
```

Pattern: `x[i], x[j] = x[j], x[i]`. Same two positions, opposite order.

---

## Exercise 1: remove duplicates, keep the order

```python
def dedupe(items):
    seen = set()                 # fast lookup: met this before?
    unique = []                  # keeps the original order
    for x in items:
        if x not in seen:
            seen.add(x)
            unique.append(x)
    return unique


for t in [[3, 1, 3, 2, 1], ["a", "b", "a"], [], [5, 5, 5], [10, 4, 10, 7, 4]]:
    print(t, "->", dedupe(t))
```

```
[3, 1, 3, 2, 1] -> [3, 1, 2]
['a', 'b', 'a'] -> ['a', 'b']
[] -> []
[5, 5, 5] -> [5]
[10, 4, 10, 7, 4] -> [10, 4, 7]
```

| x | in seen? | Action | seen | unique |
| --- | --- | --- | --- | --- |
| 3 | no | add | {3} | [3] |
| 1 | no | add | {3, 1} | [3, 1] |
| 3 | yes | skip | {3, 1} | [3, 1] |
| 2 | no | add | {3, 1, 2} | [3, 1, 2] |
| 1 | yes | skip | {3, 1, 2} | [3, 1, 2] |

### Why not just `set()`?

```python
print(list(set([3, 1, 3, 2, 1])))   # [1, 2, 3]   order lost
```

A set places items by hash, not by insertion. For strings the order can even change between runs.

### Why both `seen` and `unique`?

| Version | Correct? | Time |
| --- | --- | --- |
| `if x not in items` | no, always empty (x comes from items) | — |
| `if x not in items[:i]` | yes | O(n²) |
| `if x not in unique` (list) | yes | O(n²) |
| `seen` set + `unique` list | yes | **O(n)** |

| | Keeps order? | Fast `in`? |
| --- | --- | --- |
| list | yes | no, O(n) |
| set | no | yes, O(1) |

Timing on 40,000 items: list check ~1.7 s, set check ~0.002 s.

Interview line: "Checking the result list is O(n) per lookup, so O(n²) total. A set alongside it gives O(1) lookups, so O(n) overall."

One-liner (mention after the main answer): `list(dict.fromkeys(items))`.

---

## Exercise 2: move zeroes to the end, in place

```python
def move_zeroes(nums):
    write = 0                                  # next spot for a non-zero
    for read in range(len(nums)):
        if nums[read] != 0:
            nums[read], nums[write] = nums[write], nums[read]
            write += 1


for nums in [[0, 1, 0, 3, 12], [0, 0, 1], [1, 2, 3], [0], []]:
    move_zeroes(nums)
    print(nums)
```

```
[1, 3, 12, 0, 0]
[1, 0, 0]
[1, 2, 3]
[0]
[]
```

- `read` looks at every position; `write` is where the next non-zero goes.
- Each swap moves a non-zero forward and a zero back. Everything left of `write` is finished.

| read | nums[read] | Action | List after | write |
| --- | --- | --- | --- | --- |
| 0 | 0 | skip | [0, 1, 0, 3, 12] | 0 |
| 1 | 1 | swap 1 ↔ 0 | [1, 0, 0, 3, 12] | 1 |
| 2 | 0 | skip | [1, 0, 0, 3, 12] | 1 |
| 3 | 3 | swap 3 ↔ 1 | [1, 3, 0, 0, 12] | 2 |
| 4 | 12 | swap 4 ↔ 2 | [1, 3, 12, 0, 0] | 3 |

- O(n) time, O(1) extra space.
- **No return:** in-place functions return `None`, like `list.sort()`. The caller's list changes because the function gets the same list, not a copy.

---

## Gotchas

1. `b = a` does not copy. Use `a[:]`, `a.copy()` or `list(a)`.
2. `append`, `extend`, `insert`, `remove`, `sort` return `None`. Never `x = x.sort()`.
3. `append(list)` nests; `extend(list)` adds each item.
4. `[[0] * 3] * 3` shares rows. Use `[[0] * 3 for _ in range(3)]`.
5. `(5)` is an int, `(5,)` is a tuple.
6. `pop(0)` and `insert(0, x)` are O(n). Use `deque` for queues.
7. A tuple can hold a list, and that list can still change.
8. `set()` removes duplicates but loses order.

---

## Interview questions and model answers

**1. List vs tuple?**
A list is mutable (add, remove, change items); a tuple is immutable. Use a list for a changing collection of similar items, a tuple for a fixed record, multiple return values or a dict key. Tuples are slightly faster and smaller, and hashable when their contents are immutable.

**2. `list.sort()` vs `sorted()`?**
`sort()` sorts in place and returns `None`, lists only. `sorted()` returns a new sorted list, leaves the original unchanged, and works on any iterable. Both take `key=` and `reverse=`, both are stable and O(n log n).

**3. Why does `[[0] * 3] * 3` behave strangely?**
It creates one inner list and copies the reference three times, so all rows are the same object. Changing one cell changes every row. Fix: `[[0] * 3 for _ in range(3)]`.
