# Python Interview Prep: Notes for Lessons 1–2

Covers: Lesson 1 (Numbers), `divmod`, the missing-number family of problems, Lesson 2 (Strings), and the exercise solutions. Every code block runs as-is; expected output is shown under it.

---

## Lesson 1: Numbers

### Number types

| Type | Notes |
| --- | --- |
| `int` | No size limit. `2 ** 100` prints exactly. No overflow in Python. |
| `float` | IEEE 754 double. Inexact for values like 0.1. |
| `complex` | `2 + 3j` |
| `bool` | A subclass of `int`: `True == 1`, `False == 0`. `True + True == 2`. |

### Division: `/` vs `//` vs `%`

| Expression | Result | Rule |
| --- | --- | --- |
| `7 / 2` | `3.5` | `/` always returns a float |
| `7 // 2` | `3` | floor division: rounds toward minus infinity |
| `-7 // 2` | `-4` | not `-3`! floor of -3.5 is -4 |
| `7 % 2` | `1` | remainder |
| `-7 % 2` | `1` | sign follows the divisor |
| `7 % -2` | `-1` | sign follows the divisor |
| `int(-3.7)` | `-3` | truncates toward zero |
| `math.floor(-3.7)` | `-4` | rounds down |

The rule that always holds: `a == (a // b) * b + (a % b)`

### Float precision

```python
import math
from decimal import Decimal

print(0.1 + 0.2)                       # 0.30000000000000004
print(0.1 + 0.2 == 0.3)                # False
print(math.isclose(0.1 + 0.2, 0.3))    # True
print(Decimal("0.1") + Decimal("0.2")) # 0.3
print(Decimal(0.1))                    # 0.1000000000000000055511151231257827021181583404541015625
```

- Never compare floats with `==`. Use `math.isclose()`.
- For money: `Decimal` built **from a string**, or store whole paise/cents as `int`.

### Rounding

```python
from decimal import Decimal, ROUND_HALF_UP

print(round(2.5), round(3.5), round(-2.5))   # 2 4 -2   (banker's rounding: halves go to even)
print(round(2.675, 2))                       # 2.67     (2.675 is stored as 2.67499...)
print(Decimal("2.675").quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))   # 2.68
```

### Conversions

```python
print(int("42"), int("ff", 16), int("0b101", 0))   # 42 255 5
print(bin(10), hex(255))                           # 0b1010 0xff
# int("3.5")  -> ValueError. Use int(float("3.5")) -> 3
nan = float("nan")
print(nan == nan, math.isnan(nan))                 # False True
```

---

## `divmod(a, b)`: quotient and remainder together

`divmod(a, b)` returns the tuple `(a // b, a % b)`. Use it whenever you need **both** answers.

```python
quotient, remainder = divmod(17, 5)
print(quotient, remainder)                 # 3 2

total_minutes = 135
hours, minutes = divmod(total_minutes, 60)
print(f"{hours}h {minutes}m")              # 2h 15m

total_seconds = 3725
minutes, seconds = divmod(total_seconds, 60)
hours, minutes = divmod(minutes, 60)
print(f"{hours}h {minutes}m {seconds}s")   # 1h 2m 5s

print(divmod(-17, 5))                      # (-4, 3)   floor rules apply
```

**Splitting a number into digits:** `divmod(n, 10)` splits off the last digit.

| Step | n before | divmod(n, 10) | digit | n after |
| --- | --- | --- | --- | --- |
| 1 | 9875 | (987, 5) | 5 | 987 |
| 2 | 987 | (98, 7) | 7 | 98 |
| 3 | 98 | (9, 8) | 8 | 9 |
| 4 | 9 | (0, 9) | 9 | 0 → stop |

Common uses: unit conversion, digit problems, base conversion, grid index → `row, col = divmod(index, num_cols)`.

---

## Exercise: digit sum without `str()`

```python
def digit_sum(n):
    n = abs(n)                     # handle negatives
    total = 0
    while n > 0:
        n, digit = divmod(n, 10)   # split off the last digit
        total += digit
    return total


for number in [9875, -123, 0, 78910, -98765]:
    print(number, digit_sum(number))
```

Output: `9875 29`, `-123 6`, `0 0`, `78910 25`, `-98765 35`

- O(d) time, O(1) space. A `str()` version uses O(d) space and breaks the constraint.
- Lesson: read constraints back to the interviewer before coding.

---

## The missing-number family

