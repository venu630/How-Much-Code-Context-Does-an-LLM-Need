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

# ... 



 
def main():
    rr = []
 

    tt = [
            [13, 7, 8, 0, 1, 2, 3],
            [7, 13, 0, 1, 9, 3, 4],
            [8, 0, 13, 2, 3, 10, 5],
            [0, 1, 2, 3, 4, 5, 6],
            [1, 9, 3, 4, 13, 6, 11],
            [2, 3, 10, 5, 6, 13, 12],
            [3, 4, 5, 6, 11, 12, 13]
    ]
 
    while True:
        s = S()
        if s == '#':
            break
 

        fil = [int(c) for c in s]
        i2 = [2**i for i in range(128)]
        f3 = {}
        [MASK]

    # ... 

        f = True
        for k in range(2**13):
            ba = [1 if i2[i] & k else 0 for i in range(13)] + [2]
            ca = []
            for i in range(7):
                ti = tt[i]
                e = 0
                for c in ti:
                    e *= 3
                    e += ba[c]
                ca.append(f3[e])
            y = 0
            for c in ca:
                y *= 3
                y += c
            if ca[3] != f3[y]:
                f = False
                break
 

        if f:
            rr.append('yes')
        else:
            rr.append('no')
 

    return '\n'.join(rr)
 

    # ... 


print(main())