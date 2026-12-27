class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        """
        Given - grid and each cell has 3 possible values:
             - 0 - empty
              - 1 - fresh
             - 2 - rotting

        If 1 is vertially or horizontally adjacent to 2, it becomes rotten too.

        task - Return the minimum tie for all fresh fruits to become rotten
                     - min time for 1 rto become 2.

        """

        minTime = 0
        fresh = 0
        rows = len(grid)
        cols = len(grid[0])
        q = deque()

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    fresh += 1
                if grid[r][c] == 2:
                    q.append((r,c))

        if fresh == 0:
            return 0
        while q and fresh > 0:
            batch = len(q)
            for _ in range(batch):
                cr, cc = q.popleft()
                for dr, dc in((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nr, nc = cr + dr, cc + dc
                    
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        fresh -= 1
                        q.append((nr, nc))
            minTime += 1
                    







    
        if fresh > 0:
            return -1
        
        return minTime
