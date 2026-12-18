class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        # Check rows
        for row in board:
            row_set = set()

            for cell in row:
                if cell == ".":
                    continue
                elif cell in row_set:
                    return False
                else:
                    row_set.add(cell)

        # Check columns
        for col in range(9):
            col_set = set()

            for row in range(9):
                if board[row][col] == ".":
                    continue
                elif board[row][col] in col_set:
                    return False
                else:
                    col_set.add(board[row][col])

        # Check 3x3 boxes
        for start_row in range(0, 9, 3):
            for start_col in range(0, 9, 3):
                box_set = set()

                for row in range(start_row, start_row + 3):
                    for col in range(start_col, start_col + 3):
                        if board[row][col] == ".":
                            continue
                        elif board[row][col] in box_set:
                            return False
                        else:
                            box_set.add(board[row][col])

        return True