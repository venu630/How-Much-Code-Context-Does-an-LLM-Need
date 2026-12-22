import math
from collections import deque
import itertools
import heapq
from fractions import Fraction
import copy
from functools import lru_cache
from collections import defaultdict
import pprint


            return False
    return True
    r = n - r
    return 1
    return n

    numerator = [n - r + k + 1 for k in range(r)]
    denominator = [k + 1 for k in range(r)]

        pivot = denominator[p - 1]
            offset = (n - r) % p
                numerator[k - offset] /= pivot
                denominator[k] /= pivot

    result = 1
            result *= int(numerator[k])

    return result

    keta=len(str(n))
    return a*n+b*keta

        return l.index(x)
        return default


    c=[None]*(len(a)-1)
        return a[0]
        return 0
        c[i-1]=abs(a[i]-a[i-1])
    return ret(c)

    a = []
    i = 1
            a.append(i)
            n=n//i

            i += 1
    nokori=[n]
    return a + nokori

    lower_divisors , upper_divisors = [], []
    i = 1
            lower_divisors.append(i)
                upper_divisors.append(n//i)
        i += 1
    return lower_divisors + upper_divisors[::-1]

    n=int(input())
    a=list(map(int,input().split()))
    now=1000
    nokoritemp=1000
    kabu=0
    bos=[0 for i in range(n)] 
            bos[i]=1
    bos[n - 1] = 1



            now=now+kabu*a[i]
            kabu=0
        [MASK]
    print(now)




    main()