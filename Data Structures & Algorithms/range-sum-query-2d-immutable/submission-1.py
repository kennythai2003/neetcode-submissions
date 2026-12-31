class NumMatrix:

        # [3, 0, 1, 4, 2],
        # [5, 6, 3, 2, 1],
        # [1, 2, 0, 1, 5],
        # [4, 1, 0, 1, 7],
        # [1, 0, 3, 0, 5]


    def __init__(self, matrix: List[List[int]]):
        r, c = len(matrix), len(matrix[0])
        self.prefix_row_matrix = [[None] * c for _ in range(r)]
        
        for i in range(r):
            for j in range(c):
                if j == 0:
                    self.prefix_row_matrix[i][j] = matrix[i][j]
                else:
                    self.prefix_row_matrix[i][j] = self.prefix_row_matrix[i][j - 1] + matrix[i][j]

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        # row1 defines the upper row bound
        # col1 defines the left col bound

        # row2 defines the bottom row bound
        # col2 defines the right col bound

        # for loop that subtracts the prefix sum from the right - (left - 1) for every row

        res = 0
        for i in range(row1, row2 + 1):
            if col1 == 0:
                res += self.prefix_row_matrix[i][col2]
            else:
                res += self.prefix_row_matrix[i][col2] - self.prefix_row_matrix[i][col1 - 1]
            
        return res

# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)