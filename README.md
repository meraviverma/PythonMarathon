# PythonMarathon

# Interview Question


What's the difference between a list and a tuple? When would you use each?
What's the difference between list.sort() and sorted(list)?
Why does grid = [[0] * 3] * 3 behave strangely when you change one cell?


- Q) Why does a set lose the order?

A set doesn't store items in the order you added them. It places each item based on its hash (a number Python calculates from the value), because that makes x in s an O(1) lookup. (Lesson 24 explains hashing.)

For small integers, the hash is the number itself, so the set looks sorted: {1, 2, 3}. That's a coincidence, not a promise.
For strings, the order looks random, like {'cherry', 'apple', 'banana'} above. It can even change each time you run the program.

So: a set is the right tool for remembering what you've seen, but the wrong tool for keeping the order.

The rule: whenever a problem says "keep the order," set() alone can't be the answer. Use a set only to remember what you've seen, and a list to build the result:



Why is looking up a key in a dict O(1), while x in list is O(n)?
What's the difference between d[key], d.get(key) and d.setdefault(key, default)?
Why can a tuple be a dict key but a list can't?


Model answers
A dict stores each key at a position calculated from its hash, so Python jumps straight to where the key should be: O(1) on average. A list has no such index for values, so x in list must compare x with each item from the start until it finds a match: O(n).
d[key] returns the value or raises KeyError if the key is missing. d.get(key, default) returns the value, or default (None if you don't give one) without changing the dict. d.setdefault(key, default) returns the value if the key exists. If it doesn't, it inserts key: default into the dict and returns default. That's why it's used for grouping.
A dict finds a key by its hash, so the key must never change after it's stored. Tuples are immutable, so their hash stays fixed. Lists are mutable: if a list key changed, its hash would change and the dict couldn't find it any more. So Python makes lists unhashable and refuses them as keys.



