# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        def dfs(node):
            if node.val>val:
                if node.left is None:
                    node.left= TreeNode(val)
                    return
                dfs(node.left)

            else:
                if node.right is None:
                    node.right= TreeNode(val)
                    return
                dfs(node.right)

            
            


        if root is None:
            return TreeNode(val)
        dfs(root)
        return root