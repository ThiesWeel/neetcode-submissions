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
                return False  # Cycle detected
            if course in visited:
                return True   # Already checked and safe

            visiting.add(course)
            for prereq in prereq_map[course]:
                if not dfs(prereq):
                    return False

            visiting.remove(course)
            visited.add(course)
            return True

        # 2. Check every course (handles disconnected components)
        for c in range(numCourses):
            if not dfs(c):
                return False

        return True
