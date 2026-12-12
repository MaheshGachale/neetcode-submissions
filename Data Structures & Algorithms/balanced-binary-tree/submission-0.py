# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.ans = True
    def hight(self, root):
        if root == None:
            return 0
        lefthight = self.hight(root.left)
        rightthight = self.hight(root.right)

        if abs(lefthight - rightthight) > 1:
            self.ans= False

        return max(lefthight,rightthight) + 1

    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.hight(root)
        return self.ans
        