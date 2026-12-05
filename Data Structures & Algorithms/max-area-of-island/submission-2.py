from typing import List

class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid:
            return 0

        m, n = len(grid), len(grid[0])
        res = 0

        def dfs(i: int, j: int) -> int:
            grid[i][j] = 0  # Sink immediately upon entry
            area = 1

            # Only recurse if the neighbor is in bounds AND is unvisited land (1)
            if i + 1 < m and grid[i + 1][j] == 1:
                area += dfs(i + 1, j)
            if i - 1 >= 0 and grid[i - 1][j] == 1:
                area += dfs(i - 1, j)
            if j + 1 < n and grid[i][j + 1] == 1:
                area += dfs(i, j + 1)
            if j - 1 >= 0 and grid[i][j - 1] == 1:
                area += dfs(i, j - 1)

            return area

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    res = max(res, dfs(i, j))

        return res
