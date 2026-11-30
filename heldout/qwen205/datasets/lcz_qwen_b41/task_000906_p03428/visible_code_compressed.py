def examA():
    N = I()
    ans = 0
    print(ans)
    return



def examB():

# ... 




    def get_convex_hull(points):
        # どの3点も直線上に並んでいないと仮定する。
        n = len(points)
        points.sort()
        size_convex_hull = 0
        ch = []
        for i in range(n):
            while size_convex_hull > 1:
                v_cur = sub(ch[-1], ch[-2])
                v_new = sub(points[i], ch[-2])
                if det(v_cur, v_new) > 0:
                    break
                size_convex_hull -= 1
                ch.pop()
            ch.append(points[i])
            size_convex_hull += 1
        t = size_convex_hull
        [MASK]
        return ch[:-1]


    def calc_deg(p,p1,p2):

    # ... 

    P = [[]for _ in range(N)]
    D = defaultdict(int)

    for i in range(N):
        x,y = LI()

        P[i] = (x,y)
        D[(x,y)] = i
    C = get_convex_hull(P)

    #print(C)
    ans = [0]*N
    if len(C)==2:
        for c in C:
            ans[D[c]] = 0.5
        for v in ans:
            print(v)
        return
    for i,c in enumerate(C):
        cur = calc_deg(c,C[i-1],C[i-N+2])
        #print(cur,math.degrees(math.acos(cur)))
        ans[D[c]] = (math.pi-math.acos(cur))/(math.pi*2)
    for v in ans:
        print(v)
    return

# ... 






def test():
    i = I()
    li = LI()
    lsi = LSI()
    si = LS()
    print(i)
    print(li)
    print(lsi)
    print(si)
    return

from decimal import Decimal as dec
import sys,bisect,itertools,heapq,math,random
from copy import deepcopy
from heapq import heappop,heappush,heapify
from collections import Counter,defaultdict,deque
read = sys.stdin.buffer.read
readline = sys.stdin.buffer.readline
readlines = sys.stdin.buffer.readlines

# ... 


def LI(): return list(map(int,sys.stdin.readline().split()))

# ... 


def LDI(): return list(map(dec,sys.stdin.readline().split()))


def LSI(): return list(map(str,sys.stdin.readline().split()))


def LS(): return sys.stdin.readline().split()


def SI(): return sys.stdin.readline().strip()
global mod,mod2,inf,alphabet,_ep

# ... 

sys.setrecursionlimit(10**7)
 

if __name__ == '__main__':
    examB()

 
"""
142
12 9 1445 0 1
asd dfg hj o o
aidn

"""