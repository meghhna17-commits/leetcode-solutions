
class Solution(object):
    def findGCD(self, nums):
        small = min(nums)
        large = max(nums)

        for i in range(1, small + 1):
            if small % i == 0 and large % i == 0:
                ans = i

        return ans