class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        #I want to find the max of each axis, and see where the target falls.
        # after finding it, using binary search to locate it.
        #or we could convert the 2D array into a 1D array
        
        for i in range(len(matrix)):
            if min(matrix[i])<= target <=max(matrix[i]):
                l,r = 0,len(matrix[i])-1

                while l <= r:
                    M = l+(r-l)//2
                    if matrix[i][M] == target:
                        return True
                    elif matrix[i][M] > target:
                        r = M-1
                    else:
                        l = M+1
                        
        return False
        