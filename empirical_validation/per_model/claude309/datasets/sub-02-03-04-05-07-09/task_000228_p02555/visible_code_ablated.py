import math
from collections import deque
import itertools
import heapq
from fractions import Fraction
import copy
from functools import lru_cache
from collections import defaultdict
import pprint


             
     
    r = n - r
     
     

    numerator = [n - r + k + 1 for k in range(r)]
    denominator = [k + 1 for k in range(r)]

        pivot = denominator[p - 1]
            offset = (n - r) % p
                numerator[k - offset] /= pivot
                denominator[k] /= pivot

    result = 1
            result *= int(numerator[k])

     

    keta=len(str(n))
     

         
         


    c=[None]*(len(a)-1)
         
         
        c[i-1]=abs(a[i]-a[i-1])
     

    a = []
    i = 1
            a.append(i)
            n=n//i

            i += 1
    nokori=[n]
       


    a = set()
    i = 1
        a.add(m[n])
        n=n//m[n]
    nokori=n
    a.add(nokori)
     

    lower_divisors , upper_divisors = [], []
    i = 1
            lower_divisors.append(i)
                upper_divisors.append(n//i)
        i += 1
       



    b=[i for i in range(n+1)]
        j=1
        temp=i*j
            b[temp]=min(i,b[temp])
            temp+=i
     


    s=int(input())
    ans=0
    [MASK]




    print(ans%MOD)







    main()