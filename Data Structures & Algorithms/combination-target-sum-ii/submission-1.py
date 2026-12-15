class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        self.res = []
        candidates.sort()  # 1. Sort to easily skip duplicates
        n = len(candidates)

        def bt(path, i=0, current_sum=0):
            # Base case: valid combination found
            if current_sum == target:
                self.res.append(path.copy())  # 2. Append a copy, not the reference
                return
            
            # Base case: out of bounds or exceeded target
            if i == n or current_sum > target:
                return

            # Choice 1: Include candidates[i]
            path.append(candidates[i])
            bt(path, i + 1, current_sum + candidates[i])
            path.pop()  # Backtrack (undo the append)

            # Choice 2: Skip candidates[i] AND all duplicates of it
            while i + 1 < n and candidates[i] == candidates[i + 1]:
                i += 1
            bt(path, i + 1, current_sum)

        bt([])  # 3. Start the recursion
        return self.res
