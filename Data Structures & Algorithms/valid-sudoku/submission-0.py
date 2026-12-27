class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = set()
        cols = set()
        squares = set()

        for r in range(9):
            for c in range(9):
                val = board[r][c]

                if val == ".":
                    continue
                
                row_val = (r, val)
                col_val = (c, val)
                square_val = (r // 3, c // 3, val)

                if row_val in rows or col_val in cols or square_val in squares:
                    return False
                
                rows.add(row_val)
                cols.add(col_val)
                squares.add(square_val)

        return True