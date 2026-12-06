from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        unseen_1 = set()
        queue = deque()
        m, n = len(grid), len(grid[0])
        
        for i in range(m):
            for j in range(n):
                # visit all and append to unseen so we can check at the end if all are visted
                if grid[i][j] == 1:
                    unseen_1.add((i,j))
                elif grid[i][j] == 2:
                    queue.append((i,j))

        # now we have the starting point for the rotting, and all fruits that need to be rotten
        time = 0
        while queue and unseen_1:
            for _ in range(len(queue)):
                r, c = queue.popleft()

                for dr, dc in [(1,0), (0,1), (-1,0), (0,-1)]:
                    nr, nc = r + dr, c + dc
                    if nr < 0 or nc < 0 or nr == m or nc == n:
                        continue
                    # check if the new one is a fuit, if so append to queue
                    if grid[nr][nc] == 1:
                        unseen_1.discard((nr,nc))
                        queue.append((nr,nc))
                        grid[nr][nc] = 2
            time += 1

        if unseen_1:
            return -1
        else:
            return time


