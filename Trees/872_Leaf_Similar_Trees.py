from typing import Optional

from Trees.TreeNode import TreeNode


class Solution:
    def leafSimilar(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> bool:
        def findLeaf(root, currSeq):
            if not root:
                return
            if not root.left and not root.right:
                currSeq.append(root.val)
                return
            findLeaf(root.left, currSeq)
            findLeaf(root.right, currSeq)

        leaf1 = []
        findLeaf(root1, leaf1)
        leaf2 = []
        findLeaf(root2, leaf2)

        return leaf1 == leaf2
