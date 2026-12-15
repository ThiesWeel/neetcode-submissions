from typing import List

class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        self.res = []
        
        def bt(path, remaining):
            # Base case: all numbers have been used
            if not remaining:
                self.res.append(path[:])  # Append a shallow copy of path
                return
            
            for i in range(len(remaining)):
                # 1. Choose
                option = remaining.pop(i)
                path.append(option)
                
                # 2. Explore
                bt(path, remaining)
                
                # 3. Un-choose (Backtrack)
                path.pop()
                remaining.insert(i, option)
                
        bt([], nums)
        return self.res
