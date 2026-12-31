class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        directions = [
            [1, 1], [1, -1], [-1, 1], [-1, -1],
            [0, 1], [0, -1], [1, 0], [-1, 0]
        ]

        q = deque()
        visited = set()
        length = 1

        q.append((0, 0))
        visited.add((0, 0))

        while q:
            for _ in range(len(q)):
                r, c = q.popleft()

                if grid[r][c] != 0:
                    break

                if r == ROWS - 1 and c == COLS - 1:
                    return length

                for dr, dc in directions:
                    if (r + dr < 0 or
                        c + dc < 0 or
                        r + dr == ROWS or
                        c + dc == COLS or
                        grid[r + dr][c + dc] != 0 or
                        (r + dr, c + dc) in visited
                    ):
                        continue
                    q.append((r + dr, c + dc))
                    visited.add((r + dr, c + dc))
            length += 1

        return -1