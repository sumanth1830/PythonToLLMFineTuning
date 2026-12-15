# 271. Encode and Decode
# Design two functions:
# The rule is that for any input list, decode(encode(strs)) == strs must be exactly true.
# Examples:
# encode(["neet", "code", "love", "you"])  # → some single string of your design
# decode(that_string)                       # → ["neet", "code", "love", "you"]
#
# decode(encode(["we", "say", ":", "yes"]))  # → ["we", "say", ":", "yes"]
#
# Constraints:
#
# 0 ≤ number of strings ≤ 200
# 0 ≤ length of each string ≤ 200
# Strings can contain any of the 256 ASCII characters, including ,, #, :, spaces and digits.

def encode(strs: list[str]) -> str:
    # turn a list of strings into ONE string
    if len(strs) == 0:
        return ""

    encoded_str = ""
    for word in strs:
        encoded_str += f"{len(word)}#{word}"

    return encoded_str

def decode(s: str) -> list[str]:
    # turn that one string back into the ORIGINAL list
    if len(s) <= 1:
        return []

    original_list = []
    i = 0
    while i < len(s):
        j = i
        while s[j] != "#":
            j += 1
        word_count = int(s[i:j])
        i = j + 1
        word = s[i:i + word_count]
        original_list.append(word)
        i += word_count

    return original_list


# decode(encode(["", ""]))
tests = [["neet","code","love","you"], ["we","say",":","yes"], [], [""], ["",""], ["a#b","4#"], ["1,2", ",,"]]
# tests = [["neet","code","love","you"], ["we","say",":","yes"]]
for t in tests:
    assert decode(encode(t)) == t, f"failed on {t}"
print("all passed")