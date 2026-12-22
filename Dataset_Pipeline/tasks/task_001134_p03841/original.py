#!usr/bin/env python3
from collections import defaultdict,deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
def LI(): return [int(x) for x in sys.stdin.readline().split()]
def I(): return int(sys.stdin.readline())
def LS():return [list(x) for x in sys.stdin.readline().split()]
def S():
    res = list(sys.stdin.readline())
    if res[-1] == "\n":
        return res[:-1]
    return res
def IR(n):
    return [I() for i in range(n)]
def LIR(n):
    return [LI() for i in range(n)]
def SR(n):
    return [S() for i in range(n)]
def LSR(n):
    return [LS() for i in range(n)]

sys.setrecursionlimit(1000000)
mod = 1000000007

#A
def A():
    x,y = LI()
    if x < 0:
        if y < 0:
            if x < y:
                print(y-x)
            else:
                print(x-y+2)
        else:
            if abs(x) < y:
                print(y-abs(x)+1)
            else:
                print(-y-x+(y>0))
    else:
        if y < 0:
            if x < abs(y):
                print(abs(y)-x+1)
            else:
                print(x+y+1)
        else:
            if x < y:
                print(y-x)
            else:
                print(x-y+(x>0)+(y>0))
    return

#B
def B():

    return

#C
def C():
    a = LI()
    if a[0] > 0 and a[3] > 0 and a[4] > 0:
        print(max(2*(a[0]//2)+a[1]+2*(a[3]//2)+2*(a[4]//2), 2*((a[0]-1)//2)+a[1]+2*((a[3]-1)//2)+2*((a[4]-1)//2)+3))
    else:
        print(2*(a[0]//2)+a[1]+2*(a[3]//2)+2*(a[4]//2))
    return

#D
def D():
    n = I()
    x = LI()
    f = [(x[i],i) for i in range(n)]
    f.sort()
    ans = []
    s = [i for i in range(n)]
    l = 0
    k = 0
    s_ = [i for i in range(n)]
    for xi,i in f:
        if s[i] >= xi-len(ans):
            print("No")
            return
            l += 1
        if l < n:
            while len(ans) < xi-1:
                fl = f[l][1]
                while s[fl] == 0:
                    l += 1
                    if l == n:
                        break
                    fl = f[l][1]
                else:
                    ans.append(fl+1)
                    s[fl] -= 1
                    continue
                break
        if k < n:
            while len(ans) < xi-1:
                fk = f[k][1]
                while s_[fk] == n:
                    k += 1
                    if k == n:
                        break
                    fk = f[k][1]
                else:
                    ans.append(fk+1)
                    s_[fk] += 1
                    continue
                break
        ans.append(i+1)
        s_[i] += 1
    for i in range(n):
        if s_[i] > n:
            print("No")
            return
        while s_[i] < n:
            ans.append(i+1)
            s_[i] += 1
    print("Yes")
    print(*ans)
    return

#E
def E():

    return

#F
def F():

    return

#Solve
if __name__ == "__main__":
    D()
