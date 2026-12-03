class Solution(object):
    def removeNthFromEnd(self, head, n):
        temp = head
        l = 0

        while temp is not None:
            temp = temp.next
            l = l + 1

        if l == n:
            return head.next

        curr = head

        for i in range(l-n-1):
            curr = curr.next

        curr.next = curr.next.next

        return head