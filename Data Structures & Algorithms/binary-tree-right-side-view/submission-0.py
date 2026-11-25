# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:

        resultado = []

        if root is None:
            return resultado
        

        def dfs(nodo,nivel):
            if nodo is None:
                return 
            
            if nivel == len(resultado):
                resultado.append(nodo.val)

            dfs(nodo.right,nivel + 1)
            dfs(nodo.left, nivel + 1)

        dfs(root,0)

        return resultado