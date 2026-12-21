# Exercise 1: palindrome check (problem #5). Write is_palindrome(s) 
# that returns True if the string reads the same forwards and backwards, 
# ignoring case, spaces and punctuation.

def is_palindrome(s):
    """
    check if string are palindrome
    """
    new_string=clean(s)

    return new_string==new_string[::-1]

def clean(s):
    chars=[]
    for ch in s:
        if ch.isalnum(): #letter or digit keep it
            chars.append(ch.lower())
    return "".join(chars)

def is_palindrome_two_pointer(s):
    cleaned=clean(s)
    left=0
    right=len(cleaned) - 1
    while left < right:
        if cleaned[left] != cleaned[right]:
            return False
        left += 1
        right -= 1
    return True

# Exercise 2: Exercise 2: longest common prefix (problem #10). Write longest_common_prefix(words)
#  that returns the longest starting text shared by every word in the list.
#Hint: the prefix can't be longer than the shortest word. 
# Compare position by position and stop at the first mismatch.
def longest_common_prefix(words):
    if not words:
        return ""

    shortest=min(words,key=len)

    for i in range(len(shortest)):
        ch=shortest[i]

        for word in words:
            if word[i]!=ch:
                return shortest[:i]
    return shortest



if __name__=="__main__":
    string=" awe ewa"
    print(is_palindrome(string))
    print(clean("A man, a plan, a canal: Panama"))
    tests = ["Race car", "A man, a plan, a canal: Panama", "hello", "", " awe ewa"]
    for t in tests:
        print(repr(t), "->", is_palindrome(t),is_palindrome_two_pointer(t))

    tests = [
        ["flower", "flow", "flight"],
        ["dog", "racecar", "car"],
        ["interview"],
        [],
        ["ab", "a"],
        ["same", "same"],
    ]
    for t in tests:
        print(t, "->", repr(longest_common_prefix(t)))