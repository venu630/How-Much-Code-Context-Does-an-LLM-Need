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
    a,b,n=map(int,input().split())
    def fl(a,b,x):
        return int(a*x/b)-a*int(x/b)
    x=n
    pretemp=fl(a,b,x)
    prex=0
    nowmax=n
    nowmin=0
    dis=n//2
    if dis<=0:
        dis=1
    i=1
    right=False
    while dis>0:
        if x+dis<=n:
            tempup=fl(a,b,x+dis)
        else:
            tempup=fl(a,b,x)
        if x-dis>=0:
            templow=fl(a,b,x-dis)
        else:
            templow=fl(a,b,x)
        temp=max(temp,templow,tempup)
        if tempup>temp:
            nowmax=x+dis
            x=x+dis
        elif templow>temp:
            nowmin=x-dis
            x=x-dis
        else:
            dis=dis//2
        if dis<=0:
            dis=1
        if nowmax-nowmin<=1:
            break
    x=nowmax
    if x<=n:
        tempup=fl(a,b,x)
    else:
        tempup=fl(a,b,x-1)
    x=nowmin
    if x>=0:
        templow=fl(a,b,x)
    else:
        templow=fl(a,b,x+1)
    temp=max(temp,templow,tempup)
    x=n//b*b+b-1
    if x>n:
        x=n
    temp=max(temp,fl(a,b,x))
    print(temp)
    if x+1<=n:
        tempup=fl(a,b,x+1)
    else:
        tempup=fl(a,b,x)
    if x-1>=0:
        templow=fl(a,b,x-1)
    else:
        templow=fl(a,b,x)
    temp=fl(a,b,x)
    temp=max(temp,templow,tempup)
 
    print(temp)
 
 
if __name__ == "__main__":
 
    main()
