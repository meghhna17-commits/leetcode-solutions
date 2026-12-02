class Solution(object):
    def partition(self, s):
        res = []
        path = []

        def func(i):
            if i == len(s):
                res.append(path[:])
                return

            for j in range(i, len(s)):
                sub = s[i:j+1]

                if sub == sub[::-1]:
                    path.append(sub)
                    func(j+1)
                    path.pop()

        func(0)
        return res