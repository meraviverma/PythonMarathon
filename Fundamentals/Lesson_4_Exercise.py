# Exercise 1: character frequency (problem #2). Write char_count(s) that 
# returns a dict of how many times each character appears. Use the counting pattern from section 3. 
# Don't use Counter.

# char_count("banana")   → {'b': 1, 'a': 3, 'n': 2}
# char_count("")         → {}
# char_count("aaa")      → {'a': 3}


# Exercise 2: first non-repeating character (problem #7, LeetCode 387). 
# Write first_unique(s) that returns the index of the first character 
# that appears exactly once in the string. If there isn't one, return -1.

# first_unique("leetcode")       → 0     ('l' appears once)
# first_unique("loveleetcode")   → 2     ('v')
# first_unique("aabb")           → -1
# first_unique("")               → -1

# Hint: use two passes. In pass 1, count every character (Exercise 1). In pass 2, 
# walk the string again in order and return the first index whose count is 1. 
# Why can't you do it with the counts dict alone? Think about what "first" means.

# Complexity goal: O(n) time. A solution that calls s.count(ch) inside a loop is O(n²). Spot why.
                                                                                 
def char_count(items):
    counts = {}
    for ch in items:
        counts[ch] = counts.get(ch,0) + 1
    return counts

def first_unique(s):
    counts = {}
    for ch in s:
        counts[ch] = counts.get(ch,0) + 1

    for i,ch in enumerate(s):
        if counts[ch] == 1:
            return i

    return -1
    

if __name__ == "__main__":
    tests = ["banana","","aaa"]
    for t in tests:
        print(f"{t!r} --> {char_count(t)}")
    for t in ["leetcode", "loveleetcode", "aabb", "","aabc","zzyzx"]:
        print(f"{t!r} -> {first_unique(t)}")