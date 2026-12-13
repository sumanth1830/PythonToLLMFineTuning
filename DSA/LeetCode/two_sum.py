# Two Sum
# You are given an array of integers nums and an integer target,
# return indices of the two numbers such that they add up to target.
# You may assume that each input would have exactly one solution,
# and you may not use the same element twice.
# You can return the answer in any order.

# Input: nums = [2,7,11,15], target = 9
# Output: [0,1]
# Explanation:
# The sum of nums[0] and nums[1] is 2 + 7 = 9, which equals the target.
# Therefore, the indices [0, 1] are returned.


def two_sum(nums, target):
    C = {}
    for index, num in enumerate(nums):
        if num in C:
            return [index, C[num]]
        C[target - num] = index

    return 0


ts = two_sum([2,7,11,15], 17)
print(ts)

# Brute Force
# Two loops where a + b = target, return their indices O(n^2), SC: O(1)
# Proposed approach with Dict
# Store the target - num with index of num, then when encountering num, we return that index, along with stored index
# TC: O(n), SC:O(n)

# Why a dict: it's not about the 2 + 2 case.
# A set handles that fine if you check before inserting, exactly as you did.
# The real reason is that a set only stores values, and the problem asks for indices.
# A dict lets you map value → index, so when you find the match you know where its partner was.