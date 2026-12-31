class Solution:
    def uniquePathsWithObstacles(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        directions = [
            [0, 1], [1, 0]
        ]
        memo = {}

        def dfs(r, c):
            # boundary or obstacle
            if r == ROWS or c == COLS or grid[r][c] == 1:
                return 0

            # reached the end
            if r == ROWS - 1 and c == COLS - 1:
                return 1

            # been here before?
            if (r, c) in memo:
                return memo[(r, c)]

            paths = 0
            for dr, dc in directions:
                paths += dfs(r + dr, c + dc)

            # memoize
            memo[(r, c)] = paths
            return paths

        return dfs(0, 0)