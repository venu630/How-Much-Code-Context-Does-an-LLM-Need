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

def make_divisors(n):
    lower_divisors , upper_divisors = [], []
    i = 1
    while i*i <= n:
        if n % i == 0:
            lower_divisors.append(i)
            if i != n // i:
                upper_divisors.append(n//i)
        i += 1
    return lower_divisors + upper_divisors[::-1]

def main():
    #l,r,d=map(int,input().split())
    n=int(input())
    c=list(input())
    count=INFI
    #allW
    count=c.count("R")

    #allR
    temp=c.count("W")
    count=min(count,temp)

    #RRR...WWW
    top=0
    bot=n-1
    temp=0
    # Count the number of W's in the first 'top' positions and R's in the last 'n-top' positions
    # The optimal split is where the number of mismatches is minimized
    # We iterate through possible splits to find the minimum number of swaps needed
    # The number of swaps for a given split is the number of W's in the left part (which should be R)
    # or equivalently the number of R's in the right part (which should be W)
    # We can calculate this efficiently by precomputing prefix sums of R's
    prefix_r = [0] * (n + 1)
    for i in range(n):
        prefix_r[i+1] = prefix_r[i] + (1 if c[i] == 'R' else 0)
    
    min_swaps = INFI
    # We consider splitting the array into a left part (0 to i-1) and a right part (i to n-1)
    # The left part should be all 'R's and the right part all 'W's.
    # The number of 'W's in the left part is i - prefix_r[i].
    # The number of 'R's in the right part is (prefix_r[n] - prefix_r[i]).
    # The number of swaps needed is the number of mismatches, which is the same for both counts.
    for i in range(n + 1):
        swaps = i - prefix_r[i]
        if swaps < min_swaps:
            min_swaps = swaps
            
    count = min(count, min_swaps)
#    print(temp)
    temp=temp//2
    count=min(count,temp)
    print(count)



if __name__ == "__main__":

    main()
