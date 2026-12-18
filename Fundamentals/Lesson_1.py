import math
from decimal import Decimal, ROUND_HALF_UP

# 1. Types
print(type(10), type(3.14), type(2+3j), type(True))
print(2 ** 100)
print(isinstance(True, int), True + True)

# 2. Division
print(7 / 2, 7 // 2, 7 % 2, divmod(7, 2))
print(-7 // 2, -7 % 2, 7 % -2, divmod(-7, 2))
print(int(-3.7), math.floor(-3.7), math.trunc(-3.7), math.ceil(-3.2))

# 3. Float precision
print(0.1 + 0.2, 0.1 + 0.2 == 0.3, math.isclose(0.1 + 0.2, 0.3))
print(Decimal("0.1") + Decimal("0.2"), Decimal(0.1))

# 4. Rounding
print(round(2.5), round(3.5), round(-2.5), round(2.675, 2))
print(Decimal("2.675").quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))

# 5. Conversions
print(int("42"), int("ff", 16), int("0b101", 0), bin(10), hex(255))
try:
    int("3.5")
except ValueError as e:
    print("ValueError:", e)
nan = float("nan")
print(float("inf") > 10**100, nan == nan, math.isnan(nan))