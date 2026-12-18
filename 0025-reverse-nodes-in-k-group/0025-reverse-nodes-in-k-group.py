# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseKGroup(self, head, k):

        temp = head
        prevLast = None

        while temp:

            kth = self.getKthNode(temp, k)

            if kth is None:
                if prevLast:
                    prevLast.next = temp
                break

            nextNode = kth.next
            kth.next = None

            self.reverseLinkedList(temp)

            if temp == head:
                head = kth
            else:
                prevLast.next = kth

            prevLast = temp
            temp = nextNode

        return head

    def getKthNode(self, temp, k):

        k -= 1

        while temp and k > 0:
            k -= 1
            temp = temp.next

        return temp

    def reverseLinkedList(self, head):

        prev = None
        curr = head

        while curr:
            front = curr.next
            curr.next = prev
            prev = curr
            curr = front

        return prev