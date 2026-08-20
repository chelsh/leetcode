class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last = {}
        left = 0
        maxLength = 0

        for right, char in enumerate(s):
            if char in last and left <= last[char]:
                left = last[char] + 1
            last[char] = right
            maxLength = max(maxLength, right - left + 1)

        return maxLength