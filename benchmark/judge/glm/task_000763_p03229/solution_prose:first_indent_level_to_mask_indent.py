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
AtoZ = "abcdefghijklmnopqrstuvwxyz"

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
  divisors.sort()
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
A = ILs(N)
A.sort()

prev = (A[0],A[0])

ans = 0
flag = 1
q = deque(A[1:])
# The optimal arrangement is to place the smallest and largest numbers alternately.
# We can achieve this by using a deque and alternately appending from the left and right.
# However, a more efficient approach is to realize that the maximum sum is:
# 2 * (sum of the largest floor(N/2) numbers) - 2 * (sum of the smallest floor(N/2) numbers)
# - (the middle element if N is odd, which is subtracted once)
# But a simpler way is to calculate the sum of differences between the sorted array's elements
# when arranged in a "high-low-high-low" pattern.

# Let's sort the array first.
A.sort()

# We will create two pointers, one at the beginning (low) and one at the end (high).
# We will then alternate between taking from the high end and the low end.
# The sum will be the sum of absolute differences between these chosen elements.

# Initialize the sum of differences.
sum_diff = 0

# We will iterate from the second element to the last.
# The pattern is: A[N-1] - A[0], A[N-1] - A[1], A[N-2] - A[1], A[N-2] - A[2], ...
# This can be generalized as 2 * (sum of the upper half) - 2 * (sum of the lower half)
# with a special case for the middle element if N is odd.

# Let's calculate the sum of the upper half and the lower half.
# The upper half consists of the largest ceil(N/2) - 1 elements.
# The lower half consists of the smallest floor(N/2) elements.
# The middle element (if N is odd) is used only once.

# A more direct way to compute the sum:
# For i from 0 to N-2, the difference is A[N-1-i] - A[i].
# But this is not quite right for the pattern.

# Let's re-examine the pattern for N=5 (sorted: [1, 2, 3, 6, 8])
# Optimal arrangement: 3, 8, 1, 6, 2
# Differences: |3-8| + |8-1| + |1-6| + |6-2| = 5 + 7 + 5 + 4 = 21
# Let's see the pattern of chosen elements from the sorted array:
# We pick 3 (middle), then 8 (max), then 1 (min), then 6 (next max), then 2 (next min).
# The sum is (8-1) + (8-3) + (6-1) + (6-2) = 7 + 5 + 5 + 4 = 21.
# This is equivalent to 2*(8+6) - 2*(1+2) - 3 = 2*14 - 2*3 - 3 = 28 - 6 - 3 = 19. No.

# Let's try another pattern: high, low, high, low...
# For N=5: 8, 1, 6, 2, 3
# Sum: |8-1| + |1-6| + |6-2| + |2-3| = 7 + 5 + 4 + 1 = 17. Not max.

# Let's try low, high, low, high...
# For N=5: 1, 8, 2, 6, 3
# Sum: |1-8| + |8-2| + |2-6| + |6-3| = 7 + 6 + 4 + 3 = 20. Not max.

# The sample solution 3,8,1,6,2 is a bit different.
# It starts with the middle element.
# Let's generalize this.
# Sort the array: A[0...N-1]
# The optimal arrangement is:
# A[mid], A[N-1], A[0], A[N-2], A[1], A[N-3], ...
# where mid = N//2 if N is even, or (N-1)//2 if N is odd.
# For N=5, mid=2. A[2]=3. Then A[4]=8, A[0]=1, A[3]=6, A[1]=2.
# This matches the sample.

# Let's calculate the sum for this pattern.
# The sum is |A[mid] - A[N-1]| + |A[N-1] - A[0]| + |A[0] - A[N-2]| + |A[N-2] - A[1]| + ...
# This can be written as:
# (A[N-1] - A[mid]) + (A[N-1] - A[0]) + (A[N-2] - A[0]) + (A[N-2] - A[1]) + ...
# For N=5: (8-3) + (8-1) + (6-1) + (6-2) = 5 + 7 + 5 + 4 = 21.

# Let's find a general formula.
# The pairs of elements that are subtracted are:
# (A[N-1], A[mid]), (A[N-1], A[0]), (A[N-2], A[0]), (A[N-2], A[1]), ...
# The elements A[N-1] and A[N-2] are used twice.
# The elements A[0] and A[1] are used twice.
# The element A[mid] is used once.

# So the sum is:
# 2 * (A[N-1] + A[N-2] + ... + A[N - floor(N/2)]) 
# - 2 * (A[0] + A[1] + ... + A[floor(N/2) - 1])
# - (A[mid] if N is odd)

# Let's test this for N=5.
# floor(N/2) = 2.
# Sum = 2*(A[4]+A[3]) - 2*(A[0]+A[1]) - A[2]
# = 2*(8+6) - 2*(1+2) - 3 = 2*14 - 2*3 - 3 = 28 - 6 - 3 = 19. Incorrect.

# Let's re-derive.
# The sum of differences is:
# (A[N-1] - A[mid]) + (A[N-1] - A[0]) + (A[N-2] - A[0]) + (A[N-2] - A[1]) + ... + (A[mid+1] - A[mid-1])
# = A[N-1] - A[mid] + A[N-1] - A[0] + A[N-2] - A[0] + A[N-2] - A[1] + ...
# = 2*(A[N-1] + A[N-2] + ... + A[mid+1]) - 2*(A[0] + A[1] + ... + A[mid-1]) - A[mid]

# For N=5, mid=2.
# Sum = 2*(A[4]+A[3]) - 2*(A[0]+A[1]) - A[2]
# = 2*(8+6) - 2*(1+2) - 3 = 28 - 6 - 3 = 19. Still incorrect.

# Let's look at the sample again: 3,8,1,6,2
# The sum is |3-8| + |8-1| + |1-6| + |6-2|
# = (8-3) + (8-1) + (6-1) + (6-2)
# = 8-3 + 8-1 + 6-1 + 6-2
# = (8+8+6+6) - (3+1+1+2)
# = 28 - 7 = 21.

# The elements used from the high end are A[4] and A[3].
# The elements used from the low end are A[0], A[1], A[2].
# The sum is 2*(A[4]+A[3]) - (A[0]+A[1]+A[2]).
# = 2*(8+6) - (1+2+3) = 28 - 6 = 22. Incorrect.

# Let's try another approach.
# The maximum sum is the sum of all adjacent differences in the optimal arrangement.
# The optimal arrangement is to place the numbers in a "zig-zag" pattern.
# This means we want to alternate between high and low numbers as much as possible.
# The sum of absolute differences will be maximized if we use the largest and smallest numbers multiple times.

# Consider the sorted array A[0...N-1].
# The maximum sum S can be calculated as:
# S = 2 * (sum of the largest floor(N/2) numbers) - 2 * (sum of the smallest floor(N/2) numbers)
# If N is odd, we subtract the middle element once.
# If N is even, we don't subtract anything.

# Let's test this for N=5 (floor(5/
print(ans)
