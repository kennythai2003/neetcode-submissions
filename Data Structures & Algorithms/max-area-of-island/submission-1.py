class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        directions = [
            [0, 1], [0, -1], [1, 0], [-1, 0]
        ]
        visited = set()
        localMax = 0
        maxLength = 0
        ROWS, COLS = len(grid), len(grid[0])

        def dfs(r, c):
            nonlocal localMax
            if (r < 0 or
                c < 0 or
                r == ROWS or
                c == COLS or
                (r, c) in visited or
                grid[r][c] == 0
            ):
                return 0

            visited.add((r, c))
            area = 1
            for dr, dc in directions:
                area += dfs(r + dr, c + dc)
            return area

            
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1 and (r, c) not in visited:
                    localMax = dfs(r, c)
                    if localMax > maxLength:
                        maxLength = localMax
        return maxLength