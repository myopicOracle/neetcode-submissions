class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        # 3 loops, first loop captures indices of zero row and cols

        row_zeros = set()
        col_zeros = set()

        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if matrix[i][j] == 0: 
                    row_zeros.add(i)
                    col_zeros.add(j)

        for i, row in enumerate(matrix):
            if i in row_zeros:
                matrix[i] = [0 for _ in row]

        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if j in col_zeros:
                    matrix[i][j] = 0
        