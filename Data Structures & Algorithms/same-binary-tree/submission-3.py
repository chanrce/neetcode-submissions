# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # both null return true
        if not p and not q:
            return True
        # 1 null one not return false
        if not p and q:
            return False
        if not q and p:
            return False
        # base case: check roots not equivalent
        if p.val!=q.val:
            return False
        # p's root.left q's root.left 
        left = self.isSameTree(p.left,q.left)
        right = self.isSameTree(p.right, q.right)
        return(left and right)