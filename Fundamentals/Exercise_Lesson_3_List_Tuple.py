# Exercise 1: remove duplicates, keep the order (problem #3). 
# Write dedupe(items) that returns a new list with the duplicates removed, 
# keeping the first occurrence of each item in its original order.

# dedupe([3, 1, 3, 2, 1])        → [3, 1, 2]
# dedupe(["a", "b", "a"])        → ["a", "b"]
# dedupe([])                     → []
# dedupe([5, 5, 5])              → [5]

# Hint: you need to remember which items you've already seen. 
# Checking x in result on a list works, but it's O(n) for each check, 
# which makes the whole thing O(n²). Can you use a set to make each check O(1)? 
# (Sets come properly in Lesson 4, but seen = set(), seen.add(x) and x in seen are all you need.)

def dedupe(item):
    seen=set()
    newlist=[]
    for x in item:
         if x not in seen:
            seen.add(x)
            newlist.append(x)
    return newlist

    
#[0, 1, 0, 3, 12]
def move_zeroes(items):
    write=0
    new_items=items.copy() # I wrote new_items=items that is wrong Review put items[:] or item.copy()
    for x in range(len(items)):
        if items[x] != 0:
            swap_item=new_items[x]
            new_items[x]=new_items[write]
            new_items[write]=swap_item

            #The three-line temp swap is correct. The Python one-liner does 
            # the same job: items[read], items[write] = items[write], items[read].
            write += 1 #write=write+1
    return new_items


if __name__=="__main__":
    for t in [[3, 1, 3, 2, 1], ["a", "b", "a"], [], [5, 5, 5], [10, 4, 10, 7, 4]]:
        print(t, "->", dedupe(t))

    # Move Zero
    print("Move Zero")
    for nums in [[0, 1, 0, 3, 12], [0, 0, 1], [1, 2, 3], [0]]:
        output=move_zeroes(nums)
        print(output)