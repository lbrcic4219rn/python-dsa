from typing import Optional

from Trees.TreeNode import TreeNode


class Solution:
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        ordered = []

        def dfs(root: Optional[TreeNode]):
            if not root:
                return
            dfs(root.left)
            ordered.append(root.val)
            dfs(root.right)

        dfs(root)
        minimal = float("inf")
        for i in range(1, len(ordered)):
            minimal = min(minimal, ordered[i] - ordered[i - 1])

        return minimal
