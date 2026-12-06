# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        res=[0]
        if not root:
            return 0
        dic={}

        def dfs(node):
            if not node:
                return (0,0)
            if node in dic:
                return dic[node]

             
            l=dfs(node.left)
            r=dfs(node.right)
            rob=node.val+l[1]+r[1]
            skip=max(l)+max(r)

            dic[node]=(rob,skip)

            return (rob,skip)




        
        return max(dfs(root))


        