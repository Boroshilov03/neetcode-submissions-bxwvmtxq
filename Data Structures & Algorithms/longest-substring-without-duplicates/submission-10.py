class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_dict = {}
        longest_substring = 0
        l = 0

        for r in range(len(s)):
            char = s[r]

            if char in char_dict:
                l = max(l, char_dict[char] + 1)

            char_dict[char] = r

            longest_substring = max(longest_substring, r - l + 1)

        return longest_substring