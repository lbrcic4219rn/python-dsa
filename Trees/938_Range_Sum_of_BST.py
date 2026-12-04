from typing import Optional

from Trees.TreeNode import TreeNode


class Solution:
    def rangeSumBST(self, root: Optional[TreeNode], low: int, high: int) -> int:
        def dfs(root, low, high):
            if not root:
                return 0
            res = 0
            if low <= root.val <= high:
                res += root.val

            if root.val >= low:
                res += dfs(root.left, low, high)
            if root.val <= high:
                res += dfs(root.right, low, high)

            return res

        return dfs(root, low, high)
