class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i, n in enumerate(nums):
            wanted_num = target - n
            if wanted_num in seen:
                return [seen[wanted_num],i]
            seen[n] = i