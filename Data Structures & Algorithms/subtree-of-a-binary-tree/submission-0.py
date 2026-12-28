# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def sameTree(lRoot, rRoot):
            if not lRoot and not rRoot:
                return True
            elif not lRoot or not rRoot:
                return False
            else:
                if lRoot.val != rRoot.val:
                    return False
                else:
                    return sameTree(lRoot.left, rRoot.left) and sameTree(lRoot.right, rRoot.right)

        if not subRoot:
            return True
        if not root:
            return False
        
        if sameTree(root, subRoot):
            return True
        else:
            return (self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot))
