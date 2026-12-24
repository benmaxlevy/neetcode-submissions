# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        depth = 0

        if not root:
            return depth
        else:
            depth += 1
            
            depthL = self.maxDepth(root.left)
            depthR = self.maxDepth(root.right)

            depth += max(depthL, depthR)

            return depth