class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        """
        Strategy - Scan grid for unvisited 1, then do BFS or DFS to sink every connected 1




        """
        rows = len(grid)
        cols = len(grid[0])
        count = 0

        for r in range(rows):
            for c in range(cols):
                if not grid:
                    return 0
                if grid[r][c] == "1":
                    count += 1
                    grid[r][c] = "0"    #Since u found a 1 and accounted for it make it a 0
                    stack = [(r, c)]       #Whatever's inside needs its neighbors checked

                    while stack:
                        cr, cc = stack.pop()   #get current row and column by popping last added value in stack
                        for dr, dc in((1,0), (-1, 0), (0, 1), (0, -1)):
                            nr, nc = cr + dr, cc + dc

                            if  0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1":
                                grid[nr][nc] = "0"
                                stack.append((nr, nc))
        
        return count





            