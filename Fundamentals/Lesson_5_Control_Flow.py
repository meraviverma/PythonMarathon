#1. if / elif / else, and short forms

def grade(score):
    if score >= 90:
        return "A"
    elif score >= 75:
        return "B"
    elif score >= 50:
        return "C"
    else:
        return "F"

for s in [95, 80, 50, 12]:
    print(s, grade(s))

age = 25
print(18 <= age < 60)                          # chained comparison
status = "adult" if age >= 18 else "minor"     # one-line if/else
print(status)

name = ""
print(name or "anonymous")                     # fallback when empty

items = []
if not items:                                  # truthiness check
    print("empty list")


# Output

# 95 A
# 80 B
# 50 C
# 12 F
# True
# adult
# anonymous
# empty list

######################

#2. for loops and range()

print(list(range(5)))            # 0 up to (not including) 5
print(list(range(2, 6)))         # start at 2
print(list(range(0, 10, 3)))     # step of 3
print(list(range(5, 0, -1)))     # counting DOWN
print(list(reversed([1, 2, 3])))

nums = [10, 20, 30]
for i in range(len(nums) - 1, -1, -1):     # positions, last to first
    print(i, nums[i], end=" | ")
print()

##Output

# [0, 1, 2, 3, 4]
# [2, 3, 4, 5]
# [0, 3, 6, 9]
# [5, 4, 3, 2, 1]
# [3, 2, 1]
# 2 30 | 1 20 | 0 10 |

## 3. while loops: when you don't know how many times

# Count the digits of a number
n = 9875
digits = 0
while n > 0:
    n //= 10          # chop off the last digit
    digits += 1
print(digits)

# How many years until money doubles at 10% a year?
balance = 1000
years = 0
while balance < 2000:
    balance *= 1.10
    years += 1
print(years, round(balance, 2))

# Keep trying until something succeeds
attempts = ["abc", "", "xyz", "ok"]
i = 0
while True:              # loop "forever"...
    value = attempts[i]
    i += 1
    if value == "ok":
        print("got ok after", i, "tries")
        break            # ...until we break out



#4. break and continue


for x in [3, 8, -1, 5, 0, 7]:
    if x < 0:
        print("negative found, stopping")
        break
    print("processing", x)

print("---")

for x in [3, 0, 8, 0, 5]:
    if x == 0:
        continue                  # skip zeros, avoid dividing by 0
    print("10 /", x, "=", 10 / x)


#5. for … else: the classic trick question

def find_first_negative(nums):
    for x in nums:
        if x < 0:
            print("found", x)
            break
    else:                          # runs only if there was NO break
        print("no negatives")

find_first_negative([4, -2, 7])
find_first_negative([4, 2, 7])

n = 15
for d in range(2, n):
    if n % d == 0:
        print(n, "is divisible by", d)
        break
else:
    print(n, "is prime")


#
# A faster prime check, the way interviewers want it:

def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):   # only up to the square root
        if n % d == 0:
            return False
    return True

print([n for n in range(20) if is_prime(n)])

#6. enumerate and zip

names = ["Asha", "Ravi", "Meena"]
ages = [30, 25, 28]

for name, age in zip(names, ages):
    print(name, age)

print(list(zip(names, ages)))
print(dict(zip(names, ages)))

cities = ["Delhi", "Pune"]                    # shorter list!
print(list(zip(names, cities)))
try:
    list(zip(names, cities, strict=True))     # Python 3.10+
except ValueError as e:
    print("ValueError:", e)

pairs = [("Asha", 30), ("Ravi", 25)]
n, a = zip(*pairs)                            # "unzip"
print(n, a)

for i, (name, age) in enumerate(zip(names, ages), start=1):
    print(f"{i}. {name} ({age})")

nums = [1, 3, 6, 10]
print([b - a for a, b in zip(nums, nums[1:])])          # neighbour differences
print(all(a <= b for a, b in zip(nums, nums[1:])))      # is it sorted?


# Output

# Asha 30
# Ravi 25
# Meena 28
# [('Asha', 30), ('Ravi', 25), ('Meena', 28)]
# {'Asha': 30, 'Ravi': 25, 'Meena': 28}
# [('Asha', 'Delhi'), ('Ravi', 'Pune')]
# ValueError: zip() argument 2 is shorter than argument 1
# ('Asha', 'Ravi') (30, 25)
# 1. Asha (30)
# 2. Ravi (25)
# 3. Meena (28)
# [2, 3, 4]
# True

# 7. Nested loops, and breaking out of them


grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
target = 5

# Option 1: a flag
found = False
for r, row in enumerate(grid):
    for c, value in enumerate(row):
        if value == target:
            found = True
            break               # exits the INNER loop only
    if found:
        break                   # so break the outer one too
print(found, r, c)

# Option 2 (cleaner): put it in a function and return
def find(grid, target):
    for r, row in enumerate(grid):
        for c, value in enumerate(row):
            if value == target:
                return (r, c)   # exits BOTH loops at once
    return None

print(find(grid, 5), find(grid, 42))

# 8. Two loop traps

# Trap 1: the loop variable lives on after the loop
for i in range(3):
    pass
print(i)

# Trap 2: changing a list while looping over it
nums = [1, 2, 3, 4]
for x in nums:
    if x % 2 == 0:
        nums.remove(x)
print(nums)                     # looks right... by luck

nums = [1, 2, 2, 3]
for x in nums:
    if x == 2:
        nums.remove(x)
print(nums)                     # WRONG: one 2 survives

nums = [1, 2, 2, 3]
nums = [x for x in nums if x != 2]      # the safe way
print(nums)


# 95 A
# 80 B
# 50 C
# 12 F
# True
# adult
# anonymous
# empty list
# [0, 1, 2, 3, 4]
# [2, 3, 4, 5]
# [0, 3, 6, 9]
# [5, 4, 3, 2, 1]
# [3, 2, 1]
# 2 30 | 1 20 | 0 10 | 
# 4
# 8 2143.59
# got ok after 4 tries
# processing 3
# processing 8
# negative found, stopping
# ---
# 10 / 3 = 3.3333333333333335
# 10 / 8 = 1.25
# 10 / 5 = 2.0
# found -2
# no negatives
# 15 is divisible by 3
# [2, 3, 5, 7, 11, 13, 17, 19]
# Asha 30
# Ravi 25
# Meena 28
# [('Asha', 30), ('Ravi', 25), ('Meena', 28)]
# {'Asha': 30, 'Ravi': 25, 'Meena': 28}
# [('Asha', 'Delhi'), ('Ravi', 'Pune')]
# ValueError: zip() argument 2 is shorter than argument 1
# ('Asha', 'Ravi') (30, 25)
# 1. Asha (30)
# 2. Ravi (25)
# 3. Meena (28)
# [2, 3, 4]
# True
# True 1 1
# (1, 1) None
# 2
# [1, 3]
# [1, 2, 3]
# [1, 3]