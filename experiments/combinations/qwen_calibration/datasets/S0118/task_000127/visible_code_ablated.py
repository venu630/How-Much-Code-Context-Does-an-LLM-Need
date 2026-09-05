#import sys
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

        if n% k ==0:
             
     
    if n - r < r: r = n - r
    if r == 0:  
    if r == 1:  

    numerator = [n - r + k + 1 for k in range(r)]
    denominator = [k + 1 for k in range(r)]

        pivot = denominator[p - 1]
        if pivot > 1:
            offset = (n - r) % p
                numerator[k - offset] /= pivot
                denominator[k] /= pivot

    result = 1
        if numerator[k] > 1:
            result *= int(numerator[k])

     

    keta=len(str(n))
     

    if x in l:
         
    else:
         

#    h,w,a,b = map(int, input().split())
#    c = [[0 for j in range(n)] for i in range(n)]

    c=[None]*(len(a)-1)
    if len(a)==1:
         
    elif len(a)==0:
         
        c[i-1]=abs(a[i]-a[i-1])
     

    a = []
    i = 1
        if n % i == 0 and i!=1:
            a.append(i)
            n=n//i

        if n% i !=0 or i==1:
            i += 1
    nokori=[n]
       

    lower_divisors , upper_divisors = [], []
    i = 1
        if n % i == 0:
            lower_divisors.append(i)
            if i != n // i:
                upper_divisors.append(n//i)
        i += 1
       

    #l,r,d=map(int,input().split())
    n=int()
    c=list()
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
    [MASK]
#    print(temp)
    temp=temp//2
    count=min(count,temp)
    



if __name__ == "__main__":

    main()