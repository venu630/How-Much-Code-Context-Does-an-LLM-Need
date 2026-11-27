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
from collections import Counter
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
    while b:
        a, b = b, a % b
    return a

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
def base_10_to_n(X, n):
  if X//n:
    return base_10_to_n(X//n, n)+[X%n]
  return [X%n]

def base_n_to_10(X, n):
  return sum(int(str(X)[-i-1])*n**i for i in range(len(str(X))))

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
N = I()
A = IL()
B = IL()

# Check if it's possible to pass all exams
if sum(A) < sum(B):
    print(-1)
    exit()

# Calculate the deficit for each exam (how much we need to increase A_i to meet B_i)
# If A_i >= B_i, no need to increase; otherwise, we need (B_i - A_i) more points
deficit = [max(0, B[i] - A[i]) for i in range(N)]
total_deficit = sum(deficit)

# If there's no deficit, we don't need to change anything
if total_deficit == 0:
    print(0)
    exit()

# We need to take points from exams where A_i > B_i (surplus) to cover the deficit
# For exams where A_i > B_i, the surplus is (A_i - B_i)
surplus_list = []
for i in range(N):
    if A[i] > B[i]:
        surplus_list.append(A[i] - B[i])

# Sort surplus in descending order to use the largest surpluses first (greedy approach)
surplus_list.sort(reverse=True)

# Count how many exams we need to modify
# We start with the exams that have deficit (A_i < B_i) - these must be modified
# Then we use surplus from other exams to cover the deficit
modified_count = 0
current_deficit = total_deficit

# All exams with deficit must be modified
for i in range(N):
    if deficit[i] > 0:
        modified_count += 1

# Now try to cover the deficit using surplus from exams that are already "good" (A_i >= B_i)
# We want to minimize the total number of modifications, so we try to use surplus from exams
# that we wouldn't otherwise need to modify
surplus_index = 0
while current_deficit > 0 and surplus_index < len(surplus_list):
    current_deficit -= surplus_list[surplus_index]
    surplus_index += 1
    # Each surplus exam we use adds one more modification (since we're taking points from it)
    modified_count += 1

# If we still have deficit remaining, it's impossible (but we already checked sum(A) >= sum(B))
# So this shouldn't happen, but just in case
if current_deficit > 0:
    print(-1)
    exit()

print(modified_count)
