emp = {"name": "Ravi", "age": 30, "city": "Noida"}

print(emp["name"])                 # look up a key

print(emp.get("salary"))           # missing key with get -> None
print(emp.get("salary", 0))        # missing key with a default

try:
    emp["salary"]                  # missing key with [] -> error
except KeyError as e:
    print("KeyError:", e)

emp["salary"] = 90000              # add a new key
emp["age"] = 31                    # update an existing key
print(emp)

print("city" in emp, "Noida" in emp, len(emp))

removed = emp.pop("city")          # remove and return the value
print(removed, emp)

del emp["salary"]                  # remove without returning
print(emp)

print(emp.pop("zzz", "not found")) # pop with a default: no error

##########

# Explanation:

# d[key] vs d.get(key) is the most important difference in this lesson:
# emp["salary"] raises a KeyError if the key doesn't exist.
# emp.get("salary") returns None instead, and emp.get("salary", 0) returns your default, 0.
# Use [] when the key must exist, so a missing key is a real bug you want to hear about. Use get when a missing key is normal.
# Adding and updating use the same syntax: emp["salary"] = 90000 adds the key if it's new, or replaces the value if it exists. Keys are unique, so a dict never holds the same key twice.
# in checks keys, not values. "city" in emp is True, but "Noida" in emp is False, because "Noida" is a value. To search the values, use "Noida" in emp.values(). That check is O(n), because values aren't hashed.
# Removing: pop(key) removes the key and gives back its value. del d[key] just removes it. pop(key, default) won't raise an error for a missing key.

###############################

scores = {"asha": 88, "ravi": 72, "meena": 95}

for name in scores:                       # keys only
    print(name, end=" ")
print()

for name, score in scores.items():        # key AND value
    print(f"{name}={score}", end=" ")
print()

print(list(scores.keys()), list(scores.values()))
print(max(scores, key=scores.get), sum(scores.values()))

# Trap: changing a dict while looping over it
try:
    for name in scores:
        if scores[name] < 80:
            del scores[name]
except RuntimeError as e:
    print("RuntimeError:", e)

# Fix: loop over a COPY of the keys
scores = {"asha": 88, "ravi": 72, "meena": 95}
for name in list(scores):
    if scores[name] < 80:
        del scores[name]
print(scores)


# asha ravi meena 
# asha=88 ravi=72 meena=95 
# ['asha', 'ravi', 'meena'] [88, 72, 95]
# meena 255
# RuntimeError: dictionary changed size during iteration
# {'asha': 88, 'meena': 95}
##################################


# Pattern 1: COUNTING
words = ["spark", "kafka", "spark", "delta", "spark", "kafka"]
counts = {}
for w in words:
    counts[w] = counts.get(w, 0) + 1
print(counts)

# Pattern 2: GROUPING (collect items under a key)
orders = [("delhi", 120), ("noida", 80), ("delhi", 50), ("pune", 30), ("noida", 20)]
by_city = {}
for city, amount in orders:
    by_city.setdefault(city, []).append(amount)
print(by_city)

# Pattern 3: GROUP-BY SUM (a mix of both)
totals = {}
for city, amount in orders:
    totals[city] = totals.get(city, 0) + amount
print(totals)

######################################################3

prices = {"apple": 120, "kiwi": 40, "mango": 90}

squares = {n: n * n for n in range(1, 5)}
print(squares)

cheap = {k: v for k, v in prices.items() if v < 100}     # filter
print(cheap)

inverted = {v: k for k, v in prices.items()}             # swap keys and values
print(inverted)

print(sorted(prices.items(), key=lambda kv: kv[1]))      # sort by value
print(dict(sorted(prices.items(), key=lambda kv: kv[1], reverse=True)))

a = {"x": 1, "y": 2}
b = {"y": 20, "z": 30}
print(a | b, {**a, **b})       # merge: b wins on duplicate keys
a.update(b)                    # merge INTO a (changes a)
print(a)

names = ["id", "name"]
values = [7, "Ravi"]
print(dict(zip(names, values)))    # two lists -> dict

############################################

dist = {("delhi", "noida"): 25, ("delhi", "pune"): 1450}   # tuple keys
print(dist[("delhi", "noida")])

try:
    bad = {["delhi", "noida"]: 25}                         # list key
except TypeError as e:
    print("TypeError:", e)

print({1: "int", 1.0: "float", True: "bool"})              # surprise!

###################################33

empty_set = set()
not_a_set = {}                       # this is an empty DICT!
print(type(empty_set), type(not_a_set))

tags = {"python", "sql", "spark"}
tags.add("kafka")
tags.add("python")                   # already there: ignored
print(len(tags), "sql" in tags)

tags.discard("java")                 # not there: no error
try:
    tags.remove("java")              # not there: KeyError
except KeyError as e:
    print("KeyError:", e)
print(sorted(tags))

# Comparing two loads of customer IDs
yesterday = {101, 102, 103, 104}
today = {103, 104, 105}
print(sorted(yesterday & today))     # in both
print(sorted(yesterday | today))     # in either
print(sorted(yesterday - today))     # dropped since yesterday
print(sorted(today - yesterday))     # new today
print(sorted(yesterday ^ today))     # in exactly one
print({103, 104} <= yesterday, yesterday.isdisjoint({200}))


# Ravi
# None
# 0
# KeyError: 'salary'
# {'name': 'Ravi', 'age': 31, 'city': 'Noida', 'salary': 90000}
# True False 4
# Noida {'name': 'Ravi', 'age': 31, 'salary': 90000}
# {'name': 'Ravi', 'age': 31}
# not found
# asha ravi meena 
# asha=88 ravi=72 meena=95 
# ['asha', 'ravi', 'meena'] [88, 72, 95]
# meena 255
# RuntimeError: dictionary changed size during iteration
# {'asha': 88, 'meena': 95}
# {'spark': 3, 'kafka': 2, 'delta': 1}
# {'delhi': [120, 50], 'noida': [80, 20], 'pune': [30]}
# {'delhi': 170, 'noida': 100, 'pune': 30}
# {1: 1, 2: 4, 3: 9, 4: 16}
# {'kiwi': 40, 'mango': 90}
# {120: 'apple', 40: 'kiwi', 90: 'mango'}
# [('kiwi', 40), ('mango', 90), ('apple', 120)]
# {'apple': 120, 'mango': 90, 'kiwi': 40}
# {'x': 1, 'y': 20, 'z': 30} {'x': 1, 'y': 20, 'z': 30}
# {'x': 1, 'y': 20, 'z': 30}
# {'id': 7, 'name': 'Ravi'}
# 25
# TypeError: unhashable type: 'list'
# {1: 'bool'}
# <class 'set'> <class 'dict'>
# 4 True
# KeyError: 'java'
# ['kafka', 'python', 'spark', 'sql']
# [103, 104]
# [101, 102, 103, 104, 105]
# [101, 102]
# [105]
# [101, 102, 105]
# True True

