# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        heap = []
        dummy = ListNode()
        resultCurr = dummy

        for i, curr in enumerate(lists):
                if curr:
                    heapq.heappush(heap, (curr.val, i))

        while True:          
            if len(heap) == 0:
                break

            val, i = heapq.heappop(heap)

            
            if lists[i]:
                lists[i] = lists[i].next
                if lists[i]:
                    heapq.heappush(heap, (lists[i].val, i))

            newNode = ListNode(val=val, next=None)
            resultCurr.next = newNode
            resultCurr = newNode


        return dummy.next
            