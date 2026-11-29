# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        curr = head

        dummy = ListNode()
        tailOfPrior = dummy
        headOfCurr = head

        currK = 0

        prev = None

        while curr:
            # check if k elements remain, including curr
            if currK == 0:
                tempCurr = curr
                tempCurrK = 0
                for _ in range(k):
                    if tempCurr:
                        tempCurrK += 1
                    else:
                        break
                    tempCurr = tempCurr.next
                
                if tempCurrK < k:
                    tailOfPrior.next = curr
                    break

            # reverse
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp

            currK += 1

            if currK == k:
                tailOfPrior.next = prev
                tailOfPrior = headOfCurr
                headOfCurr = curr
                prev = None
                currK = 0

        return dummy.next

