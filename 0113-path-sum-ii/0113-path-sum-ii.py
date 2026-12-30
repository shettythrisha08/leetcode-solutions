# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
        res=[]
        level=[]

        def dfs(root,current_sum):
            if not root: return 

        
            current_sum+=root.val
            level.append(root.val)

            if root.left==None and root.right==None and current_sum==targetSum:
                res.append(level.copy())

            dfs(root.left,current_sum) 
            dfs(root.right,current_sum)

            level.pop()
            return res

         
        dfs(root,0)
        return res