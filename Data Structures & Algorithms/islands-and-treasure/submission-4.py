from collections import deque
from typing import List

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        m, n = len(grid), len(grid[0])
        INF = 2147483647
        queue = deque()

        # Find all treasures
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    queue.append((i, j))

        # Level-by-level BFS
        distance = 0
        while queue:
            for _ in range(len(queue)):
                r, c = queue.popleft()
                
                for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == INF:
                        grid[nr][nc] = distance + 1
                        queue.append((nr, nc))
                        
            distance += 1  # Increment once per wave, outside the for-loops
