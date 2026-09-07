class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {}

        for n in nums:
            if n not in seen:
                seen[n] = 1
            else:
                seen[n] += 1
        
        result = sorted(seen.items(), key=lambda x: x[1], reverse = True)

        return list(map(lambda x: x[0], result[:k]))