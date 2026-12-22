# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        res = []
        if root is None:
            return 1

        def DFS(root):
            if root is None:
                return 
            
            DFS(root.left)
            res.append(root.val)
            DFS(root.right)
        
        DFS(root)
        res.sort()
        return res[k - 1]
            
            
            