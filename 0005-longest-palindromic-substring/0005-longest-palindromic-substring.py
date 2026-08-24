class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        maxStr = s[0]
        for i in range(n):
            low, high = i - 1, i + 1
            while 0 <= low and high <= n-1:
                if s[low] == s[high]:
                    if len(maxStr) < len(s[low:high+1]):
                        maxStr = s[low:high+1]
                    low -= 1
                    high += 1
                else:
                    break
        for i in range(n-1):
            low, high = i, i+1
            while 0 <= low and high <= n-1:
                if s[low] == s[high]:
                    if len(maxStr) < len(s[low:high+1]):
                        maxStr = s[low:high+1]
                    low -= 1
                    high += 1
                else:
                    break
        return maxStr