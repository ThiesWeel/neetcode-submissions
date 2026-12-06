class Solution:
    def solve(self, board: List[List[str]]) -> None:
        # we iterate over the edges, bfs from there, add to seen, iterate
        # over interior, if not in seen, set to X
        m, n = len(board), len(board[0])
        seen = set() # contains tuples (r,c)

        def dfs(r,c):
            # call recursion ONLY if neighbour == 'O'
            # as function is ONLY called if cell == 'O'
            seen.add((r,c)) 
            for dr, dc in [(0,1),(1,0),(-1,0),(0,-1)]:
                nr = r + dr
                nc = c + dc
                # check if coordinates are on the board
                # check if neighbour == "O" 
                if 0<nc<n-1 and 0<nr<m-1 and board[nr][nc] == "O" and (nr,nc) not in seen:
                    dfs(nr,nc)

        for r in range(m):
            if r == 0 or r == m - 1:
                for c in range(1,n-1):
                    # logic r = r, c = c
                    if board[r][c] == "O" and (r,c) not in seen:
                        dfs(r,c)
                    
            # logic r = r, c = 0
            if board[r][0] == "O" and (r,0) not in seen:
                dfs(r,0)

            # logic r = r, c = n-1
            if board[r][n-1] == "O" and (r,n-1) not in seen:
                dfs(r,n-1)
        
        # Iterate over interior
        for r in range(1,m-1):
            for c in range(1,n-1):
                if (r,c) not in seen and board[r][c] == 'O':

                    board[r][c] = 'X'
        