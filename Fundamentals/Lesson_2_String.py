s = "python"

# Indexing: positions start at 0; negative indexes count from the end
print(s[0], s[5], s[-1], s[-2])

# Trying to change a character fails
try:
    s[0] = "P"
except TypeError as e:
    print("TypeError:", e)

# Instead, you build a NEW string
s2 = "P" + s[1:]
print(s2, s)

# Even += creates a new string; the old one is untouched
a = "hi"
b = a          # b points to the same string as a
a += "!"
print(a, b, a is b)

s = "data engineer"

print(s[0:4])      # characters 0, 1, 2, 3
print(s[5:])       # from index 5 to the end
print(s[:4])       # from the start up to (not including) 4
print(s[-8:])      # the last 8 characters
print(s[::2])      # every 2nd character
print(s[::-1])     # step -1: walk backwards = reversed string
print(s[2:100])    # stop beyond the end: no error
print(repr(s[20:]))  # start beyond the end: empty string, no error

raw = "   Hello, World!  \n"
print(repr(raw.strip()))                  # remove whitespace from both ends
print(repr(raw.lstrip()), repr(raw.rstrip()))   # left only / right only

t = "Hello, World!"
print(t.lower(), t.upper(), t.title(), t.swapcase())
print(t.replace("World", "Python"))
print(t.startswith("Hello"), t.endswith("!"))
print(t.count("l"))

# find vs index: same job, different behaviour when not found
print(t.find("World"), t.find("Java"))
try:
    t.index("Java")
except ValueError as e:
    print("ValueError:", e)

# Membership
print("World" in t, "java" in t.lower())

# Checking what kind of characters a string contains
print("12345".isdigit(), "12.5".isdigit(), "abc".isalpha(), "abc123".isalnum(), "   ".isspace())


raw = "   Hello, World!  \n"
print(repr(raw.strip()))                  # remove whitespace from both ends
print(repr(raw.lstrip()), repr(raw.rstrip()))   # left only / right only

t = "Hello, World!"
print(t.lower(), t.upper(), t.title(), t.swapcase())
print(t.replace("World", "Python"))
print(t.startswith("Hello"), t.endswith("!"))
print(t.count("l"))

# find vs index: same job, different behaviour when not found
print(t.find("World"), t.find("Java"))
try:
    t.index("Java")
except ValueError as e:
    print("ValueError:", e)

# Membership
print("World" in t, "java" in t.lower())

# Checking what kind of characters a string contains
print("12345".isdigit(), "12.5".isdigit(), "abc".isalpha(), "abc123".isalnum(), "   ".isspace())

line = "id,name,city,salary"
parts = line.split(",")
print(parts)

print("a  b   c".split())        # no argument: split on any whitespace
print("a  b   c".split(" "))     # split on exactly one space
print("2026-12-18".split("-", 1))   # split at most once

words = ["data", "engineering", "rocks"]
print(" ".join(words))
print("-".join(words))
print(",".join(["1", "2", "3"]))

# join only works with strings
try:
    print(",".join([1, 2, 3]))
except TypeError as e:
    print("TypeError:", e)
print(",".join(str(n) for n in [1, 2, 3]))   # convert first

words = ["spark", "kafka", "delta", "airflow"]

# Slow pattern for large data: new string created on every +=
result = ""
for w in words:
    result += w.upper() + " "
print(repr(result))

# Recommended: collect in a list, join once
pieces = []
for w in words:
    pieces.append(w.upper())
print(" ".join(pieces))

# Even shorter: join with a generator expression
print(" ".join(w.upper() for w in words))

name = "Ravi"
score = 92.4567
count = 1234567

print(f"Hello {name}, score {score:.2f}")    # 2 decimal places
print(f"{count:,}")                          # thousands separator
print(f"[{name:>8}] [{name:<8}] [{name:^8}]")   # right / left / centre in 8 chars
print(f"{7:03d}")                            # pad with zeros to 3 digits
print(f"{0.256:.1%}")                        # as a percentage
print(f"{name=}, {score=:.1f}")              # debug: shows name AND value
print(f"{2 + 3 = }")                         # any expression works

print(ord("A"), ord("a"), chr(66), chr(98))

print("apple" < "banana", "Zebra" < "apple", "10" < "9")

print(sorted(["banana", "apple", "Cherry"]))
print(sorted(["banana", "apple", "Cherry"], key=str.lower))

print("ha" * 3)
print(len("hello"), len(""))

path = r"C:\new\test"     # raw string: backslashes are kept as-is
print(path)
print("C:\new")           # normal string: \n becomes a newline!


# p n n o
# TypeError: 'str' object does not support item assignment
# Python python
# hi! hi False
# data
# engineer
# data
# engineer
# dt nier
# reenigne atad
# ta engineer
# ''
# 'Hello, World!'
# 'Hello, World!  \n' '   Hello, World!'
# hello, world! HELLO, WORLD! Hello, World! hELLO, wORLD!
# Hello, Python!
# True True
# 3
# 7 -1
# ValueError: substring not found
# True False
# True False True True True
# 'Hello, World!'
# 'Hello, World!  \n' '   Hello, World!'
# hello, world! HELLO, WORLD! Hello, World! hELLO, wORLD!
# Hello, Python!
# True True
# 3
# 7 -1
# ValueError: substring not found
# True False
# True False True True True
# ['id', 'name', 'city', 'salary']
# ['a', 'b', 'c']
# ['a', '', 'b', '', '', 'c']
# ['2026', '12-18']
# data engineering rocks
# data-engineering-rocks
# 1,2,3
# TypeError: sequence item 0: expected str instance, int found
# 1,2,3
# 'SPARK KAFKA DELTA AIRFLOW '
# SPARK KAFKA DELTA AIRFLOW
# SPARK KAFKA DELTA AIRFLOW
# Hello Ravi, score 92.46
# 1,234,567
# [    Ravi] [Ravi    ] [  Ravi  ]
# 007
# 25.6%
# name='Ravi', score=92.5
# 2 + 3 = 5
# 65 97 B b
# True True True
# ['Cherry', 'apple', 'banana']
# ['apple', 'banana', 'Cherry']
# hahaha
# 5 0
# C:\new\test
# C:
# ew