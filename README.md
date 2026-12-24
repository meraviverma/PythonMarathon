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
