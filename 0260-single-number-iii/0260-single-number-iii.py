class Solution(object):
    def singleNumber(self, nums):
        d = {}
        arr=[]

        for i in nums:
            if i in d:
                d[i] += 1
            else:
                d[i] = 1

        for i in d:
            if d[i] != 2:
                arr.append(i)
        return arr
            
        