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

# The key observation is that the top of the pyramid (step 1) is the median of the three central blocks of step 2.
# The three central blocks of step 2 are the medians of their respective triplets in step 3, and so on.
# This creates a dependency chain from the top to the base (step N).
#
# Let the base (step N) be a permutation P of [1, 2, ..., 2N-1].
# The value at the top, x, must be the median of a sequence of values derived from P.
#
# Let's analyze the path of the central block. The central block of step i is the median of three blocks in step i-1.
# The three blocks in step i-1 are the central block and its two neighbors.
# This means the central block of step i-1 must be less than or equal to the central block of step i, and the neighbors must be arranged accordingly.
#
# Let C_i be the value of the central block of step i.
# The value at the top is C_1 = x.
# The value C_2 must be >= C_1 = x, because C_1 is the median of {C_2, L, R} (where L and R are neighbors of C_2 in step 2).
# For C_1 to be the median, at least one of L or R must be <= x. Since C_2 >= x, the median is x only if one of L or R is x and the other is >= x, or one is < x and the other is > x.
# However, a simpler invariant can be found by looking at the entire path.
#
# The value x must propagate up the pyramid. For x to be the median at each step, it must be present in the base (step N).
# Moreover, the values that form the "path" of medians must be arranged in a specific way.
#
# Consider the set of values that can influence the top. The top value x must be the median of three values in the second step.
# Each of those three values must be the median of three values in the third step, and so on.
# This implies that x must be the median of a set of 3^k values from the base for some k.
#
# However, a more direct combinatorial argument is possible.
# The value at the top is the median of the central 3x3 sub-pyramid of the base, which has 5 blocks.
# It is also the median of the central 5x5 sub-pyramid, which has 9 blocks, and so on.
# In general, the value at the top is the median of the central (2k-1) blocks of the base for k from 1 to N.
# The most restrictive condition is for k=N, where the top is the median of the entire base permutation.
#
# Therefore, a necessary condition is that x must be the median of the permutation P of [1, 2, ..., 2N-1].
# The median of an odd number of consecutive integers (2N-1) is the N-th element when sorted.
# So, the median of [1, ..., 2N-1] is N.
#
# This gives us our first check: if x != N, it's impossible. The sample input 2 (N=2, x=1) is a case where x != N, so the answer is "No".
#
# Now, assume x = N. We need to construct a permutation P of [1, ..., 2N-1] such that when the pyramid is filled, the top value is N.
#
# How to construct P?
# Let the base be an array `base` of size 2N-1.
# The top value is the median of `base[N-1]`, `base[N]`, and `base[N+1]` (0-indexed).
# To make the median N, we can place N in the center of the base: `base[N] = N`.
# Then we need one number less than N and one number greater than N in the adjacent positions.
# For example, `base[N-1] = N-1` and `base[N+1] = N+1`.
#
# Now, consider the step above. The value at position N-1 in step N-1 is the median of `base[N-2]`, `base[N-1]`, `base[N]`.
# We want this value to be N-1. So, we can set `base[N-2]` to a value less than N-1 (e.g., N-2) and `base[N]` is already N.
# Similarly, the value at position N in step N-1 is the median of `base[N-1]`, `base[N]`, `base[N+1]`, which is N.
# The value at position N+1 in step N-1 is the median of `base[N]`, `base[N+1]`, `base[N+2]`. We want this to be N+1.
# So, we set `base[N+2]` to a value greater than N+1 (e.g., N+2).
#
# This pattern suggests a construction:
# 1. Place the numbers from 1 to N-1 in the left half of the base, in increasing order.
# 2. Place the number N in the center.
# 3. Place the numbers from N+1 to 2N-1 in the right half, in increasing order.
#
# Let's test this for N=4 (x=4):
# base = [1, 2, 3, 4, 5, 6, 7]
# The top is the median of the central 3 elements: median(3, 4, 5) = 4. This works.
#
# However, the sample output for N=4, x=4 is different:
# [1, 6, 3, 7, 4, 5, 2]
# Let's check this:
# base = [1, 6, 3, 7, 4, 5, 2]
# Step 2 (medians of triplets):
#   median(1,6,3) = 3
#   median(6,3,7) = 6
#   median(3,7,4) = 4
#   median(7,4,5) = 5
#   median(4,5,2) = 4
# Step 2: [3, 6, 4, 5, 4]
# Step 3 (medians of triplets):
#   median(3,6,4) = 4
#   median(6,4,5) = 5
#   median(4,5,4) = 4
# Step 3: [4, 5, 4]
# Step 4 (medians of triplets):
#   median(4,5,4) = 4
# Step 4: [4]
# The top value is 4. This permutation also works.
#
# This shows that there can be multiple valid permutations. The problem asks for *a* possible permutation.
#
# Let's analyze the structure of a valid permutation.
# The value x must be present in the base.
# The values that form the "median path" must be arranged so that x is always the median at each step.
#
# A known construction for this problem is as follows:
# 1. If x is not N, output "No".
# 2. If x is N:
#    a. Create an array `res` of size 2N-1.
#    b. Place the numbers from 1 to N-1 in the first N-1 positions.
#    c. Place the number N at position N-1 (the center).
#    d. Place the numbers from N+1 to 2N-1 in the remaining positions.
#
# Let's verify this construction for N=3 (x=3):
# base = [1, 2, 3, 4, 5]
# Step 2: median(1,2,3)=2, median(2,3,4)=3, median(3,4,5)=4 -> [2, 3, 4]
# Step 3: median(2,3,4)=3 -> [3]
# The top is 3. It works.
#
# Another construction, which is more general and handles cases where x might not be the center of the base, is also possible.
# However, the condition x=N is necessary. Let's prove it.
# The value at the top is the result of a series of median operations. Each median operation on three numbers a, b, c returns the middle value.
# The set of numbers that can possibly reach the top is limited. The top value x must be present in the base.
# Consider the set S of numbers in the base that are less than or equal to x. Let |S| be the size of this set.
# For x to be the median of a triplet, at least one number in the triplet must be <= x and at least one must be >= x.
# As we move up the pyramid, the number of elements that can "support" x being the median decreases.
# The most restrictive case is the very top. The value x must be the median of some set of numbers from the base.
# The size of this set is 2N
