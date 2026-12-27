class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = set()     #Create a set for r, c, and swuares which are 3X3 boxes
        cols = set()
        squares = set()

        for r in range(9):
            for c in range(9):
                val = board[r][c]

                if val == ".":
                    continue
                
                row_val = (r, val)      #Checking if there is any other value in that row w same val samf for cols
                col_val = (c, val)
                square_val = (r // 3, c // 3, val)  #Using floor division to reduce 9X9 to 3X3 and check entire box for duplicates

                if row_val in rows or col_val in cols or square_val in squares:
                    return False
                
                rows.add(row_val)       #Adding unseen values to update sets
                cols.add(col_val)
                squares.add(square_val)

        return True