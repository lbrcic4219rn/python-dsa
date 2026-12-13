from typing import Optional

from LinkedList.ListNode import ListNode


class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        nodeSet = set()
        curr = headA

        while curr:
            nodeSet.add(curr)
            curr = curr.next

        curr = headB
        while curr:
            if curr in nodeSet:
                return curr
            curr = curr.next

        return None
