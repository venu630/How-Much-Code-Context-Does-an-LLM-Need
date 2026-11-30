import math,string,itertools,fractions,heapq,collections,re,array,bisect,sys,random,time,copy,functools

sys.setrecursionlimit(10**7)
inf = 10**20
eps = 1.0 / 10**13
mod = 10**9+7
dd = [(-1,0),(0,1),(1,0),(0,-1)]
ddn = [(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1)]



def LI(): return [int(x) for x in sys.stdin.readline().split()]


def LI_(): return [int(x)-1 for x in sys.stdin.readline().split()]


def LF(): return [float(x) for x in sys.stdin.readline().split()]


def LS(): return sys.stdin.readline().split()


def I(): return int(sys.stdin.readline())


def F(): return float(sys.stdin.readline())


def S(): return input()

# ... 







def main():
    rr = []



    def f(n,m):
        a = [LI() for _ in range(n)]
        b = [LI() for _ in range(m)]


 
        def search(a,b1,b2,rg):
            d = collections.defaultdict(lambda: inf)
            s = 0
            t = 1
            d[s] = 0
            q = []
            heapq.heappush(q, (0, s))
            v = collections.defaultdict(bool)
            [MASK]
 

            return -1
 
        ad = distance_p(a[0], a[1])
        bd = distance_p(b[0], b[1])
        ar = search(a,b[0],b[1],list(range(1,n)))
        br = search(b,a[0],a[1],list(range(1,m)))
        r = -1
        if ar < 0:
            if br < 0:
                return r
            return '{:0.9f}'.format(br + ad)
        if br < 0:
            return '{:0.9f}'.format(ar + bd)
 

        return '{:0.9f}'.format(min(ar + bd, br + ad))
 

        # ... 

        # print(n, rr[-1])
        break
 

    return '\n'.join(map(str, rr))
 

        # ... 