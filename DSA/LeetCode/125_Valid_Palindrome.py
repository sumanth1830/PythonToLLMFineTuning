# 125 Valid Palindrome
# A phrase is a palindrome if, after converting all uppercase letters into lowercase letters
# and removing all non-alphanumeric characters, it reads the same forward and backward.
# Alphanumeric characters include letters and numbers.
# Given a string s, return true if it is a palindrome, or false otherwise.
# Example 1:
# Input: s = "A man, a plan, a canal: Panama"
# Output: true
# Explanation: "amanaplanacanalpanama" is a palindrome.
import re


# def is_valid_palindroms(s):
#     s = re.sub(r'[^a-zA-Z0-9]', '', s).lower()
#     i = 0
#     j = len(s) - 1
#
#     while i < j:
#         if s[i] != s[j]:
#             return False
#         i += 1
#         j -= 1
#
#     return True

def is_valid_palindrome(s):
    i = 0
    j = len(s) - 1
    while i < j:
        # print(s[i], s[j])
        while not s[i].isalnum() and i < j:
            i += 1
        while not s[j].isalnum() and j > i:
            j -= 1

        if s[i].lower() != s[j].lower():
            return False

        i += 1
        j -= 1

    return True

res = is_valid_palindrome(s = "A man, a plan, a canal: Panama")
print(res)

# TC: O(n)
# SC: O(n)
# Updated TC: O(n), SC: O(1)