import math
import fractions
import sys
import bisect
import heapq  
import collections
from collections import Counter
from collections import deque
import pprint
import itertools

   input()

"""nを素因数分解"""
"""2以上の整数n => [[素因数, 指数], ...]の2次元リスト"""


    arr = []
    temp = n
         

            cnt = 0
                cnt += 1
                temp //= i
            arr.append([i, cnt])

        arr.append([temp, 1])

        arr.append([n, 1])

     


    x = 1
            x *= a % mod
        n >>= 1
        a *= a % mod
       


         
    a = n
    tmp = n - 1
        a = a * tmp % mod
        tmp -= 1
     

        self.n = n
        self.parents = [-1] * n

             
            self.parents[x] = self.find(self.parents[x])
             

        x = self.find(x)
        y = self.find(y)

            

            x, y = y, x

        self.parents[x] += self.parents[y]
        self.parents[y] = x

         

           

        root = self.find(x)
                 

                  

         

              

               

    divisors = []
            divisors.append(i)
                divisors.append(n//i)

    divisors.sort()
     



            count+=1
    q = deque([[0,0]])
    ret = 1
    [MASK]
     
    print('Possible')
    print('Impossible')