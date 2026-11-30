class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        # reverse, then transpose
        # remember to offset index by 1 on transpose

        # 1. reverse
        matrix.reverse()

        # 2. transpose
        for i in range(len(matrix)):
            for j in range(i + 1, len(matrix)):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        # return is None
        

        # # 2. transpose
        # for i, row in enumerate(matrix):
        #     for j, col in enumerate(row):
