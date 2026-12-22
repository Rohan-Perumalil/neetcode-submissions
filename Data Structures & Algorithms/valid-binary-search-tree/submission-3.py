# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        res = []
        if root is None:
            return True
        
        def DFS(root):
            if root is None:
                return
            
            DFS(root.left)
            res.append(root.val)
            DFS(root.right)
        
        DFS(root)
        for i in range(len(res) - 1):
            if res[i] >= res[i + 1]:
                return False
        
        return True