# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution(object):
    def getIntersectionNode(self, headA, headB):
        if headA == None or headB == None:
            return None

        t1 = headA
        t2 = headB

        while t1 is not t2:
            if t1 == None:
                t1 = headB
            else:
                t1 = t1.next

            if t2 == None:
                t2 = headA
            else:
                t2 = t2.next

        return t1
        