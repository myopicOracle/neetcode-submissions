class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        # 4 pointers, 1 for each boundary
        # solution found when t>=b and l>=r

        res = []
        t, l = 0, 0
        b, r = len(matrix), len(matrix[0])

        while l < r and t < b:

            # left->right
            for i in range(l, r):
                res.append(matrix[t][i])
            t += 1

            # top->bot
            for i in range(t, b):
                res.append(matrix[i][r - 1])
            r -= 1


            # GUARD
            if not (l < r and t < b):
                break
            # if l >= r and t >= b:
            #     break
            # if l >= r or t >= b:
            #     return res                


            # right->left
            for i in range(r - 1, l - 1, -1):
                res.append(matrix[b - 1][i])
            b -= 1

            # bot-> top        
            for i in range(b - 1, t - 1, -1):
                res.append(matrix[i][l])
            l += 1

        return res



        # res = []
        # t, l = 0, 0
        # b, r = len(matrix), len(matrix[0])

        # while l < r:

        #     # left->right
        #     while l < r:
        #         append(matrix[t][l])

        #     # top->bot


        #     # GUARD


        #     # right->left
        #     for i in range(len(matrix) - 1, -1, -1):

        #     # bot-> top     