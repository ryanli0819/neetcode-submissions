class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        res = []
        seen = {}
        for i,num in enumerate(nums):
            want = target - num
            if want in seen:
                res.append(seen[want])
                res.append(i)
            seen[num] = i
        return res