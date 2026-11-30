import math,string,itertools,fractions,heapq,collections,re,array,bisect,sys,random,time,copy,functools

sys.setrecursionlimit(10**7)
inf = 10**20
eps = 1.0 / 10**10
mod = 10**9+7
dd = [(-1,0),(0,1),(1,0),(0,-1)]
ddn = [(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1)]

# ... 


def LI_(): return [int(x)-1 for x in sys.stdin.readline().split()]

# ... 








def bs(f, mi, ma):
    st = time.time()
    mm = -1
    mi = fractions.Fraction(mi, 1)
    ma = fractions.Fraction(ma, 1)
    [MASK]
    if f(mm):
        return mm + eps
    return mm

# ... 



 
        def search(sc):

            d = collections.defaultdict(lambda: inf)
            q = []
            for i in range(1,h-1):
                for j in range(1,w-1):
                    if a[i][j] == sc:
                        d[(i,j)] = 0
                        heapq.heappush(q, (0, (i,j)))
 

            v = collections.defaultdict(bool)
            while len(q):
                k, u = heapq.heappop(q)
                if v[u]:
                    continue
                v[u] = True
 

        # ... 

            return d
 

        gd = search('g')
        wd = search('*')
 

        # ... 
