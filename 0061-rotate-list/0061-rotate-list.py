class Solution(object):
    def rotateRight(self, head, k):

        if head is None or head.next is None:
            return head

        temp = head
        l = 0

        while temp is not None:
            l = l + 1
            temp = temp.next

        k = k % l

        for i in range(k):

            temp = head

            while temp.next.next is not None:
                temp = temp.next

            last = temp.next

            temp.next = None

            last.next = head

            head = last

        return head