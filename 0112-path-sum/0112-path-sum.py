# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:
        
        def dfs(root,current_sum):
            if not root:
                return False
            
            current_sum += root.val
            if root.left==None and root.right==None:
                return current_sum==targetSum
            
            return dfs(root.left,current_sum) or dfs(root.right,current_sum)
        

        return dfs(root,0)