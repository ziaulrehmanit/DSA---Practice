"""
# Definition for a Node.
class ListNode:
    def __init__(self, data, prev=None, next=None):
        self.data = data
        self.prev = prev
        self.next = next
"""

class Solution:
    def insertBeforeTail(self, head: ListNode, X: int) -> ListNode:
        if not head:
            return ListNode(X)

        if not head.next:
            new_node = ListNode(X, None, head)
            head.prev = new_node
            return new_node

        tail = head
        while tail.next:
            tail = tail.next

        prev_node = tail.prev
        new_node = ListNode(X, prev_node, tail)
        prev_node.next = new_node
        tail.prev = new_node

        return head
