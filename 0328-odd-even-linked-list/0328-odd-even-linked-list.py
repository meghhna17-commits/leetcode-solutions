# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution(object):
    def oddEvenList(self, head):
        if head is None or head.next is None:
            return head

        odd = head
        even = head.next
        evenHead = even

        while odd and even:
            if odd.next:
                odd.next = odd.next.next

            if even.next:
                even.next = even.next.next

            odd = odd.next
            even = even.next

        odd = head

        while odd.next:
            odd = odd.next

        odd.next = evenHead

        return head
