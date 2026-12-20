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


if __name__=="__main__":
    string=" awe ewa"
    print(is_palindrome(string))
    print(clean("A man, a plan, a canal: Panama"))
    tests = ["Race car", "A man, a plan, a canal: Panama", "hello", "", " awe ewa"]
    for t in tests:
        print(repr(t), "->", is_palindrome(t))