# 347. Top K Frequent Elements
# Given an integer array nums and an integer k,
# return the k most frequent elements. You may return the answer in any order.
# Example 3:
# Input: nums = [1,2,1,2,1,2,3,1,3,2], k = 2
# Output: [1,2]
from collections import defaultdict

# def top_k_frequent_elements(nums, k):
#     count_dict = defaultdict(int)
#     for num in nums:
#         count_dict[num] += 1
#
#     sorted(count_dict.items(), key=lambda x: x[1], reverse=True)
#     return list(count_dict.keys())[:k]

def top_k_frequent_elements(nums, k):
    count_dict = defaultdict(int)
    n = len(nums)
    for num in nums:
        count_dict[num] += 1

    counts_list = [[] for _ in range(n)]
    for key, value in count_dict.items():
        counts_list[value - 1].append(key)

    # print(counts_list)
    final_result = []
    for index in range(n-1, -1, -1):
        if counts_list[index]:
            final_result += counts_list[index]

        if len(final_result) >= k:
            return final_result[:k]

    return []



result = top_k_frequent_elements([1,2,1,2,1,2,3,1,3,2,4,5], 3)
print(result)

# Brute Force:
# Count each element occurrences which is O(n^2) and then return the elements whose
# count is greater than k
# SC: O(1), TC: O(n ^ 2)
# Maintain a dict and count the elements as we go
# Loop over dict values and append to result list and return
# TC: O(n ^ 2), SC: O(n)