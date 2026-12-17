# 303 Range Sum Query
# Given an integer array nums, handle multiple queries of the following type:
# Calculate the sum of the elements of nums between indices
# left and right inclusive where left <= right.
#
# Implement the NumArray class:
# NumArray(int[] nums) Initializes the object with the integer array nums.
# int sumRange(int left, int right) Returns the sum of the elements of nums
# between indices left and right inclusive (i.e. nums[left] + nums[left + 1] + ... + nums[right]).

# Example 1:
# Input
# ["NumArray", "sumRange", "sumRange", "sumRange"]
# [[[-2, 0, 3, -5, 2, -1]], [0, 2], [2, 5], [0, 5]]
# Output
# [null, 1, -1, -3]
#
# Explanation
# NumArray numArray = new NumArray([-2, 0, 3, -5, 2, -1]);
# numArray.sumRange(0, 2); // return (-2) + 0 + 3 = 1
# numArray.sumRange(2, 5); // return 3 + (-5) + 2 + (-1) = -1
# numArray.sumRange(0, 5); // return (-2) + 0 + 3 + (-5) + 2 + (-1) = -3

class NumArray:

    def __init__(self, nums: list[int]):
        self.nums = nums
        self.prefix_sum = self.calc_prefix()

    def calc_prefix(self):
        n = len(self.nums)
        prefix_sum = [0] * n
        prefix_sum[0] = self.nums[0]
        for i in range(1, n):
            prefix_sum[i] = self.nums[i] + prefix_sum[i - 1]

        # print(prefix_sum)
        return prefix_sum

    def sumRange(self, left: int, right: int) ->     int:
        if left == 0:
            return self.prefix_sum[right]
        else:
            return self.prefix_sum[right] - self.prefix_sum[left - 1]



#
numArray = NumArray([-2, 0, 3, -5, 2, -1])
print(numArray.sumRange(0, 2))
print(numArray.sumRange(2, 5))

# TC: O(n) for calculating prefix sum and O(Q * 1) as we are using prefix sum
# n + number of queries * 1
# SC: O(n) as we are storing prefix sum

# Brute force would be looping over array and then left to right for each query
# TC: O(n * Q * k), SC: O(1)

# using n + 1 length prefix sum array
# But if I had to write it out then I store it in n + 1 array
# then the calculation would be using self.prefix_sum[right + 1] - self.prefix_sum[left]
# directly as we have no problem with i - 1 ending up as - 1 now
# we shall use +1 to both left and right now