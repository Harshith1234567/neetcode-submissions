# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def removeLeafNodes(self, root: Optional[TreeNode], target: int) -> Optional[TreeNode]:

        def dfs(node,prev,side):

            if not node:
                return None

            l=dfs(node.left,node,'l')

            r=dfs(node.right,node,'r')

            if l is None and  r is None and node.val==target:
                if prev and side=='l':
                    prev.left=None
                if prev and side=='r':
                    prev.right=None

                return None

            return node

            

        return dfs(root,None,'a')
        