# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def isPalindrome(self, head):
        arr = []
        temp = head

        while temp is not None:
            arr.append(temp.val)
            temp = temp.next

        return arr == arr[::-1]
        
          