# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode()

        priorTail = dummy
        currTail = None
        currHead = None

        curr = head
        prev = None

        currK = 0

        while curr:
            if currK == 0:
                # checking if k nums
                temp = curr
                for _ in range(k):
                    if not temp:
                        return dummy.next
                    else:
                        temp = temp.next
                currK = 0

                currTail = curr
                prev = None
    
            currK += 1

            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp

            if currK == k:
                currHead = prev
                priorTail.next = currHead
                priorTail = currTail
                priorTail.next = curr
                currK = 0
            
        return dummy.next