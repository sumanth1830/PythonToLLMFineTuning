# 49. Group Anagrams
# Given an array of strings strs, group the anagrams together.
# You can return the answer in any order.
# Example 1:
# Input: strs = ["eat","tea","tan","ate","nat","bat"]
# Output: [["bat"],["nat","tan"],["ate","eat","tea"]]
#
# Explanation:
#     There is no string in strs that can be rearranged to form "bat".
#     The strings "nat" and "tan" are anagrams as they can be rearranged to form each other.
#     The strings "ate", "eat", and "tea" are anagrams as they can be rearranged to form each other.
from collections import defaultdict


def group_anagrams(strs: list[str]) -> list[list[str]]:
    # result = []
    anagram_words = defaultdict(list)

    for val in strs:
        word_count = [0] * 26
        for char in val:
            index = ord(char) % 97
            word_count[index] += 1
        key = tuple(word_count)
        anagram_words[key].append(val)

    return list(anagram_words.values())

    # for val in strs:
    #     key = ''.join(sorted(val))
    #     if key in C:
    #         C[key] += [val]
    #     else:
    #         C[key] = [val]
    #
    # for value in C.values():
    #     result.append(value)
    #
    # return result


res = group_anagrams(["eat","tea","tan","ate","nat","bat"])
print(res)

# Proposed approach - sort the strings
# Save them as keys with values appending to a list attached to the key
# TC: O(n * klogk), SC: O(n)
# k is the length of the string