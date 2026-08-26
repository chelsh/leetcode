class Solution:
    def convert(self, s: str, numRows: int) -> str:
        length = len(s)
        cols = []
        c = 0
        result = ""

        if length == 1 or numRows == 1:
            return s

        while c < length:
            cols.append(c)
            result += s[c]
            c += 2 * numRows - 2
        
        for i in range(1, numRows):
            for j in range(len(cols)):
                cols[j] += 1

            for cur, col in enumerate(cols):
                if col < length:
                    result += s[col]
                    nextIdx = col + 2 * (numRows - i - 1)
                    if nextIdx != col and nextIdx < length:
                        result += s[nextIdx]

        return result