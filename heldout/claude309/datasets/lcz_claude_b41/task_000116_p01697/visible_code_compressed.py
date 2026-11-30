import math,string,itertools,fractions,heapq,collections,re,array,bisect,sys,random,time,copy,functools

sys.setrecursionlimit(10**7)
inf = 10**20
eps = 1.0 / 10**13
mod = 10**9+7
dd = [(-1,0),(0,1),(1,0),(0,-1)]
ddn = [(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1)]

# ... 


def LI_(): return [int(x)-1 for x in sys.stdin.readline().split()]

# ... 









def main():
    rr = []


 
    def f(n,m,hh,kk):

        e = collections.defaultdict(list)
        for _ in range(m):
            a,b,c,h,r = LI()

    # ... 

        pd[0] = 0
        for ks, d in ps:
            for ts, td in list(pd.items()):
                ns = ks | ts
                nd = td + d
                if pd[ns] > nd:
                    pd[ns] = nd
        r = inf

        for ts, td in pd.items():
            ks = set()
            if td >= r:
                continue
            for i in range(kk+1):
                if ts & ii[i]:
                    ks.add(i)


 
            def search():

                d = collections.defaultdict(lambda: inf)
                d[(ss,0)] = 0
                q = []
                heapq.heappush(q, (0, (ss,0)))
                v = collections.defaultdict(bool)
                [MASK]
 

                return inf
 
            tr = search()
            if r > tr + td:
                r = tr + td
            if r == inf:
                break
 
        if r == inf:
            return -1
 

        return r
 

            # ... 

    return '\n'.join(map(str, rr))
 

            # ... 