class Solution:
    def findMin(self, nums: List[int]) -> int:
        # given a int arr, either sorted or inserted.
        # we want to identify the smallest num in the arr
        # if inserted, arr split into 2 halves, and the num we looking for is the first num after the left patch. 
        # We want to recognize our position by comparing the current value to the left most value, since if curr >= left most, then we're in left batch, otherwise, we are in right batch.
        res = nums[0]
        l, r = 0, len(nums)-1

        while l <= r:
            if nums[l] < nums[r]:
                res = min(res,nums[l])
                break
            
            m = l+(r-l)//2
            res = min(nums[m],res)

            if nums[m] >= nums[l]:
                l = m+1
            else:
                r = m-1
        
        return res
            

