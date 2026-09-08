class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i, j = 0, len(numbers)-1
        while numbers[i] + numbers[j] != target:
            total = numbers[i]+numbers[j]
            if total < target:
                i += 1
            elif total > target:
                j -= 1
        return [i+1,j+1]