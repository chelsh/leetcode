class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        maxLength = 0

        for i in range(len(s)):
            seen = set()
            seen.add(s[i])
            cur = i+1
            length = 1
            while cur < len(s):
                if s[cur] not in seen:
                    seen.add(s[cur])
                    cur += 1
                    length += 1
                else:
                    break

            maxLength = length if length > maxLength else maxLength
        
        return maxLength