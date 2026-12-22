"""
# Definition for a Node.
class ListNode:
    def __init__(self, data, prev=None, next=None):
        self.data = data
        self.prev = prev
        self.next = next
"""

class Solution:
    def insertBeforeKthPosition(self, head: ListNode, X: int, K: int) -> ListNode:
        if K == 1:
            new_node = ListNode(X, None, head)
            if head:
                head.prev = new_node
            return new_node

        curr = head
        for _ in range(K - 1):
            curr = curr.next

        prev_node = curr.prev
        new_node = ListNode(X, prev_node, curr)
        prev_node.next = new_node
        curr.prev = new_node

        return head
