"""
# Definition for a Node.
class ListNode:
    def __init__(self, data, prev=None, next=None):
        self.data = data
        self.prev = prev
        self.next = next
"""

class Solution:
    def insertBeforeGivenNode(self, node: ListNode, X: int) -> None:
        
        prev_node = node.prev
        new_node = ListNode(X, prev_node, node)
        prev_node.next = new_node
        node.prev = new_node
