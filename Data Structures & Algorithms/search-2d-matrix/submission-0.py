class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        #I want to find the max of each axis, and see where the target falls.
        # after finding it, using binary search to locate it.
        #or we could convert the 2D array into a 1D array
        new_matrix = []

        for i in range(len(matrix)):
            for j in range(len(matrix[i])):
                new_matrix.append(matrix[i][j])
        
        return target in new_matrix


        