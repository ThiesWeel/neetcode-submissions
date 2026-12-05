class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        old_to_new = {}

        def dfs(old_node: 'Node') -> 'Node':
            # 1. If already cloned, return the existing clone (handles cycles!)
            if old_node in old_to_new:
                return old_to_new[old_node]

            # 2. Create clone with empty neighbors & register BEFORE recursing
            new_node = Node(old_node.val)
            old_to_new[old_node] = new_node

            # 3. Clone every neighbor and attach it to new_node.neighbors
            for neighbor in old_node.neighbors:
                new_node.neighbors.append(dfs(neighbor))

            return new_node

        return dfs(node)