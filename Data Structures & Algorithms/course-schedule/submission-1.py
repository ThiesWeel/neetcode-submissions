from typing import List

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # 1. Build adjacency list: course -> list of prerequisites
        prereq_map = {i: [] for i in range(numCourses)}
        for course, prereq in prerequisites:
            prereq_map[course].append(prereq)

        visiting = set()  # Nodes currently on the active DFS recursion stack (detects cycles)
        visited = set()   # Nodes completely verified as safe (prevents redundant work)

        def dfs(course: int) -> bool:
            if course in visiting:
                return False  # Still must check visiting (or check before calling)

            visiting.add(course)
            for prereq in prereq_map[course]:
                if prereq not in visited:      # Skip the function call if already safe!
                    if not dfs(prereq):
                        return False

            visiting.remove(course)
            visited.add(course)
            return True

        for c in range(numCourses):
            if c not in visited:               # Skip starting DFS if already safe!
                if not dfs(c):
                    return False
        return True