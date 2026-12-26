# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q:
            return True
        else:
            if (p and not q) or (not p and q):
                return False
            elif p.val != q.val:
                return False
            elif (p.left and q.left and p.left.val != q.left.val) or (p.right and q.right and p.right.val != q.right.val):
                return False

            leftIsSameTree = self.isSameTree(p.left, q.left)
            rightIsSameTree = self.isSameTree(p.right, q.right)

            return leftIsSameTree and rightIsSameTree