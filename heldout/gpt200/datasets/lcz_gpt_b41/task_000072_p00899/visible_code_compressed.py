import math,string,itertools,fractions,heapq,collections,re,array,bisect,sys,random,time,copy,functools

sys.setrecursionlimit(10**7)
inf = 10**20
eps = 1.0 / 10**10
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


def pf(s): return print(s, flush=True)



def _kosa(a1, a2, b1, b2):
    x1,y1,_ = a1
    x2,y2,_ = a2
    x3,y3,_ = b1
    x4,y4,_ = b2

    tc = (x1-x2)*(y3-y1)+(y1-y2)*(x1-x3)
    td = (x1-x2)*(y4-y1)+(y1-y2)*(x1-x4)
    return tc*td < 0



def kosa(a1, a2, b1, b2):
    return _kosa(a1,a2,b1,b2) and _kosa(b1,b2,a1,a2)

# ... 




def main():
    rr = []


 
    def f(n):

        a = [S() for _ in range(n)]
        b = []
        [MASK]

    # ... 

        return sum(map(len, a)) - fr
 


    while True:
        n = I()
        if n == 0:
            break
        rr.append(f(n))

        # print(n, rr[-1])
 

    return '\n'.join(map(str, rr))
 

    # ... 