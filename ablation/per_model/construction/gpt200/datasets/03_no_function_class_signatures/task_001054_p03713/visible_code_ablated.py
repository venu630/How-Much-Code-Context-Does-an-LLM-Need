# -*- coding: utf-8 -*-

#############
# Libraries #
#############

import sys
input = sys.stdin.readline

import math
#from math import gcd
import bisect
from collections import defaultdict
from collections import deque
from functools import lru_cache


#############
# Constants #
#############

MOD = 10**9+7
INF = float('inf')

#############
# Functions #
#############

######INPUT######
return int(input().strip())
return input().strip()
return list(map(int,input().split()))
return list(map(str,input().split()))
return list(int(input()) for _ in range(n))
return list(input().strip() for _ in range(n))
return [list(map(int, input().split())) for _ in range(n)]
return [list(map(str, input().split())) for _ in range(n)]

######OUTPUT######
print(arg); return
print("Yes"); return
print("No"); return
exit()
print(arg); exit()
print("Yes"); exit()
print("No"); exit()

#####Shorten#####
return defaultdict(arg)


#####Inverse#####
return pow(n, MOD-2, MOD)

######Combination######
kaijo_memo = []
  if(len(kaijo_memo) > n):
    return kaijo_memo[n]
  if(len(kaijo_memo) == 0):
    kaijo_memo.append(1)
  while(len(kaijo_memo) <= n):
    kaijo_memo.append(kaijo_memo[-1] * len(kaijo_memo) % MOD)
  return kaijo_memo[n]

gyaku_kaijo_memo = []
  if(len(gyaku_kaijo_memo) > n):
    return gyaku_kaijo_memo[n]
  if(len(gyaku_kaijo_memo) == 0):
    gyaku_kaijo_memo.append(1)
  while(len(gyaku_kaijo_memo) <= n):
    gyaku_kaijo_memo.append(gyaku_kaijo_memo[-1] * pow(len(gyaku_kaijo_memo),MOD-2,MOD) % MOD)
  return gyaku_kaijo_memo[n]

  if(n == r):
    return 1
  if(n < r or r < 0):
    return 0
  ret = 1
  ret = ret * kaijo(n) % MOD
  ret = ret * gyaku_kaijo(r) % MOD
  ret = ret * gyaku_kaijo(n-r) % MOD
  return ret

######Factorization######
  arr = []
  temp = n
  for i in range(2, int(-(-n**0.5//1))+1):
    if temp%i==0:
      cnt=0
      while temp%i==0: 
        cnt+=1 
        temp //= i
      arr.append([i, cnt])
  if temp!=1:
    arr.append([temp, 1])
  if arr==[]:
    arr.append([n, 1])
  return arr

#####MakeDivisors######
  divisors = []
  for i in range(1, int(n**0.5)+1):
    if n % i == 0:
      divisors.append(i)
      if i != n // i: 
        divisors.append(n//i)
  return divisors

#####MakePrimes######
  max = int(math.sqrt(N))
  seachList = [i for i in range(2,N+1)]
  primeNum = []
  while seachList[0] <= max:
    primeNum.append(seachList[0])
    tmp = seachList[0]
    seachList = [i for i in seachList if i % tmp != 0]
  primeNum.extend(seachList)
  return primeNum

#####GCD#####
    while b:
        a, b = b, a % b
    return a

#####LCM#####
    return a * b // gcd (a, b)

#####BitCount#####
  count = 0
  while n:
    n &= n -1
    count += 1
  return count

#####ChangeBase#####
  if X//n:
    return base_10_to_n(X//n, n)+[X%n]
  return [X%n]

  return sum(int(str(X)[-i-1])*n**i for i in range(len(str(X))))

#####IntLog#####
  count = 0
  while n>=a:
    n //= a
    count += 1
  return count

#############
# Main Code #
#############

H,W = IL()

ans = INF
for i in range(1,H):
  a = i*W
  if H-i>=2:
    b = ((H-i)//2)*W
    c = -(-(H-i)//2)*W
    ans = min(ans,max(a,b,c)-min(a,b,c))
  if W >= 2:
    b = (W//2)*(H-i)
    c = -(-W//2)*(H-i)
    ans = min(ans,max(a,b,c)-min(a,b,c))
[MASK]
print(ans)