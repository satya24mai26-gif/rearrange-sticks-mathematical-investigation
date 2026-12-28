
class Solution(object):
    def rearrangeSticks(self, n, k):
        m = 10**9 + 7

        def f(n,k=1):
            t=1
            for i in range(k,n):
                t+= t*i
                #print(t)
            return t

        if k==1:
            return f(n-1)%m
        if k==n:
            return 1
        if k==n-1:
            return n*(n-1)//2

        t = [0] * (k + 1)
        t[0] = 1

        for i in range(1, n + 1):
            for j in range(min(i, k), 0, -1):
                t[j] = (t[j - 1] + (i - 1) * t[j]) % m

            t[0] = 0

        return t[k]
