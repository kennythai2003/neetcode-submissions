class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        queue = deque()
        rotting = set()
        hasFruit = False
        directions = [
            [0, 1], [0, -1], [1, 0], [-1, 0]
        ]
        minutes = -1

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    rotting.add((r, c))
                    queue.append((r, c))
                if grid[r][c] == 1:
                    hasFruit = True
        
        while queue:
            for _ in range(len(queue)):
                r, c = queue.popleft()

                for dr, dc in directions:
                    if (r + dr < 0 or
                        c + dc < 0 or
                        r + dr == ROWS or
                        c + dc == COLS or
                        grid[r + dr][c + dc] == 0 or
                        grid[r + dr][c + dc] == 2 or
                        (r + dr, c + dc) in rotting
                    ):
                        continue

                    queue.append((r + dr, c + dc))
                    rotting.add((r + dr, c + dc))
                    grid[r + dr][c + dc] = 2

            minutes += 1

        if hasFruit is False:
            return 0
        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    return -1

        return minutes