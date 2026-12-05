class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        # we do a dfs and return 1 if 1, let the counter go up and use a global var that get overwritten
        if not grid:
            return 0
        m, n = len(grid), len(grid[0])      # rows, cols
        
        seen = set()
        res = 0

        def dfs(i,j):
            # are we at the edge? or already seen?
            if (i < 0 or j < 0 
            or i >= m or j >= n
            or grid[i][j] in seen 
            or grid[i][j] == 0):
                return 0

            seen.add((i,j))
            if grid[i][j] == 1:
                grid[i][j] = 0
                a = dfs(i+1,j)
                b = dfs(i-1,j)
                c = dfs(i,j+1)
                d = dfs(i,j-1)
                return a + b + c + d + 1
                

        # nested for loop # I IS IN Y DIRECTION, OPPOSIUTE OF MATH CONVENTION
        for i in range(m):
            for j in range(n):
                # if not seen, call the dfs
                res = max(res, dfs(i,j))
        return res
                