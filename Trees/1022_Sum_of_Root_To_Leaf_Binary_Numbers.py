from Trees.TreeNode import TreeNode


class Solution:
    def sumRootToLeaf(self, root: TreeNode | None) -> int:
        res = 0

        def dfs(node: Optional[TreeNode], curr: str) -> None:
            nonlocal res
            if not node:
                return

            curr += str(node.val)

            if not node.left and not node.right:
                res += int(curr, 2)
                return

            dfs(node.left, curr)
            dfs(node.right, curr)

        dfs(root, "")
        return res
