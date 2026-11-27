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
 

    # ... 

    result = 1
    for k in range(r):
        if numerator[k] > 1:
            result *= int(numerator[k])
 

    return result



def kingaku(a,b,n):
    keta=len(str(n))
    return a*n+b*keta

# ... 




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
    a=list(map(int,input().split()))
    now=1000
    nokoritemp=1000
    kabu=0
    bos=[0 for i in range(n)] #0=buy 1=sell 2=none
    for i in range(n-1):
        if a[i]>a[i+1]:
            bos[i]=1
    bos[n - 1] = 1
#    for i in range(n-1):
 #       if bos[i+1]==1 and bos[i]==1:
 #           bos[i]=2



    for i in range(n):
        if bos[i]==1:
            now=now+kabu*a[i]
            kabu=0
        [MASK]
    print(now)



if __name__ == "__main__":

    main()