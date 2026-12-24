# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        diameter = 0

        def maxDepth(root):
            nonlocal diameter

            depth = 0
            if root is None:
                return depth
            else:
                depthL = maxDepth(root.left)
                depthR = maxDepth(root.right)

                diameter = max(diameter, depthL + depthR)

                depth += 1 + max(depthL, depthR)
                return depth
        
        maxDepth(root)
        
        return diameter


