from typing import List


class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0

        m, n = len(grid), len(grid[0])
        seen = set()
        islands = 0

        def dfs(i: int, j: int) -> None:
            if (
                i < 0
                or j < 0
                or i >= m
                or j >= n
                or (i, j) in seen
                or grid[i][j] == "0"
            ):
                return

            seen.add((i, j))
            dfs(i + 1, j)
            dfs(i - 1, j)
            dfs(i, j + 1)
            dfs(i, j - 1)

        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1" and (i, j) not in seen:
                    islands += 1
                    dfs(i, j)

        return islands
