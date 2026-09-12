class Solution:
    def maxArea(self, height: List[int]) -> int:
        length = len(height)
        left = {}
        right = {}

        lmax = 0
        rmax = 0
        for i in range(length-1):
            if height[i] > lmax:
                left[i] = height[i]
                lmax = height[i]
        for j in range(length-1, 0, -1):
            if height[j] > rmax:
                right[j] = height[j]
                rmax = height[j]

        maximum = 0
        for l in left:
            for r in right:
                if r > l:
                    extent = (r-l) * min(left[l], right[r])
                    maximum = max(maximum, extent)

        return maximum