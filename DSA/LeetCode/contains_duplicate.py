# Given an integer array nums, return true if any value appears at least twice in the array,
# and return false if every element is distinct.
# Example 1:
# Input: nums = [1,2,3,1]
# Output: true
# Explanation:
# The element 1 occurs at the indices 0 and 3.

def contains_duplicate(nums):
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)

    return False


c = contains_duplicate([1, 2, 3, 1])
print(c)


# Brute Force - Two loops O(n^2), SC: O(1)
# Hast Set Approach - O(n), SC: O(n)
# With no SC, Sorting approach - O(nlogn), SC: O(1) in place

# Why set comparison is O(1) average
# a Python set is built on the same hash table as a dict.
# When you call num in seen, Python runs num through a hash function.
# The function turns the value into a number, and that number points straight to
# one slot (a "bucket") in an internal array.
# Python jumps to that slot and checks it, instead of scanning every element.

# The worst case is O(n). If many values hash to the same slot (a collision),
# Python has to check those entries one after another.
# Python resizes the table and spreads values out to keep this rare,
# which is why we say average O(1).