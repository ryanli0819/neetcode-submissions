class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        curr = [1] * len(nums)

        prefix = 1
        for i in range(len(nums)):
            curr[i] = prefix
            prefix *= nums[i]

        suffix = 1
        for j in range(len(nums)-1,-1,-1):
            curr[j] *= suffix
            suffix *= nums[j]
            
        return curr