### Exactly one missing (0..n): sum formula

```python
def missing_number(nums):
    n = len(nums)                      # list has n numbers; range is 0..n
    expected_sum = n * (n + 1) // 2    # Gauss: sum of 0..n
    return expected_sum - sum(nums)


print(missing_number([3, 0, 1]))                    # 2
print(missing_number([0, 1]))                       # 2
print(missing_number([9, 6, 4, 2, 3, 5, 7, 0, 1]))  # 8
print(missing_number([1]))                          # 0
```

O(n) time, O(1) space. Use `//` so the result is an `int`.

### Exactly one missing: XOR version

```python
def missing_number_xor(nums):
    result = len(nums)
    for i, num in enumerate(nums):
        result ^= i ^ num              # present numbers cancel with their index
    return result


print(missing_number_xor([3, 0, 1]))   # 2
```

XOR rules: `x ^ x == 0`, `x ^ 0 == x`, order doesn't matter.

### Exactly two missing, O(1) space: pivot split

```python
def missing_two(nums):
    n = len(nums) + 1                              # range is 0..n
    total_missing = n * (n + 1) // 2 - sum(nums)   # a + b
    pivot = total_missing // 2                     # a <= pivot < b
    expected_small = pivot * (pivot + 1) // 2
    actual_small = sum(x for x in nums if x <= pivot)
    a = expected_small - actual_small
    return a, total_missing - a


print(missing_two([0, 1, 3, 5]))   # (2, 4)
print(missing_two([5, 0, 2, 4]))   # (1, 3)
```

### Any number missing: set difference (the general answer)

```python
def missing_k_set(nums, n):
    return sorted(set(range(n + 1)) - set(nums))


print(missing_k_set([0, 1, 3, 5], 5))   # [2, 4]
print(missing_k_set([0, 2, 5], 6))      # [1, 3, 4, 6]
```

### Any number missing: sort and scan

```python
def missing_k_sorted(nums, n):
    nums = sorted(nums)
    missing = []
    expected = 0
    for x in nums:
        while expected < x:          # everything before x is missing
            missing.append(expected)
            expected += 1
        expected = x + 1
    while expected <= n:             # don't forget the tail
        missing.append(expected)
        expected += 1
    return missing


print(missing_k_sorted([4, 1, 7], 8))   # [0, 2, 3, 5, 6, 8]
print(missing_k_sorted([], 3))          # [0, 1, 2, 3]
```

| Situation | Approach | Time | Space |
| --- | --- | --- | --- |
| Exactly 1 missing | Sum formula or XOR | O(n) | O(1) |
| Exactly 2 missing | Sum + pivot split | O(n) | O(1) |
| Any number missing | Set difference | O(n) | O(n) |
| Any number, tight memory | Sort and scan | O(n log n) | O(1) extra |

Always ask: "Exactly one missing? Are the numbers unique?" *(To revisit later: the duplicates variant using `collections.Counter`.)*

---

## Lesson 2: Strings

### Immutability and indexing

```
 character:   p    y    t    h    o    n
 index:       0    1    2    3    4    5
 negative:   -6   -5   -4   -3   -2   -1
```

- `s[0] = "P"` → `TypeError`. Build a new string instead: `"P" + s[1:]`.
- Every string method **returns a new string**. `s.upper()` alone does nothing; write `s = s.upper()`.

### Slicing `s[start:stop:step]`

```python
s = "data engineer"
print(s[0:4])    # data          (stop is NOT included)
print(s[5:])     # engineer
print(s[-8:])    # engineer      (last 8 characters)
print(s[::2])    # dt nier       (every 2nd)
print(s[::-1])   # reenigne atad (reversed)
print(s[2:100])  # ta engineer   (out-of-range slice: no error)
```

Slicing never raises an error. Indexing (`s[20]`) raises `IndexError`.

### Methods you'll use most

| Method | Example | Result |
| --- | --- | --- |
| `strip()` / `lstrip()` / `rstrip()` | `"  hi \n".strip()` | `'hi'` (ends only) |
| `lower()` / `upper()` / `title()` | `"Hi".lower()` | `'hi'` |
| `replace(old, new)` | `"a-b".replace("-", "_")` | `'a_b'` |
| `startswith()` / `endswith()` | `"file.csv".endswith(".csv")` | `True` |
| `count(x)` | `"Hello".count("l")` | `2` |
| `find(x)` | `"Hello".find("z")` | `-1` (not found) |
| `index(x)` | `"Hello".index("z")` | `ValueError` |
| `isdigit()` / `isalpha()` / `isalnum()` | `"12.5".isdigit()` | `False` |
| `x in s` | `"ell" in "Hello"` | `True` |

