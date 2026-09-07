class Solution:
    def isPalindrome(self, s: str) -> bool:
        ns = ""
        for c in s:
            cur = ord(c)
            if 65 <= cur and cur <= 90:
                ns += c.lower()
            elif 97 <= cur and cur <= 122:
                ns += c
            elif 48 <= cur and cur <= 57:
            	ns += c

        if len(ns) <= 1:
            return True
        elif ns == ns[::-1]:
            return True
        else:
            return False