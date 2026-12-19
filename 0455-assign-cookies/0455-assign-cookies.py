class Solution(object):
    def findContentChildren(self, g, s):
        g.sort()
        s.sort()
        i=0
        j=0
        while i < len(g) and j < len(s):
            if s[j]>=g[i] :
                i=i+1
                j=j+1
            else: 
                j=j+1
        return i
        """
        :type g: List[int]
        :type s: List[int]
        :rtype: int
        """
        