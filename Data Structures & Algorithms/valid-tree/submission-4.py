class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:
            return False

        adj = {i: [] for i in range(n)}
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        seen = set()

        def dfs(curr: int, prev: int) -> bool:
            seen.add(curr)
            for neighbour in adj[curr]:
                if neighbour == prev:
                    continue
                if neighbour in seen:
                    return False  # Cycle detected!
                if not dfs(neighbour, curr):
                    return False  # Propagate cycle failure immediately!
            return True

        return dfs(0, -1) and len(seen) == n
