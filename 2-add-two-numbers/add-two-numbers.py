# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        num1 = num2 = 0

        head = l1
        carry = 0
        last_l1 = l1
        while l1 and l2:
            sum_ = (l1.val + l2.val + carry)
            carry = 1 if sum_ > 9 else 0
            rem = sum_ % 10
            l1.val = rem
            last_l1 = l1
            l1 = l1.next
            l2 = l2.next

        while l1:
            sum_ = (l1.val + carry)
            carry = 1 if sum_ > 9 else 0
            rem = sum_ % 10
            l1.val = rem
            last_l1 = l1
            l1 = l1.next

        while l2:
            sum_ = (l2.val + carry)
            carry = 1 if sum_ > 9 else 0
            rem = sum_ % 10
            node = ListNode(rem)
            last_l1.next = node
            last_l1 = last_l1.next
            l2 = l2.next

        if carry:
            node = ListNode(carry)
            last_l1.next = node
            last_l1 = last_l1.next

        return head
        
        