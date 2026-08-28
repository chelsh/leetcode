class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        s = set(nums)
        return False if len(nums) == len(s) else True