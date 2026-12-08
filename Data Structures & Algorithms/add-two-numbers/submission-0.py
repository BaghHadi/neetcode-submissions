# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        def prepend(head: Optional[ListNode], val: int) -> ListNode:
            return ListNode(val, head)
        dummy = ListNode()
        tail = dummy
        curl1 = l1
        curl2 = l2
        carry = 0

        while curl1 is not None or curl2 is not None or carry != 0:
            val1 = curl1.val if curl1 is not None else 0
            val2 = curl2.val if curl2 is not None else 0

            total = val1 + val2 + carry
            carry = total // 10
            digit = total % 10

            tail.next = ListNode(digit)
            tail = tail.next

            if curl1 is not None:
                curl1 = curl1.next
            if curl2 is not None:
                curl2 = curl2.next

        return dummy.next
