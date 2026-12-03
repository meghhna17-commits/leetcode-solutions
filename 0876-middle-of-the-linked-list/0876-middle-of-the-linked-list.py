# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def middleNode(self, head):
        l=0
        temp=head
        while temp is not None:
            temp=temp.next
            l=l+1
        temp=head
        for i in range(0,l//2):
            temp=temp.next
        return temp
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        