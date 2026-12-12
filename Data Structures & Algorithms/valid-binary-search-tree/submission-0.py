# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def check(self, root, mi, mx):
        if root is None:
            return True
        if  root.val < mi or root.val > mx:
            return False
        
        checkleft = self.check(root.left, mi , root.val-1)
        checkright = self.check(root.right, root.val+1 , mx)

        return checkleft and checkright

    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        return self.check(root, -1000, 1000)
        