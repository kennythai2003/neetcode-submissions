class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        directions = [[0, 1], [1, 0]]

        def dfs(r: int, c: int) -> int:
            # out of bounds
            if (r == m or
                c == n
            ):
                return 0

            # at the target
            if (r == m - 1 and
                c == n - 1
            ):
                return 1

            paths = 0
            for dr, dc in directions:
                paths += dfs(r + dr, c + dc)
            
            return paths

        return dfs(0, 0)