# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None
from collections import deque
class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        
        parent = {root : None}
        Q = deque()
        Q.append(root)

        while p not in parent or q not in parent:
            node = Q.popleft()
            if node.left:
                parent[node.left] = node
                Q.append(node.left)
            
            if node.right:
                parent[node.right] = node
                Q.append(node.right)
            
        
        ancestors = set()

        while p:
            ancestors.add(p)
            p = parent[p]
        
        while q not in ancestors:
            q = parent[q]
        

        return q