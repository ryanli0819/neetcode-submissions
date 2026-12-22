class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        #I want to find the max of each axis, and see where the target falls.
        # after finding it, using binary search to locate it.
        #or we could convert the 2D array into a 1D array
        
        # for i in range(len(matrix)):
        #     if matrix[i][0] <= target <= matrix[i][-1]:
        #         l,r = 0,len(matrix[i])-1

        #         while l <= r:
        #             M = l+(r-l)//2
        #             if matrix[i][M] == target:
        #                 return True
        #             elif matrix[i][M] > target:
        #                 r = M-1
        #             else:
        #                 l = M+1
                        
        # return False
        

        rows, cols = len(matrix),len(matrix[0])
        top, bot = 0, rows - 1

        while top <= bot:
            curr_row = (top+bot)//2
            if target > matrix[curr_row][-1]:
                top = curr_row + 1
            elif target < matrix[curr_row][0]:
                bot = curr_row - 1
            else:
                break
        
        l, r = 0, cols-1
        curr_row = (top+bot)//2
        while l <= r:
            M = l+(r-l)//2
            if matrix[curr_row][M] > target:
                r = M - 1
            elif matrix[curr_row][M] < target:
                l = M + 1
            else:
                return True
        
        return False
