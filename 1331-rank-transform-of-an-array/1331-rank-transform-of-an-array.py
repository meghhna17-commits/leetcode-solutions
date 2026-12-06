class Solution(object):
    def arrayRankTransform(self, arr):
        a = sorted(set(arr))

        d = {}
        rank = 1

        for i in range(len(a)):
            d[a[i]] = rank
            rank += 1

        ans = []

        for i in range(len(arr)):
            ans.append(d[arr[i]])

        return ans