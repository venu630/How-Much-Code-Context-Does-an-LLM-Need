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

# ... 




def _kosa(a1, a2, b1, b2):
    x1,y1 = a1
    x2,y2 = a2
    x3,y3 = b1
    x4,y4 = b2

    tc = (x1-x2)*(y3-y1)+(y1-y2)*(x1-x3)
    td = (x1-x2)*(y4-y1)+(y1-y2)*(x1-x4)
    return tc*td < 0

# ... 







def main():
    rr = []


 
    def f(n):

        a = [LI() for _ in range(n)]
        inters = []

    # ... 

        for k in range(n-1):
            if not kosa(s,rt,inters[k][0],inters[k][1]):
                rf = False
                break
        if rf:
            return distance_p(s,rt)
 

        [MASK]
 

    # ... 

                f = True
                for k in range(i+1,n-1):
                    if not kosa(s,t,inters[k][0], inters[k][1]):
                        f = False
                        break
                if f:
                    nd = sd + distance_p(s,t)
                    if r > nd:
                        r = nd
            # print('i',i,inters[i])
            # print('dp', dp)
            # print('r', r)
        return '{:0.5f}'.format(r)
 

    while 1:
        n = I()
        if n == 0:
            break
        rr.append(f(n))
 

    return '\n'.join(map(str,rr))
 


print(main())