# Given two strings s and t, return true if t is an anagram of s, and false otherwise.
# Example 1:
# Input: s = "anagram", t = "nagaram"
# Output: true


def valid_anagram(s, t):
    # Anagram means both words are formed using same chars
    C = {}
    if len(s) != len(t):
        return False

    for char in s:
        C[char] = C.get(char, 0) + 1

    for char in t:
        if char not in C or C.get(char) == 0:
            return False

        if char in C:
            C[char] -= 1

    return True




v = valid_anagram("anagram", "nagaram")
print(v)

# Brute Force would be using a dict to store the chars of one pass through s or t
# and then another pass to verify if it's in dict or not
# Use sorting as well, sort both strings and compare char by char, SC would be O(1) then
# Proposed approach TC: O(n), SC:O(n)

# there's a cheaper brute force. O(n³) works, but the usual brute force is O(n²).
# For each letter in s, scan t for a matching letter that hasn't been used yet,
# and mark it as used (or remove it). If no match exists, return False
# sorted(s) creates a new list of all n characters, because Python strings can't be changed in place.
# So sorting both strings takes O(n log n) time and O(n) space, not O(1).
# In a language like C++, where strings can be sorted in place, the space answer would be different
