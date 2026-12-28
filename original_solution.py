
class Solution(object):
    def rearrangeSticks(self, n, k , vs=True):
        """
        :type n: int
        :type k: int
        :rtype: int
        """
        def f(n,k=0):
            t = 1
            for i in range(k+1,n+1):
                t=t*i
            return t
        #print(f(2),f(3),f(1)
        
        t = 0
        s= n-k
        m = 10**9+7

        if k == 1:
            return f(n-1)%m if vs else f(n-1)
        elif k == n:
            return 1
        elif k == n-1:
            return (n*(n-1)/2)%m if vs else n*(n-1)/2

        elif k == 2:
                
            for i in range(0,s+1):
                for v in range(0,s-i+1):
                    t = t + f(s-i,s-i-v)*f(s-v)
                    #print(i,v,f(s-i)/f(s-i-v)*f(s-v))
                #print(i,t)
            #print(t)
            return t%m if vs else t
            
        else:
            t = 0
            for i in range(0,n-k+1):
                t = t + (self.rearrangeSticks(n-1-i,k-1,False)* f(n-1,n-1-i))
                #print(t)
            
            return t%m if vs else t

        #return sv(n,k)
            
