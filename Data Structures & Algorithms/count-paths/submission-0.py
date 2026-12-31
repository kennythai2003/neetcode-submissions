class Solution:
    def uniquePaths(self, m: int, n: int) -> int:

        def dfs(r: int, c: int) -> int:
            # reached the end
            if r == m - 1 and c == n - 1:
                return 1

            # hit boundary
            if r == m or c == n:
                return 0

            return dfs(r, c + 1) + dfs(r + 1, c)

        return dfs(0, 0)