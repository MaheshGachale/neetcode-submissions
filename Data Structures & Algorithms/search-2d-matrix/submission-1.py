class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for r in range(len(matrix)): # r is row
            for c in range(len(matrix[0])): # c is column
                if matrix[r][c] == target:
                    return True
        return False                  