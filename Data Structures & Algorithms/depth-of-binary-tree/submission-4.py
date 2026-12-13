class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        """
        if root is None: return 0
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))
        """
        self.best = 0
        self.dfs(root, 0)
        return self.best

    def dfs(self, node: Optional[TreeNode], depth: int) -> None: 
        if node is None: return
        depth += 1
        self.best = max(self.best,depth)
        self.dfs(node.left, depth)
        self.dfs(node.right, depth)
        return None