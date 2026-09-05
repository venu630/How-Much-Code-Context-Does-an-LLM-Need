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


        if n% k ==0:
            return False
    return True
    if n - r < r: r = n - r
    if r == 0: return 1
    if r == 1: return n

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

    return result

    keta=len(str(n))
    return a*n+b*keta

    if x in l:
        return l.index(x)
    else:
        return default


    c=[None]*(len(a)-1)
    if len(a)==1:
        return a[0]
    elif len(a)==0:
        return 0
        c[i-1]=abs(a[i]-a[i-1])
    return ret(c)

    a = []
    i = 1
        if n % i == 0 and i!=1:
            a.append(i)
            n=n//i

        if n% i !=0 or i==1:
            i += 1
    nokori=[n]
    return a + nokori

    lower_divisors , upper_divisors = [], []
    i = 1
        if n % i == 0:
            lower_divisors.append(i)
            if i != n // i:
                upper_divisors.append(n//i)
        i += 1
    return lower_divisors + upper_divisors[::-1]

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



if __name__ == "__main__":

    main()