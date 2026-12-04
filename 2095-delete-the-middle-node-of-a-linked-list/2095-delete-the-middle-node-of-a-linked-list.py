class Solution(object):
    def deleteMiddle(self, head):
        if head is None or head.next is None:
            return None

        l = 0
        temp = head

        while temp is not None:
            l = l + 1
            temp = temp.next

        temp = head

        for i in range(l // 2 - 1):
            temp = temp.next

        temp.next = temp.next.next

        return head
        


        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        