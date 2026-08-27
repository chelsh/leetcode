class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        pre = [1] * n
        suf = [1] * n
        result = [0] * n

        for i in range(1, n):
            pre[i] = pre[i-1] * nums[i-1]
        for j in range(n-2, -1, -1):
            suf[j] = suf[j+1] * nums[j+1]

        for k in range(n):
            result[k] = pre[k] * suf[k]

        return result