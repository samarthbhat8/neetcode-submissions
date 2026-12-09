class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        rows, columns = len(matrix), len(matrix[0])
        self.prefixMatrix = [[0] * (columns + 1) for row in range(rows + 1)]

        for row in range(rows):
            for column in range(columns):
                self.prefixMatrix[row + 1][column + 1] = self.prefixMatrix[row][column + 1] + self.prefixMatrix[row + 1][column] + matrix[row][column] - self.prefixMatrix[row][column]

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        row1, col1, row2, col2 = row1 + 1, col1 + 1, row2 + 1, col2 + 1

        entireRectangle = self.prefixMatrix[row2][col2]
        above = self.prefixMatrix[row1 - 1][col2]
        left = self.prefixMatrix[row2][col1 - 1]
        topLeft = self.prefixMatrix[row1 - 1][col1 - 1]

        return entireRectangle - above - left + topLeft

# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)