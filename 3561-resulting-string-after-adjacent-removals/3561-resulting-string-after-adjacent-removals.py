class Solution(object):
    def resultingString(self, s):
        list=[]
        for ch in s:
            if list and (abs(ord(list[-1]) - ord(ch)) == 1 or abs(ord(list[-1]) - ord(ch)) == 25):
                list.pop()
            else:
                list.append(ch)
            
        return "".join(list)
        """
        :type s: str
        :rtype: str
        """
        