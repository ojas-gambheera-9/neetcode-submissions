# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        curr1 = l1
        curr2 = l2
        num1 = ''
        num2 = ''
        while curr1:
            num1 += str(curr1.val)
            curr1 = curr1.next
        while curr2:
            num2 += str(curr2.val)
            curr2 = curr2.next
        num1 = int(num1[:: -1])
        num2 = int(num2[::-1])
        res = num1+num2
        res = str(res)
        res = res[::-1]
        dummy = ListNode()
        curr = dummy
        for i in res:
            curr.next = ListNode(int(i))
            curr = curr.next
        return dummy.next
