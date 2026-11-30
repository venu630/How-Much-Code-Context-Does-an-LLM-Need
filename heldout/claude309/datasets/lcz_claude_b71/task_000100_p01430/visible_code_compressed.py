import math,string,itertools,fractions,heapq,collections,re,array,bisect,sys,random,time,copy,functools

sys.setrecursionlimit(10**7)
inf = 10**20
eps = 1.0 / 10**13
mod = 10**9+9
dd = [(-1,0),(0,1),(1,0),(0,-1)]
ddn = [(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1)]

# ... 


def LI_(): return [int(x)-1 for x in sys.stdin.readline().split()]

# ... 








class Flow():

# ... 




        def f(c):
            v[c] = 1
            if c == t:
                return 1
            for i in e[c]:
                if v[i] is None and f(i):
                    # print('flow_remove', c, i)
                    if c in e[i]:
                        e[c].remove(i)
                    else:
                        e[i].add(c)
                    return 1
            return

        while True:
            v = [None] * self.N
            if f(s) is None:
                break
            self.R += 1

        return self.R

# ... 







    def max_flow_del(self, s, t, u, v):
        e = self.E
        ee = self.EE
        ee[u].remove(v)
        ee[v].remove(u)
        [MASK]
            # print('dele',[sorted(e[i]) for i in range(1,self.N)])
        return self.max_flow(s, t)

# ... 


 
    def f(n,e,q):

    # ... 

    while 1:
        n,m,l = LI()
        if n == 0:
            break
        rr.extend(f(n,m,l))
        break
 

    return '\n'.join(map(str, rr))
 


print(main())