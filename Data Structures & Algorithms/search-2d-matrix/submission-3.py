class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rowIndex = -1

        for i, r in enumerate(matrix):
            if r[0] <= target and r[-1] >= target:
                rowIndex = i
                break

        if rowIndex == -1:
            return False

        # binary search that row
        row = matrix[rowIndex]

        left = 0
        right = len(row) - 1
        
        while left <= right:
            mid = (left + right) // 2

            if row[mid] == target:
                return True
            elif row[mid] > target:
                right = mid - 1
            else:
                left = mid + 1
        
        return False