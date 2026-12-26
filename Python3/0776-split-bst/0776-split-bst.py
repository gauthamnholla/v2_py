# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def splitBST(self, root: TreeNode | None, target: int) -> list[TreeNode | None]:

        def split(node):
            if not node:
                return None, None
            elif node.val <= target:
                small, large = split(node.right)
                node.right = small
                return node, large
            else:
                small, large = split(node.left)
                node.left = large
                return small, node
        
        return list(split(root))