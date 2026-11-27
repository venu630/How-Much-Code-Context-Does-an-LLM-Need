#import sys
MOD = 10 ** 9 + 7
INFI = 10**10
#input = sys.stdin.readline
import math

import itertools
import heapq
#import bisect

import copy
from functools import lru_cache

def sosuhante(n):
    for k in range(2, int(math.sqrt(n))+1):
        if n% k ==0:
            return False
    return True
def cmb(n, r):
    if n - r < r: r = n - r
    if r == 0: return 1
    if r == 1: return n

    numerator = [n - r + k + 1 for k in range(r)]
    denominator = [k + 1 for k in range(r)]

    for p in range(2,r+1):
        pivot = denominator[p - 1]
        if pivot > 1:
            offset = (n - r) % p
            for k in range(p-1,r,p):
                numerator[k - offset] /= pivot
                denominator[k] /= pivot

    result = 1
    for k in range(r):
        if numerator[k] > 1:
            result *= int(numerator[k])

    return result

def kingaku(a,b,n):
    keta=len(str(n))
    return a*n+b*keta

def my_index(l, x, default=False):
    if x in l:
        return l.index(x)
    else:
        return default

#    h,w,a,b = map(int, input().split())
#    c = [[0 for j in range(n)] for i in range(n)]

def ret(a):
    c=[None]*(len(a)-1)
    if len(a)==1:
        return a[0]
    elif len(a)==0:
        return 0
    for i in range(1,len(a)):
        c[i-1]=abs(a[i]-a[i-1])
    return ret(c)


def main():
    x,y,a,b,c=map(int,input().split())
    p = list(map(int, input().split()))
    q = list(map(int, input().split()))
    r = list(map(int, input().split()))
    p=list(map(lambda x:x*(-1),p))
    q = list(map(lambda x: x * (-1), q))
    r = list(map(lambda x: x * (-1), r))

    heapq.heapify(p)
    heapq.heapify(q)
    heapq.heapify(r)

    nowx=0
    nowy=0
    nowc=0
    tempp=0
    tempq=0
    tempr=0
    total=0
    for i in range(1,x+y+1):
        tempp = INFI
        tempq = INFI
        tempr = INFI
        if nowx<x:
            tempp=heapq.heappop(p)
        if nowy<y:
            tempq=heapq.heappop(q)
        if nowc<c:
            tempc=heapq.heappop(r)
        tempmax=min(tempp,tempq,tempc)
        if tempmax==tempp:
            nowx+=1
            heapq.heappush(q,tempq)
            heapq.heappush(r,tempc)
            total+=tempp
        elif tempmax==tempq:
            nowy+=1
            heapq.heappush(p,tempp)
            heapq.heappush(r,tempc)
            total+=tempq
        elif tempmax==tempc:
            total += tempc
            nowc+=1
            if nowx>=x:
                nowy+=1
                heapq.heappush(p,tempp)
                heapq.heappush(q,tempq)
            elif nowy>=y:
                nowx+=1
                heapq.heappush(p,tempp)
                heapq.heappush(q,tempq)
            else:
                if tempp<=tempq:
                    nowy += 1
                    heapq.heappush(p, tempp)
                    heapq.heappush(q, tempq)
                else:
                    nowx += 1
                    heapq.heappush(p, tempp)
                    heapq.heappush(q, tempq)

    print(total*(-1))


if __name__ == "__main__":

    main()