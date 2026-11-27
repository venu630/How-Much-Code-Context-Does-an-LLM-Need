#import sys
MOD = 10 ** 9 + 7
INFI = 10**10
#input = sys.stdin.readline
import math
from collections import deque
import itertools
import heapq
#import bisect
from fractions import Fraction
import copy
from functools import lru_cache
from collections import defaultdict
import pprint

#oo=list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
# ko=list("abcdefghijklmnopqrstuvwxyz")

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

def soinsubunkai(n):
    a = []
    i = 1
    while i*i <= n:
        if n % i == 0 and i!=1:
            a.append(i)
            n=n//i

        if n% i !=0 or i==1:
            i += 1
    nokori=[n]
    return a + nokori

def main():
    kazu=[0]
    for i in range(1,14):
        kazu.append(26**i+kazu[i-1])
#    print(kazu)
    n=int(input())
    def hante(a):
        b=0
        for i in range(len(kazu)):
            if a <=kazu[i]:
                b=i
                break
        return b
    keta=[hante(n)]
    ans=[]
    i=keta[0]-1
    n-=kazu[keta[0]-1]
    while i >= -1:
        temp = n // 26 ** i
        if temp >= 1 or n % 26 == 0:
            if n >= 27 and temp <= 25:
                ans.append(temp + 1)
            else:
                ans.append(temp)
            n -= 26 ** i * temp
        else:
            ans.append(1)
        i -= 1
    ko = list("abcdefghijklmnopqrstuvwxyz")
    ans2=[]
    for i in ans:
        ans2.append(ko[i-1])
    print("".join(ans2))









if __name__ == "__main__":

    main()