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

sr=lambda:input()
ir = lambda: int(sr())
lr = lambda: list(map(int, sr().split()))

"""nを素因数分解"""
"""2以上の整数n => [[素因数, 指数], ...]の2次元リスト"""


    arr= []
    temp=n
        return arr

    for i in range(2, int(-(-n ** 0.5 // 1)) + 1):
            cnt=0
            while temp % i == 0:
                cnt+=1
                temp//=i
            arr.append([i,cnt])

        arr.append([temp,1])

        arr.append([n,1])

    return arr


    x=1
    while n:
            x*=a%mod
        n>>=1
        a*=a%mod
    return x%mod


        return 1
    a=n
    tmp=n-1
    while (tmp >= l):
        a=a*tmp%mod
        tmp-=1
    return a

        self.n=n
        self.parents= [-1]*n

            return x
            self.parents[x]=self.find(self.parents[x])
            return self.parents[x]

        x=self.find(x)
        y=self.find(y)

            return

            x,y=y,x

        self.parents[x]+=self.parents[y]
        self.parents[y]=x

        return-self.parents[self.find(x)]

        return self.find(x)==self.find(y)

        root=self.find(x)
        return [i for i in range(self.n)if self.find(i)==root]

        return [i for i,x in enumerate(self.parents)if x<0]

        return len(self.roots())

        return {r:self.members(r)for r in self.roots()}

        return'\n'.join('{}: {}'.format(r,self.members(r))for r in self.roots())

    divisors= []
    for i in range(1, int(n**0.5)+1):
            divisors.append(i)
                divisors.append(n//i)

    divisors.sort()
    return divisors

inf = 10 ** 18
mod = 10 ** 9 + 7

n,k = lr()
a = lr()
a.sort()
a1 = [0]
for num in a:
    a1.append(a1[-1]+num)
    return a1[r]-a1[l]
N = n+1
inv_t = [0]+[1]
for i in range(2,N):
    inv_t+= [inv_t[mod%i]* (mod-int(mod/i))%mod]
    return a*inv_t[b]%mod
[MASK]