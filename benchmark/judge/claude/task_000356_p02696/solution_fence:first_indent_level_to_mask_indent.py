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
    Looking at this problem, I need to find the maximum value of `floor(Ax/B) - A × floor(x/B)` for non-negative integer x ≤ N.

    Let me analyze the expression. If we write x = qB + r where 0 ≤ r < B, then:
    - `floor(x/B) = q`
    - `floor(Ax/B) = floor(A(qB+r)/B) = Aq + floor(Ar/B)`
    - So the expression = `floor(Ar/B)`

    So we need to maximize `floor(Ar/B)` where r = x mod B, and x ≤ N.

    The maximum r we can use is `min(B-1, N)` if N ≥ B-1, otherwise we're limited to r ≤ N (when N < B).

    Wait, more carefully: x can range from 0 to N. The remainder r = x mod B can be any value from 0 to min(B-1, N mod B) if we haven't completed a full cycle, but if N ≥ B-1, then r can be anything from 0 to B-1.

    So the maximum r achievable is `min(B-1, N)`.

    The function `floor(Ar/B)` is maximized at r = min(B-1, N).

    So the answer is simply `floor(A * min(B-1, N) / B)`.

    Let me verify with examples:
    - Example 1: A=5, B=7, N=4. min(B-1, N) = min(6, 4) = 4. floor(5*4/7) = floor(20/7) = 2. ✓
    - Example 2: A=11, B=10, N=9. min(B-1, N) = min(9, 9) = 9. floor(11*9/10) = floor(99/10) = 9. ✓

    So the answer is `(A * min(B-1, N)) // B`.

    Now looking at the code structure, the `[MASK]` is placed before some checks on x+1 and x-1, and x is set to `n` initially. The code seems to be trying to find the optimal x. The mask should set x to the optimal value.

    The optimal x is `min(B-1, N)`.

    x = min(b-1, n)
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
