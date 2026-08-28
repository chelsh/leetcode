class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sd, td = self.createDict(s), self.createDict(t)
        return sd == td

    def createDict(self, s: str) -> dict:
        seen = dict()
        for c in s:
            if c in seen:
                seen[c] += 1
            else:
                seen[c] = 1
        return seen