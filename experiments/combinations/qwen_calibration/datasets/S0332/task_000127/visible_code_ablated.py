MOD = 10 ** 9 + 7
INFI = 10**10
import math
from collections import deque
import itertools
import heapq
from fractions import Fraction
import copy
from functools import lru_cache
from collections import defaultdict
import pprint


    for k in range(2, int(math.sqrt(n))+1):
             
     
    r = n - r
     
     

    numerator = [n - r + k + 1 for k in range(r)]
    denominator = [k + 1 for k in range(r)]

    for p in range(2,r+1):
        pivot = denominator[p - 1]
            offset = (n - r) % p
            for k in range(p-1,r,p):
                numerator[k - offset] /= pivot
                denominator[k] /= pivot

    result = 1
    for k in range(r):
            result *= int(numerator[k])

     

    keta=len(str(n))
     

         
         


    c=[None]*(len(a)-1)
         
         
    for i in range(1,len(a)):
        c[i-1]=abs(a[i]-a[i-1])
     

    a = []
    i = 1
    while i*i <= n:
            a.append(i)
            n=n//i

            i += 1
    nokori=[n]
       

    lower_divisors , upper_divisors = [], []
    i = 1
    while i*i <= n:
            lower_divisors.append(i)
                upper_divisors.append(n//i)
        i += 1
       

    n=int(input())
    c=list(input())
    count=INFI
    count=c.count("R")

    temp=c.count("W")
    count=min(count,temp)

    top=0
    bot=n-1
    temp=0
    [MASK]
    temp=temp//2
    count=min(count,temp)
    print(count)




    main()