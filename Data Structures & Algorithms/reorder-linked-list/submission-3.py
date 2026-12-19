# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head
        fast = head.next

        # finding starting of second half
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        secondHalfHead = slow.next

        # disconnect halves
        slow.next = None

        # reverse second half
        curr = secondHalfHead
        prev = None

        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp


        # now need to do right.next=left.next and left.next = right

        left = head
        right = prev

        while right:
            tempL = left.next
            tempR = right.next

            right.next = left.next
            left.next = right

            left = tempL
            right = tempR
