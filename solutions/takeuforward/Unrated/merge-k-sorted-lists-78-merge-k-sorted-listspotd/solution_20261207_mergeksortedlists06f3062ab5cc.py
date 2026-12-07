# Definiton of singly Linked List
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

import heapq
class Solution:
    def mergeKSortedLists(self, heads):
        min_heap = []
        for idx, node in enumerate(heads):
            if node:
                heapq.heappush(min_heap, (node.val, idx, node))

        dummy = ListNode(0)
        curr = dummy

        while min_heap:
            val, idx, node = heapq.heappop(min_heap)
            curr.next = node
            curr = curr.next
            if node.next:
                heapq.heappush(min_heap, (node.next.val, idx, node.next))

        return dummy.next
