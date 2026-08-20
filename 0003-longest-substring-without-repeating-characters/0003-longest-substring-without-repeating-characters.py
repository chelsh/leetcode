class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max = 0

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
                    
            max = length if length > max else max
        
        return max