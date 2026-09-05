# -*- coding: utf-8 -*-

#############
# Libraries #
#############

import sys
input = sys.stdin.readline

import math
#from math import gcd
import bisect
import heapq
from collections import defaultdict
from collections import deque
from collections import Counter
from functools import lru_cache

#############
# Constants #
#############

MOD = 10**9+7
INF = float('inf')
AZ = "abcdefghijklmnopqrstuvwxyz"

#############
# Functions #
#############

######INPUT######
def I(): return int(input().strip())
def S(): return input().strip()
def IL(): return list(map(int,input().split()))
def SL(): return list(map(str,input().split()))
def ILs(n): return list(int(input()) for _ in range(n))
def SLs(n): return list(input().strip() for _ in range(n))
def ILL(n): return [list(map(int, input().split())) for _ in range(n)]
def SLL(n): return [list(map(str, input().split())) for _ in range(n)]

######OUTPUT######
def P(arg): print(arg); return
def Y(): print("Yes"); return
def N(): print("No"); return
def E(): exit()
def PE(arg): print(arg); exit()
def YE(): print("Yes"); exit()
def NE(): print("No"); exit()

#####Shorten#####
def DD(arg): return defaultdict(arg)

#####Inverse#####
def inv(n): return pow(n, MOD-2, MOD)

######Combination######
kaijo_memo = []
def kaijo(n):
  if(len(kaijo_memo) > n): return kaijo_memo[n]
  if(len(kaijo_memo) == 0): kaijo_memo.append(1)
  while(len(kaijo_memo) <= n): kaijo_memo.append(kaijo_memo[-1] * len(kaijo_memo) % MOD)
  return kaijo_memo[n]

gyaku_kaijo_memo = []
def gyaku_kaijo(n):
  if(len(gyaku_kaijo_memo) > n): return gyaku_kaijo_memo[n]
  if(len(gyaku_kaijo_memo) == 0): gyaku_kaijo_memo.append(1)
  while(len(gyaku_kaijo_memo) <= n): gyaku_kaijo_memo.append(gyaku_kaijo_memo[-1] * pow(len(gyaku_kaijo_memo),MOD-2,MOD) % MOD)
  return gyaku_kaijo_memo[n]

def nCr(n,r):
  if n == r: return 1
  if n < r or r < 0: return 0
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
  if temp!=1: arr.append([temp, 1])
  if arr==[]: arr.append([n, 1])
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

#####MakePrimes######
def make_primes(N):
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
def gcd(a, b):
    while b: a, b = b, a % b
    return a

#####LCM#####
def lcm(a, b):
    return a * b // gcd (a, b)

#####BitCount#####
def count_bit(n):
  count = 0
  while n:
    n &= n-1
    count += 1
  return count

#####ChangeBase#####
def base_10_to_n(X, n):
  if X//n: return base_10_to_n(X//n, n)+[X%n]
  return [X%n]

def base_n_to_10(X, n):
  return sum(int(str(X)[-i-1])*n**i for i in range(len(str(X))))

def base_10_to_n_without_0(X, n):
  X -= 1
  if X//n: return base_10_to_n_without_0(X//n, n)+[X%n]
  return [X%n]

#####IntLog#####
def int_log(n, a):
  count = 0
  while n>=a:
    n //= a
    count += 1
  return count

#############
# Main Code #
#############
N,x = IL()

if x > N + x - (N - 1):
    N()
    exit()

# The sequence must be a permutation of [1, 2, ..., N+X]
# and contain exactly N distinct integers including X, strictly increasing
# So we need to choose N numbers from [1, 2, ..., N+X] that include X
# and form a strictly increasing sequence (which just means any subset of size N containing X, sorted)

# Check feasibility: 
# Minimum possible sum of N distinct numbers including X is 1+2+...+(X-1)+X+(X+1)+...+(X+N-X) = sum(1..X+N-X) = sum(1..N)
# But actually, the constraint is just that X must be in [1, N+X] which is always true, and we need N distinct numbers from 1..N+X containing X

# However, the problem says "permutation of the first N+X positive integers" but sequence has exactly N elements
# This seems contradictory unless we misread. Let me re-read.

# Wait: "The sequence must be a permutation of the first N+X positive integers" but also "exactly N distinct integers"
# This is impossible unless N = N+X, i.e., X=0, but X is positive integer.

# Re-examining problem statement: likely means the sequence is a subset of the first N+X positive integers, not a permutation of all of them.
# But the problem explicitly says "permutation", which is confusing.

# Looking at constraints: sequence has N elements, must be strictly increasing, contain X, and be a permutation of first N+X integers.
# This is only possible if N = N+X, so X=0, but X is given as positive integer.

# Alternative interpretation: maybe it's a permutation of some set of N+X integers? But problem says "first N+X positive integers".

# Let me check sample cases if any were provided... but there are none.

# Another possibility: the problem means the sequence should consist of integers from 1 to N+X, but not necessarily all of them.
# But "permutation" typically means rearrangement of all elements.

# Given the confusion, let's think differently. The only way this makes sense is if:
# - The sequence has N elements
# - The elements are distinct integers from 1 to N+X
# - X is included
# - Strictly increasing (automatic if we sort)

# So we just need to output any N distinct integers from [1, N+X] that include X.

# But the problem says "construct a sequence", implying there's a specific one expected.

# Common approach in such problems: 
# - Include X
# - Include the smallest possible numbers to keep it strictly increasing and within range
# - Or include numbers around X

# Since it must be strictly increasing and contain X, and be subset of [1, N+X], one natural construction:
# Take numbers: [X - (N-1), X - (N-2), ..., X-1, X] but this might go below 1.

# Alternative: take [1, 2, ..., N-1, X] but need X > N-1 and X <= N+X (always true).

# But what if X <= N-1? Then we can't have [1,2,...,N-1,X] with X in that range without duplicates.

# Better approach: 
# We need N distinct numbers from [1, N+X] containing X.
# The simplest is to take the N largest numbers that include X: [X, X+1, ..., X+N-1] but this might exceed N+X.

# Actually, the maximum element we can have is N+X, so if we take X, X+1, ..., X+k, we need X+k <= N+X => k <= N, so we can take X, X+1, ..., X+N-1 but that's N numbers starting from X, ending at X+N-1, which must be <= N+X, and X+N-1 <= N+X is always true.

# But we need all numbers to be <= N+X, and X+N-1 <= N+X is true, but also we need the numbers to be at least 1, so X >= 1 (given).

# However, what if X is small? Say N=3, X=1: then sequence would be [1,2,3], which is fine, and 3 <= 3+1=4.

# But wait, the problem says "permutation of the first N+X positive integers" - if N=3, X=1, first 4 positive integers are [1,2,3,4], but our
