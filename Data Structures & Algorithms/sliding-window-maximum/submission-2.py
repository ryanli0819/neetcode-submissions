class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # creating a sliding window that increases in size, and for every increase, add the max number in the current bracket.
        q = collections.deque()
        res = []
        l = r = 0

        while r < len(nums):
            while q and nums[q[-1]] < nums[r]:
                q.pop()
            q.append(r)

            if l > q[0]:
                q.popleft()

            if r+1 >= k:
                res.append(nums[q[0]])
                l+=1
            r+=1
        return res
