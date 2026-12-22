from heapq import heapify, heappop, heappush


class ListNode:
    def __init__(self, val=0, next=None):
        self.val, self.next = val, next


class Solution:
    def mergeKLists(self, lists):
        # Индекс списка разрешает равенства без сравнения самих узлов.
        heap = [(node.val, i, node) for i, node in enumerate(lists) if node]
        heapify(heap)
        tail = dummy = ListNode()
        while heap:
            _, i, node = heappop(heap)
            if node.next:
                heappush(heap, (node.next.val, i, node.next))
            tail.next = node
            tail = node
        return dummy.next
