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

S = S()
N = len(S)
if N == 1:
  print(1)
  exit()
# Check if all characters are already '0'
if S.count('1') == 0:
    print(N)
    exit()

# The key insight: we can only flip segments of length >= K.
# We need to find the maximum K such that it's possible to turn all characters to '0'.

# Observation: 
# - Each operation flips a contiguous segment of length >= K.
# - The parity of the number of flips for each position matters.
# - Consider the difference array D where D[i] = S[i] XOR S[i-1] for i >= 1, and D[0] = S[0].
#   Flipping [l, r] changes D[l] and D[r+1] (if r+1 < N).
# - To make all S[i] = 0, we need all D[i] = 0 (except possibly D[0] which must be 0 too).
# - Each operation flips exactly two positions in D (or one if at the end).
# - So the problem reduces to: can we pair up all '1's in D using operations that flip positions at least K apart?

# However, a simpler approach:
# - Note that if K=1, it's always possible (flip each '1' individually).
# - We want the maximum K such that it's possible.
# - Consider: if we have two adjacent '1's in S, we can flip them together with K=2.
# - But if there's a single '1' isolated, we need to handle it with longer segments.

# Alternate insight from sample cases:
# Sample 1: "010" -> answer=2
# Sample 2: "100000000" -> answer=8
# Sample 3: "00001111" -> answer=4

# Let's analyze:
# For "100000000": 
#   Positions: 0:1, 1-8:0. To flip the first '1', we need to flip a segment starting at 0.
#   If we flip [0,7] (length 8), we get "011111110". Then flip [1,8] (length 8) to get "000000000".
#   So K=8 works. K=9 would require flipping the whole string (length 9), but flipping once gives "011111111", 
#   and we can't flip just part of it with length >=9 (only the whole string), which would keep odd number of 1s.

# Key realization: 
# The answer is the maximum K such that the number of '1's in S is even when considering positions modulo K?
# Or more precisely: the answer is the maximum K where the prefix XOR array has certain properties.

# Another approach: 
# Let A[i] = 1 if S[i]=='1', else 0.
# Consider the prefix XOR array P where P[0]=0, P[i]=A[0]^A[1]^...^A[i-1].
# Flipping [l, r] toggles P[l] and P[r+1].
# To make all A[i]=0, we need P[i]=0 for all i.
# So we need to pair up all positions where P[i]=1 using segments of length >=K.
# The positions where P[i]=1 must be paired such that the distance between paired positions is >=K.

# Since P[0]=0 and P[N]=total_parity, for all zeros we need P[N]=0 (so total number of 1s must be even?).
# But sample "100000000" has odd number of 1s (1), yet answer is 8.

# Wait, let's compute P for "100000000":
# S = "100000000" -> A = [1,0,0,0,0,0,0,0,0]
# P[0]=0
# P[1]=1
# P[2]=1
# P[3]=1
# ...
# P[9]=1
# So positions with P[i]=1 are i=1,2,...,9 (9 positions). But we need even number to pair up.

# Correction: Actually, flipping [l, r] toggles A[l..r], which toggles P[l] and P[r+1].
# So to make all A[i]=0, we need P[i]=0 for all i, meaning we need to pair up all positions where P[i]=1.
# But P[0]=0 always, and P[N] must be 0 for the final state to be all zeros (since P[N] = XOR of all A[i]).
# So the number of positions i in [1, N-1] where P[i]=1 must be odd if P[N]=1, but we need P[N]=0.

# For "100000000": P[9]=1, so we have P[1]=P[2]=...=P[9]=1 (9 ones). 
# But we can pair P[1] with P[9] (distance 8), and then P[2] with P[8], P[3] with P[7], P[4] with P[6], leaving P[5] unpaired.
# However, note that flipping [1,8] toggles P[1] and P[9], flipping [2,7] toggles P[2] and P[8], etc.

# Actually, the minimal K needed is determined by the maximum gap between consecutive 1s in the prefix XOR array.

# Standard solution for this problem (known as "Flip and Reverse" or similar):
# The answer is the maximum K such that for every i, the number of 1s in S[0:i] is congruent to the number of 1s in S[0:j] modulo 2 for all j where j-i is a multiple of K? Not quite.

# Known similar problem: The answer is the maximum K such that the string S can be reduced to all zeros using flips of length >=K.
# Insight: Consider the difference array D where D[0] = S[0], D[i] = S[i] XOR S[i-1] for i>=1.
# Flipping [l, r] toggles D[l] and D[r+1] (if r+1 < N).
# To make S all zeros, we need D all zeros (except D[N] which doesn't exist).
# So we need to pair up all positions where D[i]=1.
# Each operation pairs two positions i and j (i < j) with j-i >= K (since the segment length is j-i).
# So the problem reduces to: given positions where D[i]=1, can we pair them such that each pair has distance >=K?
# To maximize K, we want the maximum K such that the minimum distance between paired positions is at least K.

# How to maximize K? We want to pair the 1s in D such that the minimum distance between pairs is maximized.
# This is done by pairing the i-th smallest position with the (m-1-i)-th smallest position (greedy pairing from ends).
# Then K is the minimum distance between these pairs.

# Steps:
# 1. Build D: D[0] = int(S[0]), D[i] = int(S[i]) ^ int(S[i-1]) for i in 1..N-1.
#    Note: We don't need D[N] because flipping [l, N-1] only toggles D[l].
#    But actually, to make S all zeros, we need D[0..N-1] all zeros, and also the total parity must be 0.
#    However, if the number of 1s in S is odd, we cannot make it all zeros? But sample "100000000" has 1 one and answer is 8.

# Let's recompute D for "100000000":
# S = "100000000" (N=9)
# D[0] = '1' -> 1
# D[1] = '0' XOR '1' = 1
# D[2] = '0' XOR '0' = 0
# D[3] = 0
# D[4] = 0
# D[5] = 0
# D[6] = 0
# D[7] = 0
# D[8] = 0
# So D = [1,1,0,0,0,0,0,0,0]
# Positions with D[i]=1: i=0,1.

# To make D all zeros, we need to pair 0 and 1. The distance is 1, so K must be <=1? But answer is 8.

# Wait, I think I made a mistake. When we flip [l, r], it toggles S[l..r], which toggles:
# - S[l] (so D[l] changes if l>0, and D[0] if l=0)
# - S[r] (so D[r] changes if r < N-1, and D[r+1] if r < N-1)
# Actually, the
