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
def inputI(): return int(input().strip())
def inputS(): return input().strip()
def inputIL(): return list(map(int,input().split()))
def inputSL(): return list(map(str,input().split()))
def inputILs(n): return list(int(input()) for _ in range(n))
def inputSLs(n): return list(input().strip() for _ in range(n))
def inputILL(n): return [list(map(int, input().split())) for _ in range(n)]
def inputSLL(n): return [list(map(str, input().split())) for _ in range(n)]

######OUTPUT######
def Yes(): print("Yes"); return
def No(): print("No"); return

#####Inverse#####
def inv(n): return pow(n, MOD-2, MOD)

######Combination######
kaijo_memo = []
def kaijo(n):
  if(len(kaijo_memo) > n):
    return kaijo_memo[n]
  if(len(kaijo_memo) == 0):
    kaijo_memo.append(1)
  while(len(kaijo_memo) <= n):
    kaijo_memo.append(kaijo_memo[-1] * len(kaijo_memo) % MOD)
  return kaijo_memo[n]

gyaku_kaijo_memo = []
def gyaku_kaijo(n):
  if(len(gyaku_kaijo_memo) > n):
    return gyaku_kaijo_memo[n]
  if(len(gyaku_kaijo_memo) == 0):
    gyaku_kaijo_memo.append(1)
  while(len(gyaku_kaijo_memo) <= n):
    gyaku_kaijo_memo.append(gyaku_kaijo_memo[-1] * pow(len(gyaku_kaijo_memo),MOD-2,MOD) % MOD)
  return gyaku_kaijo_memo[n]

def nCr(n,r):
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
def factorization(n):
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
def make_divisors(n):
  divisors = []
  for i in range(1, int(n**0.5)+1):
    if n % i == 0:
      divisors.append(i)
      if i != n // i: 
        divisors.append(n//i)
  return divisors

#####LCM#####
def lcm(a, b):
    return a * b // gcd (a, b)

#####BitCount#####
def count_bit(n):
  count = 0
  while n:
    n &= n -1
    count += 1
  return count

#####ChangeBase#####
def Base_10_to_n(X, n):
  if (int(X/n)):
    return Base_10_to_n(int(X/n), n)+[X%n]
  return [X%n]


#############
# Main Code #
#############

x1,y1,x2,y2 = inputIL()

# Calculate vector from (x1, y1) to (x2, y2)
dx = x2 - x1
dy = y2 - y1

# Two possible squares: rotate vector 90° clockwise and counterclockwise
# For clockwise rotation: (dx, dy) -> (dy, -dx)
# For counterclockwise rotation: (dx, dy) -> (-dy, dx)

# Option 1: rotate counterclockwise
x3_1 = x1 - dy
y3_1 = y1 + dx
x4_1 = x2 - dy
y4_1 = y2 + dx

# Option 2: rotate clockwise
x3_2 = x1 + dy
y3_2 = y1 - dx
x4_2 = x2 + dy
y4_2 = y2 - dx

# Check which option gives valid square (both should, but we need to choose based on ordering)
# We need to output the other two vertices in some order, but the problem doesn't specify order
# However, we need to choose between the two solutions based on smallest x, then smallest y

# Generate both possible sets of other two vertices
candidates = [
    (x3_1, y3_1, x4_1, y4_1),
    (x4_1, y4_1, x3_1, y3_1),
    (x3_2, y3_2, x4_2, y4_2),
    (x4_2, y4_2, x3_2, y3_2)
]

# Sort candidates by (min(x3,x4), min(y3,y4)) then by (x3, y3) to get lexicographically smallest
def sort_key(candidate):
    x3, y3, x4, y4 = candidate
    # We want the pair with smallest x-coordinate first, then smallest y
    # So sort the two points in the candidate
    if (x3, y3) > (x4, y4):
        x3, y3, x4, y4 = x4, y4, x3, y3
    return (x3, y3, x4, y4)

candidates.sort(key=sort_key)
x3, y3, x4, y4 = candidates[0]

print(x3, y3, x4, y4)
