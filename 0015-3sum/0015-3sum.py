class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        length = len(nums)
        result = set()

        for k in range(1,length-1):
            i,j = 0, length-1
            target = -nums[k]
            
            while True:
                total = nums[i] + nums[j]
                if total == target:
                    result.add((nums[i], nums[k], nums[j]))
                    if i+1 != k:
                        i += 1
                    elif j-1 != k:
                        j -= 1
                    else:
                        break
                elif total < target:
                    if i+1 != k:
                        i += 1
                    else:
                        break
                elif total > target:
                    if j-1 != k:
                        j -= 1
                    else:
                        break

        return list(map(list, result))