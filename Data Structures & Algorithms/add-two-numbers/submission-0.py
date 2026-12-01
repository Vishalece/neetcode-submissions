# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        first = l1
        sec = l2
        dummy = ListNode(0)
        curr = dummy

        carry = 0
        while first or sec or carry:
            val1 = first.val if first else 0
            val2 = sec.val if sec else 0
            
            sum = val1 + val2 + carry

            digit = sum %10
            carry = sum //10

            new = ListNode(digit)
            curr.next = new
            curr = curr.next

            if first :
                first = first.next
            if sec:
                sec = sec.next
        return dummy.next




            



        