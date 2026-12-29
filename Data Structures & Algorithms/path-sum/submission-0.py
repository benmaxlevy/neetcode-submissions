# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        curr = 0

        def bfs(root, curr):
            if root is None:
                return False
            
            curr += root.val

            if not root.left and not root.right:
                return curr == targetSum

            return bfs(root.left, curr) or bfs(root.right, curr)

        return bfs(root, 0)