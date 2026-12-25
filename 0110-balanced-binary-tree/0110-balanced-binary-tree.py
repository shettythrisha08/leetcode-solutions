# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        def Height(node):
            if node is None:
                return [True,0]

            left=Height(node.left)
            right=Height(node.right)

            balanced= (left[0] and right[0] and abs(left[1] - right[1]) <= 1 )

            return [balanced, 1+max(left[1],right[1])]

        return Height(root)[0]      