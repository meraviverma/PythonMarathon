def area(width, height):
    """Return the area of a rectangle."""
    return width * height


print(area(3, 4))  # positional arguments
print(area(height=4, width=3))  # keyword arguments, any order


def greet(name):
    print("Hello", name)  # prints, but returns nothing


result = greet("Ravi")
print(result)


def min_max(nums):
    return min(nums), max(nums)  # "two" return values


low, high = min_max([4, 9, 2])
print(low, high, min_max([4, 9, 2]))


def check_age(age):
    if age < 0:
        return "invalid"  # early return
    if age < 18:
        return "minor"
    return "adult"


print(check_age(-1), check_age(10), check_age(30))
print(area.__doc__)


# 12
# 12
# Hello Ravi
# None
# 2 9 (2, 9)
# invalid minor adult
# Return the area of a rectangle.

# Explanation:

# Parameters vs arguments: width and height are parameters, the names in the definition. 3 and 4 are arguments, the values you pass in.
# Positional vs keyword: area(3, 4) matches arguments by position. area(height=4, width=3) matches them by name, so the order doesn't matter. Keyword arguments make calls easier to read, for example connect(host="db", port=5432) rather than connect("db", 5432).
# print vs return is a very common beginner confusion. greet prints "Hello Ravi", but has no return, so it gives back None. Printing shows a value on screen. Returning hands it back to the caller to use. That was your mistake #8 in dedupe.
# Returning "two values" really returns one tuple, (2, 9), which the caller unpacks (Lesson 3).
# Early return: check_age returns as soon as it knows the answer. This avoids deeply nested if/else blocks and is a habit of clean code.
# Docstring: a string on the first line of a function describes what it does. Tools and IDEs read it, and help(area) shows it. Write one for any function someone else will use.


def power(base, exp=2):
    return base**exp


print(power(5), power(5, 3), power(base=2, exp=10))


# THE TRAP: a list as a default
def add_item(item, bucket=[]):
    bucket.append(item)
    return bucket


print(add_item("a"))
print(add_item("b"))  # expected ['b']... but look!


# THE FIX: use None, create the list inside
def add_item_fixed(item, bucket=None):
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket


print(add_item_fixed("a"))
print(add_item_fixed("b"))


#####################################################3

total = 100


def show():
    print("inside:", total)  # reading a global: fine


show()


def change():
    total = 5  # creates a NEW local total
    print("inside change:", total)


change()
print("outside:", total)  # the global is untouched


def broken():
    try:
        total += 1  # read AND assign the same name
    except UnboundLocalError as e:
        print("UnboundLocalError:", e)


broken()


# The clean way: pass in, return out
def add_to(t, amount):
    return t + amount


total = add_to(total, 1)
print(total)

# inside: 100
# inside change: 5
# outside: 100
# UnboundLocalError: cannot access local variable 'total' where it is not associated with a value
# 101

###4. Exceptions: what happens when something goes wrong


print(int("42"))

for text in ["42", "4.5", "abc"]:
    try:
        print(int(text))
    except ValueError as e:
        print("ValueError:", e)

print("program keeps running")


# 42
# 42
# ValueError: invalid literal for int() with base 10: '4.5'
# ValueError: invalid literal for int() with base 10: 'abc'
# program keeps running


def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("cannot divide by zero")
        return None
    except TypeError as e:
        print("bad types:", e)
        return None
    else:
        print("division ok")
        return result
    finally:
        print("finally runs every time")


print(safe_divide(10, 2))
print("---")
print(safe_divide(10, 0))
print("---")
print(safe_divide(10, "x"))


# division ok
# finally runs every time
# 5.0
# ---
# cannot divide by zero
# finally runs every time
# None
# ---
# bad types: unsupported operand type(s) for /: 'int' and 'str'
# finally runs every time
# None


def parse(value):
    try:
        return int(value)
    except (ValueError, TypeError):  # several types in one
        return None


print(parse("7"), parse("seven"), parse(None))

try:
    nums = [1, 2]
    print(nums[5])
except Exception as e:
    print(type(e).__name__, "->", e)

try:
    d = {"a": 1}
    d["b"]
except LookupError as e:  # parent of KeyError and IndexError
    print("LookupError caught:", type(e).__name__, e)

print(
    issubclass(KeyError, LookupError),
    issubclass(IndexError, LookupError),
    issubclass(ValueError, Exception),
)

# 7 None None
# IndexError -> list index out of range
# LookupError caught: KeyError 'b'
# True True True


def set_age(age):
    if not isinstance(age, int):
        raise TypeError(f"age must be an int, got {type(age).__name__}")
    if age < 0:
        raise ValueError(f"age cannot be negative: {age}")
    return age


for v in [30, -5, "30"]:
    try:
        print("ok:", set_age(v))
    except (TypeError, ValueError) as e:
        print(type(e).__name__, "->", e)


# Your own exception type
class InvalidRecordError(Exception):
    """Raised when a data record fails validation."""


def validate(record):
    if "id" not in record:
        raise InvalidRecordError(f"missing id: {record}")
    return True


for r in [{"id": 1, "name": "Asha"}, {"name": "Ravi"}]:
    try:
        validate(r)
        print("valid:", r)
    except InvalidRecordError as e:
        print("rejected ->", e)


# Wrapping a low-level error in a meaningful one
def load(text):
    try:
        return int(text)
    except ValueError as e:
        raise InvalidRecordError(f"bad number {text!r}") from e


try:
    load("x1")
except InvalidRecordError as e:
    print(e, "| caused by:", repr(e.__cause__))

# ok: 30
# ValueError -> age cannot be negative: -5
# TypeError -> age must be an int, got str
# valid: {'id': 1, 'name': 'Asha'}
# rejected -> missing id: {'name': 'Ravi'}
# bad number 'x1' | caused by: ValueError("invalid literal for int() with base 10: 'x1'")

config = {"host": "db.local"}

# LBYL: Look Before You Leap (check first)
if "port" in config:
    port = config["port"]
else:
    port = 5432
print(port)

# EAFP: Easier to Ask Forgiveness than Permission (try, then handle)
try:
    port = config["port"]
except KeyError:
    port = 5432
print(port)

# Best here: a built-in that already handles it
print(config.get("port", 5432))


# 12
# 12
# Hello Ravi
# None
# 2 9 (2, 9)
# invalid minor adult
# Return the area of a rectangle.
# 25 125 1024
# ['a']
# ['a', 'b']
# ['a']
# ['b']
# inside: 100
# inside change: 5
# outside: 100
# UnboundLocalError: local variable 'total' referenced before assignment
# 101
# 42
# 42
# ValueError: invalid literal for int() with base 10: '4.5'
# ValueError: invalid literal for int() with base 10: 'abc'
# program keeps running
# division ok
# finally runs every time
# 5.0
# ---
# cannot divide by zero
# finally runs every time
# None
# ---
# bad types: unsupported operand type(s) for /: 'int' and 'str'
# finally runs every time
# None
# 7 None None
# IndexError -> list index out of range
# LookupError caught: KeyError 'b'
# True True True
# ok: 30
# ValueError -> age cannot be negative: -5
# TypeError -> age must be an int, got str
# valid: {'id': 1, 'name': 'Asha'}
# rejected -> missing id: {'name': 'Ravi'}
# bad number 'x1' | caused by: ValueError("invalid literal for int() with base 10: 'x1'")
# 5432
# 5432
# 5432
