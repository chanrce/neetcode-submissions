# OWN OPTIMAL SOLUTION
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        #create dictionaries for row, col, and boxes
        row_seen=defaultdict(set)
        col_seen=defaultdict(set)
        box_seen=defaultdict(set)
        #iterate through rows and cols and check membership
        for row in range(9):
            for col in range(9):
                # skip "."
                if board[row][col]==".":
                    continue
                # if member of r/c/b, return false
                if (board[row][col] in row_seen[row] or
                board[row][col] in col_seen[col] or
                board[row][col] in box_seen[row//3,col//3]):
                    return False
                
                # else add that value in row, col, box dicts
                row_seen[row].add(board[row][col])
                col_seen[col].add(board[row][col])
                box_seen[row//3,col//3].add(board[row][col])
        # return true
        return True
        