# Exercise 1: FizzBuzz (problem #6, LeetCode 412). Write fizzbuzz(n) that returns a list of
# strings for the numbers 1 to n:

# multiples of both 3 and 5 → "FizzBuzz"
# multiples of 3 → "Fizz"
# multiples of 5 → "Buzz"
# anything else → the number as a string

# fizzbuzz(15) → ['1', '2', 'Fizz', '4', 'Buzz', 'Fizz', '7', '8', 'Fizz', 'Buzz', '11', 'Fizz', '13', '14', 'FizzBuzz']
# fizzbuzz(1)  → ['1']
# fizzbuzz(0)  → []


# Exercise 2: second largest without sorting (problem #4). Write second_largest(nums)
# that returns the second largest distinct value, using a single loop (no sort, no sorted, no max).
# If there's no second distinct value, return None.

# second_largest([4, 9, 2, 9, 7])     → 7      (9 is largest; the second 9 doesn't count)
# second_largest([5, 5])              → None
# second_largest([1])                 → None
# second_largest([])                  → None
# second_largest([-3, -1, -2])        → -2
# second_largest([2, 10, 10, 3])      → 3

# Hint: keep two variables, first and second, both starting as None. For each number, decide:

# Is it bigger than first? Then the old first becomes second, and this number becomes first.
# Otherwise, is it different from first and bigger than second? Then it becomes second.


def fizzbuzz(num):
    div3_word = "Fizz"
    div5_word = "Buzz"
    div35_word = "FizzBuzz"
    fizzbuzz_list = []

    for i in range(1, num + 1):
        if i % 15 == 0:
            fizzbuzz_list.append(div35_word)
        elif i % 3 == 0:
            fizzbuzz_list.append(div3_word)
        elif i % 5 == 0:
            fizzbuzz_list.append(div5_word)
        else:
            fizzbuzz_list.append(str(i))
    return fizzbuzz_list


def second_largest(num):
    first = None
    second = None

    for i in num:
        if first is None or i > first:
            first, second = i, first
        elif i != first and (second is None or i > second):
            second = i
    return second


if __name__ == "__main__":
    for n in [15, 1, 0]:
        print(n, fizzbuzz(n))
    tests = [[4, 9, 2, 9, 7], [5, 5], [1], [], [-3, -1, -2], [2, 10, 10, 3]]
    for t in tests:
        print(f"{t!r} -> {second_largest(t)!r}")
