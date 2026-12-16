class Solution:

    def exist(self, board: List[List[str]], word: str) -> bool:
        m, n = len(board), len(board[0])

        def dfs(r, c, idx, seen):
            # Base case: all characters matched
            if idx == len(word):
                return True

            for dr, dc in [(0, 1), (1, 0), (-1, 0), (0, -1)]:
                nr, nc = r + dr, c + dc
                # Check bounds FIRST before accessing board[nr][nc]
                if (
                    0 <= nr < m
                    and 0 <= nc < n
                    and (nr, nc) not in seen
                    and board[nr][nc] == word[idx]
                ):
                    seen.add((nr, nc))
                    if dfs(nr, nc, idx + 1, seen):
                        return True
                    seen.remove((nr, nc))  # Must backtrack seen!

            return False

        for r in range(m):
            for c in range(n):
                if board[r][c] == word[0]:
                    # Pass {(r, c)} as a set of tuples, and track index instead of a path list
                    if dfs(r, c, 1, {(r, c)}):
                        return True

        return False
