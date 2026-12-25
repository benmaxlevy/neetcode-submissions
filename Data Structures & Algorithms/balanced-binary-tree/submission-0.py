# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        balanced = True

        def height(root):
            nonlocal balanced
            h = 0

            if root is None:
                return h
            else:
                heightL = height(root.left)
                heightR = height(root.right)

                if abs(heightR - heightL) > 1:
                    balanced = False

                h = max(heightL, heightR) + 1
                return h

        height(root)

        return balanced

