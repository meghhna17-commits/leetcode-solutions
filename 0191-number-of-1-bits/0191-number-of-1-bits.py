class Solution(object):
    def hammingWeight(self, n):
        count=0
        while n>1:

            r=n%2
            if r == 1:
                count=count+1
            n=n/2
        if n ==1:

             count=count+1
        return count 
        """
        :type n: int
        :rtype: int
        """
        