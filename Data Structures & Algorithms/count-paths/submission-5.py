class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        directions = [
            [0, 1], [1, 0]
        ]

        memo = {}

        def dfs(r, c):
            # found path
            if r == m - 1 and c == n - 1:
                return 1
            
            # hit boundary
            if r == m or c == n:
                return 0

            if (r, c) in memo:
                return memo[(r, c)]

            totalPaths = 0
            for dr, dc in directions:
                totalPaths += dfs(r + dr, c + dc)

            memo[(r, c)] = totalPaths
            return totalPaths
        
        return dfs(0, 0)

        # [
        #     0, 0
        #     0, 0
        # ]

