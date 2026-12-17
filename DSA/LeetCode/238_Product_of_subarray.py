# 238. Product of Array Except Self
# Given an integer array nums, return an array answer such that answer[i]
# is equal to the product of all the elements of nums except nums[i].
# The product of any prefix or suffix of nums is guaranteed to fit in a 32-bit integer.
# You must write an algorithm that runs in O(n) time and without using the division operation.
# Example 1:
# Input: nums = [1,2,3,4]
# Output: [24,12,8,6]

# def product_except_self(nums):
#     product = 1
#     product_when_zero = 1
#     count = 0
#     n = len(nums)
#     for num in nums:
#         if num == 0:
#             count += 1
#         product *= num
#
#     if count == n:
#         return nums
#
#     for num in nums:
#         if num != 0:
#             product_when_zero *= num
#
#
#
#     result = []
#     for num in nums:
#         if product != 0:
#             result.append(product // num)
#         else:
#             if num != 0 or count > 1:
#                 result.append(0)
#             elif num == 0 and count == 1:
#                 result.append(product_when_zero)
#
#     return result

# def product_except_self(nums):
#     n = len(nums)
#     suffix_product = [0] * n
#     suffix_product[-1] = 1
#     prefix_product = [1]
#     result = []
#
#     for index in range(1, n):
#         val = prefix_product[-1] * nums[index - 1]
#         prefix_product.append(val)
#
#     for index in range(n - 2, -1, -1):
#         val = suffix_product[index + 1] * nums[index + 1]
#         suffix_product[index] = val
#
#     for i in range(n):
#         result.append(prefix_product[i] * suffix_product[i])
#
#     print(prefix_product)
#     print(suffix_product)
#     return result

def product_except_self(nums):
    left_product = 1
    right_product = 1
    result = [1]
    n = len(nums)

    for i in range(1, n):
        left_product *= nums[i - 1]
        result.append(left_product)

    for i in range(n - 2, -1, -1):
        right_product *= nums[i + 1]
        result[i] *= right_product

    # print(result)
    return result


# result = product_except_self([1, 2, 3, 4])
# result = product_except_self([-1,1,0,-3,3])
# result = product_except_self([0, 0])
print(result)

# TC : O(n), SC: O(n) as we need to return the array
# But I did with division operator
# Without division operator, I can try using prefix and suffix product arrays and multiply them
# TC: O(n), SC: O(n)