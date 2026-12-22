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

sr = lambda: input()
ir = lambda: int(sr())
lr = lambda: list(map(int, sr().split()))

"""nを素因数分解"""
"""2以上の整数n => [[素因数, 指数], ...]の2次元リスト"""


    arr = []
    temp = n
    if n == 1:
         

    for i in range(2, int(-(-n ** 0.5 // 1)) + 1):
        if temp % i == 0:
            cnt = 0
            while temp % i == 0:
                cnt += 1
                temp //= i
            arr.append([i, cnt])

    if temp != 1:
        arr.append([temp, 1])

    if arr == []:
        arr.append([n, 1])

     


    x = 1
    while n:
        if n & 1:
            x *= a % mod
        n >>= 1
        a *= a % mod
       


    if n == 0:
         
    a = n
    tmp = n - 1
    while (tmp >= l):
        a = a * tmp % mod
        tmp -= 1
     

        self.n = n
        self.parents = [-1] * n

        if self.parents[x] < 0:
             
        else:
            self.parents[x] = self.find(self.parents[x])
             

        x = self.find(x)
        y = self.find(y)

        if x == y:
            

        if self.parents[x] > self.parents[y]:
            x, y = y, x

        self.parents[x] += self.parents[y]
        self.parents[y] = x

         

           

        root = self.find(x)
                 

                  

         

              

               

    divisors = []
    for i in range(1, int(n**0.5)+1):
        if n % i == 0:
            divisors.append(i)
            if i != n // i:
                divisors.append(n//i)

    divisors.sort()
     


inf = 10 ** 18
mod = 10 ** 9 + 7

h,w = lr()
a = [sr() for i in range(h)]
count = 0
for i in range(h):
    for j in range(w):
        if a[i][j] == '#':
            count+=1
    q = deque([[0,0]])
    ret = 1
    [MASK]
     
if dfs()==count:
    print('Possible')
else:
    print('Impossible')