class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rowIndex = -1

        for i, r in enumerate(matrix):
            if r[0] <= target and r[-1] >= target:
                rowIndex = i
                break

        if rowIndex == -1:
            return False

        print(rowIndex)
        # binary search that row
        row = matrix[rowIndex]
        print(row)

        left = 0
        right = len(row) - 1
        
        while left <= right:
            mid = (left + right) // 2
            print(mid, row[mid])

            if row[mid] == target:
                return True
            elif row[mid] > target:
                right = mid - 1
            else:
                left = mid + 1
        
        return False