def digit_sum(n):
    """
    Calculate the sum of the digits of a given integer n.

    Parameters:
    n (int): The integer whose digits will be summed.

    Returns:
    int: The sum of the digits of n.
    """
    return sum(int(digit) for digit in str(abs(n)))

def digit_sum_1(num):
    n=abs(num)
    sum=0
    while n>0:
        sum+=n%10
        n//=10
    return sum

def find_missing_num(nums):
    """
    """
    n=len(nums)
    expected_sum=n*(n+1)//2
    actual_sum=sum(nums)
    missing_number=expected_sum-actual_sum
    return missing_number
    

if __name__ == "__main__":
    # Test cases for the digit_sum function
    test_numbers = [9875, -123, 0, 78910, -98765]
    for number in test_numbers:
        print(f"The sum of the digits of {number} is {digit_sum(number)}")
    for number in test_numbers:
        print(f"The sum of the digits of {number} is {digit_sum_1(number)}")
    test_missing=[[3,0,1],[0,1],[9,6,4,2,3,5,7,0,1]]
    for nums in test_missing:
        print(f"The missing number in {nums} is {find_missing_num(nums)}")