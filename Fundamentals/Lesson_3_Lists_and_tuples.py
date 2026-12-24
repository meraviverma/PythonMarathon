#1. Lists are mutable, and variables point to them

# The idea: a list is an ordered collection that you can change: add, remove 
# and replace items. That's the opposite of strings (Lesson 2). 
# There's an important consequence: when you write b = a, you don't get a copy. 
# You get a second name for the same list.

nums = [10, 20, 30]
nums[0] = 99                      # lists CAN be changed in place
print(nums)

# [99, 20, 30]


mixed = [1, "two", 3.0, [4, 5]]   # any types, even a list inside a list
print(mixed[3][1], len(mixed))

#5 4

a = [1, 2, 3]
b = a                             # b is the SAME list, not a copy
b.append(4)
print(a, b, a is b)

## VVIP : makes a NEW list
c = a[:]
print(a,c, a is c)                          # a slice makes a NEW list (a copy)
c.append(5)
print(a, c, a is c)

#2. List methods: adding and removing

# The idea: these are the methods you'll use every day. Watch out for the difference between 
# append and extend. Also note that most methods change the list in place and return None.

items = ["a", "b"]

items.append("c")            # add ONE item to the end
print(items)

items.extend(["d", "e"])     # add EACH item from another list
print(items)

items.append(["x", "y"])     # append adds the whole list as ONE item
print(items)

items.insert(0, "start")     # insert at a position
print(items)

items.remove("b")            # remove the first matching VALUE
print(items)

last = items.pop()           # remove and RETURN the last item
print(last, items)

first = items.pop(0)         # remove and return the item at index 0
print(first, items)

print(items.index("c"), items.count("a"))   # position of a value / how many

try:
    items.remove("zzz")
except ValueError as e:
    print("ValueError:", e)

print(items.append("f"))     # methods that change the list return None

scores = [70, 95, 82, 60]
result = scores.sort()               # sorts in place, returns None
print(result, scores)

scores = [70, 95, 82, 60]
new = sorted(scores)                 # new list; original unchanged
print(new, scores)

print(sorted(scores, reverse=True))  # largest first

words = ["banana", "kiwi", "apple", "fig"]
print(sorted(words, key=len))        # sort by length

employees = [("Asha", 30, 90000), ("Ravi", 25, 85000), ("Meena", 30, 70000)]
print(sorted(employees, key=lambda e: e[2]))            # by salary
print(sorted(employees, key=lambda e: (e[1], -e[2])))   # by age, then salary high->low

print(sorted(["b", "a", "c"])[::-1], list(reversed([1, 2, 3])))

# 4. A trap: multiplying a list of lists

# The idea: [0] * 3 is a quick way to make [0, 0, 0]. But [[0] * 3] * 3 
# does not make a 3×3 grid of independent rows. It makes three references to the same row.

row = [0] * 3
print(row)

grid_bad = [[0] * 3] * 3
grid_bad[0][0] = 1             # change ONE cell...
print(grid_bad)                # ...and every row changes!

grid_good = [[0] * 3 for _ in range(3)]
grid_good[0][0] = 1
print(grid_good)


##5. Tuples: immutable lists

# The idea: a tuple is like a list, but it can't be changed after it's created, just 
# like a string. Use a tuple for a fixed group of values that belong together, 
# such as a point (x, y), a database row, or several return values.

point = (3, 4)
print(point[0], len(point))

try:
    point[0] = 10
except TypeError as e:
    print("TypeError:", e)

# The comma makes a tuple, not the brackets
not_tuple = (5)
real_tuple = (5,)
also_tuple = 5,
print(type(not_tuple), type(real_tuple), type(also_tuple))

# Unpacking: one value per variable
x, y = point
print(x, y)

# Swapping two variables with no temp variable
a, b = 1, 2
a, b = b, a
print(a, b)

# Star unpacking: grab "the rest"
first, *middle, last = [1, 2, 3, 4, 5]
print(first, middle, last)

# _ for values you don't need
name, _, salary = ("Ravi", 25, 85000)
print(name, salary)

# A tuple can contain a list, and THAT list can still change
t = (1, [2, 3])
t[1].append(4)
print(t)

# Tuples can be dictionary keys; lists cannot
locations = {(28.6, 77.2): "Delhi"}
print(locations[(28.6, 77.2)])
try:
    {[1, 2]: "x"}
except TypeError as e:
    print("TypeError:", e)

# [99, 20, 30]
# 5 4
# [1, 2, 3, 4] [1, 2, 3, 4] True
# [1, 2, 3, 4] [1, 2, 3, 4, 5] False
# ['a', 'b', 'c']
# ['a', 'b', 'c', 'd', 'e']
# ['a', 'b', 'c', 'd', 'e', ['x', 'y']]
# ['start', 'a', 'b', 'c', 'd', 'e', ['x', 'y']]
# ['start', 'a', 'c', 'd', 'e', ['x', 'y']]
# ['x', 'y'] ['start', 'a', 'c', 'd', 'e']
# start ['a', 'c', 'd', 'e']
# 1 1
# ValueError: list.remove(x): x not in list
# None
# None [60, 70, 82, 95]
# [60, 70, 82, 95] [70, 95, 82, 60]
# [95, 82, 70, 60]
# ['fig', 'kiwi', 'apple', 'banana']
# [('Meena', 30, 70000), ('Ravi', 25, 85000), ('Asha', 30, 90000)]
# [('Ravi', 25, 85000), ('Asha', 30, 90000), ('Meena', 30, 70000)]
# ['c', 'b', 'a'] [3, 2, 1]
# [0, 0, 0]
# [[1, 0, 0], [1, 0, 0], [1, 0, 0]]
# [[1, 0, 0], [0, 0, 0], [0, 0, 0]]
# 3 2
# TypeError: 'tuple' object does not support item assignment
# <class 'int'> <class 'tuple'> <class 'tuple'>
# 3 4
# 2 1
# 1 [2, 3, 4] 5
# Ravi 85000
# (1, [2, 3, 4])
# Delhi
# TypeError: unhashable type: 'list'




