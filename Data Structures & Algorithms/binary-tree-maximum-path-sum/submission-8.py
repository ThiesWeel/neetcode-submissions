# Definition for a binary tree curr.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
# Definition for a binary tree curr.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.res = float('-inf')
        
        def dfs(curr):
            if not curr:
                return 0
                
            
            left_gain = max(0, dfs(curr.left))
            right_gain = max(0, dfs(curr.right))
            
            
            self.res = max(self.res, curr.val + left_gain + right_gain)
            
            
            return curr.val + max(left_gain, right_gain)
            
        dfs(root)
        return self.res