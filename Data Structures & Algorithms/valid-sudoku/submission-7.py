class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in range(9):
            for col in range(9):
                if board[row][col] == ".":
                    continue

                for c in range(9):
                    if c != col and board[row][col] == board[row][c]:
                        return False

        for col in range(9):
            for row in range(9):
                if board[row][col] == ".":
                    continue

                for r in range(9):
                    if r != row and board[row][col] == board[r][col]:
                        return False


        for r in range(0, 9, 3):
            for c in range(0, 9, 3):

                for row in range(r, r + 3):
                    for col in range(c, c + 3):
                        if board[row][col] == ".":
                            continue
                        for r1 in range(r, r + 3):
                            for c1 in range(c, c + 3):
                                if r1 != row and c1 != col and board[row][col] == board[r1][c1]:
                                    return False

        return True