### `split` and `join`

```python
print("id,name,city".split(","))     # ['id', 'name', 'city']
print("a  b   c".split())            # ['a', 'b', 'c']               any whitespace
print("a  b   c".split(" "))         # ['a', '', 'b', '', '', 'c']   every single space
print("2026-12-18".split("-", 1))    # ['2026', '12-18']             at most once
print(" ".join(["data", "rocks"]))   # data rocks
print(",".join(str(n) for n in [1, 2, 3]))   # 1,2,3   join needs strings
```

Syntax is `separator.join(items)`. In loops, collect pieces in a list and `join` once (O(n)) instead of `+=` (O(n²)).

### f-strings

| Format | Example | Result |
| --- | --- | --- |
| `:.2f` | `f"{92.4567:.2f}"` | `92.46` |
| `:,` | `f"{1234567:,}"` | `1,234,567` |
| `:>8` / `:<8` / `:^8` | `f"[{'Ravi':>8}]"` | `[    Ravi]` |
| `:03d` | `f"{7:03d}"` | `007` |
| `:.1%` | `f"{0.256:.1%}"` | `25.6%` |
| `{x=}` | `f"{name=}"` | `name='Ravi'` |

### Comparing strings

- `ord("A") == 65`, `ord("a") == 97`, `chr(66) == "B"`. Uppercase sorts before lowercase.
- `"Zebra" < "apple"` is `True`; `"10" < "9"` is `True` (character by character).
- Case-insensitive sort: `sorted(words, key=str.lower)`.
- Raw strings keep backslashes: `r"C:\new\test"`.

---

## Exercise: palindrome (ignoring case, spaces, punctuation)

Plan: **clean** (letters and digits, lowercase), then **check**.

```python
def clean(s):
    chars = []
    for ch in s:                     # loop over characters
        if ch.isalnum():
            chars.append(ch.lower())
    return "".join(chars)


def is_palindrome(s):
    cleaned = clean(s)
    return cleaned == cleaned[::-1]


def is_palindrome_two_pointers(s):
    cleaned = clean(s)
    left, right = 0, len(cleaned) - 1
    while left < right:
        if cleaned[left] != cleaned[right]:
            return False
        left += 1
        right -= 1
    return True


for t in ["Race car", "A man, a plan, a canal: Panama", "hello", ""]:
    print(repr(t), is_palindrome(t), is_palindrome_two_pointers(t))
```

Output: `True True`, `True True`, `False False`, `True True`

---

## Exercise: longest common prefix (vertical scanning)

```
flower   f l o w e r
flow     f l o w
flight   f l i g h t
         ✓ ✓ ✗   → "fl"
```

```python
def longest_common_prefix(words):
    if not words:
        return ""
    shortest = min(words, key=len)        # prefix can't be longer
    for i in range(len(shortest)):        # each column
        ch = shortest[i]
        for word in words:                # each word (singular!)
            if word[i] != ch:
                return shortest[:i]       # everything before the mismatch
    return shortest


for t in [["flower", "flow", "flight"], ["dog", "racecar", "car"], ["ab", "a"], []]:
    print(t, repr(longest_common_prefix(t)))
```

Output: `'fl'`, `''`, `'a'`, `''`

O(S) time where S is the total number of characters; O(1) extra space.

---

## Mistakes log

| Mistake | What happened | Rule |
| --- | --- | --- |
| Used `str()` in `digit_sum` | Broke the "no strings" constraint | Read constraints back before coding |
| `for w in length:` | `TypeError: 'int' object is not iterable` | Loop over a sequence or `range(n)`, never a plain number |
| `s.strip()` to remove all spaces | Only removes spaces at the ends | Filter characters with `isalnum()` |
| `for words in words:` | List overwritten by one word → "string index out of range" | Plural for the collection, singular for the item |
| Single-missing formula on 2+ missing | Silently wrong answer | Ask how many are missing; use a set for the general case |

## Habits

1. Say the plan out loud, then write it as comments before coding.
2. Test edge cases: empty input, one item, nothing to find, everything the same.
3. State time and space complexity at the end.
4. Read the exact words of an error message before changing code.
5. Practise with editor suggestions turned off.
