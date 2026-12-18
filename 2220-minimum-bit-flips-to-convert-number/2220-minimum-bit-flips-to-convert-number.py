class Solution(object):
    def minBitFlips(self, start, goal):
        
        x = start ^ goal

        count = 0

        while x > 0:
            if x & 1:
                count += 1

            x = x >> 1

        return count
        """
        :type start: int
        :type goal: int
        :rtype: int
        """
        