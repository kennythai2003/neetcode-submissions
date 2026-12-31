class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        ROWS, COLS = len(obstacleGrid), len(obstacleGrid[0])
        memo = {}

        if obstacleGrid[0][0] == 1:
            return 0

        def dfs(r, c):
            # reached end
            if r == ROWS - 1 and c == COLS - 1:
                return 1

            # out of bounds or obstacle
            if r == ROWS or c == COLS or obstacleGrid[r][c] == 1:
                return 0

            
            if (r, c) in memo:
                return memo[(r, c)]

            memo[r, c] = dfs(r + 1, c) + dfs(r, c + 1)
            return memo[r, c]

        return dfs(0, 0)