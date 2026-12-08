# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        def height(node):
            if not node:
                return 0
            return 1+max(height(node.left), height(node.right))
        lh, rh, ld, rd = 0, 0, 0, 0
        if root.left:
            lh = height(root.left)
            ld = self.diameterOfBinaryTree(root.left)
        if root.right:
            rh = height(root.right)
            rd = self.diameterOfBinaryTree(root.right)
        return max(lh+rh, ld, rd)