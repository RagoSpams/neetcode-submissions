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
                if grid[r][c] == "1":
                    count += 1
                    grid[r][c] = "0"
                    stack = [(r, c)]

                    while stack:
                        cr, cc = stack.pop()

                        for dr, dc in((1, 0), (-1, 0), (0, 1), (0, -1)):
                            nr, nc = cr + dr, cc + dc

                            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1":
                                grid[nr][nc] = "0"
                                stack.append((nr, nc))
        return count





            