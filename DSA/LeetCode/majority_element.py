# Majority Element
# Given an array nums of size n, return the majority element.
#
# The majority element is the element that appears more than ⌊n / 2⌋ times.
# You may assume that the majority element always exists in the array.
# Example 2:
#
# Input: nums = [2,2,1,1,1,2,2]
# Output: 2

def majority_element(nums):
    # majority = {}
    # n = len(nums)
    # for num in nums:
    #     majority[num] = majority.get(num, 0) + 1
    #
    # for key, val in majority.items():
    #     if val > n / 2:
    #         return key
    #
    # return 0
    n = len(nums)
    candidate = nums[0]
    count = 1

    for index in range(1, n):
        if candidate == nums[index]:
            count += 1
        elif candidate != nums[index]:
            count -= 1

        if count == 0:
            candidate = nums[index]
            count = 1

    return candidate



op = majority_element([2,2,1,1,1,2,2])
print(op)

# Brute Force would be counting the counts of each element and verifying if it's > n/2
# TC: O(n ^ 2), SC: O(1)
# Proposed Approach would be
# Store the counts in Hashmap and then return the key with value > n/2
# TC: O(n), SC: O(n)

# Also sort and compare the adjacent elements until they don't match and verify the count
# SC: O(1), TC: O(nlogn)


# A count of 0 means everything so far has canceled out in pairs,
# so the current candidate has no lead in that prefix.
# It could still be the majority overall.
# What matters is that the majority element still has more than half of the remaining elements,
# so starting over is safe.