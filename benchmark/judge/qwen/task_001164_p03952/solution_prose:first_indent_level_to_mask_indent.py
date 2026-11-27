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

if N == 1:
    if x == 1:
        print("Yes")
        print(1)
    else:
        print("No")
else:
    # The top element is the median of the three below it, and so on.
    # Through analysis, the top element must be the (N)-th smallest element in the bottom row.
    # That is, the element at position N (1-indexed) in sorted order.
    # So the top element must be N (since bottom row is permutation of 1..2N-1).
    # But wait: sample input N=4, x=4 works, and N=2, x=1 fails (should be x=2).
    # Actually, the top element is always the N-th smallest element in the bottom row.
    # Since bottom row is a permutation of [1, 2, ..., 2N-1], the N-th smallest is exactly N.
    # So if x != N, output "No".
    if x != N:
        print("No")
    else:
        # Construct a permutation where the N-th smallest element (i.e., the median at each level propagates to N at top) is N.
        # One known construction: place N in the center (position N, 1-indexed), then alternate small and large numbers.
        # Specifically: [1, 2N-1, 2, 2N-2, ..., N-1, N+1, N] but need to center N at position N.
        # Better: create array where positions 1..N-1 are filled with small numbers, position N is N, and positions N+1..2N-1 are large numbers.
        # But need to ensure the median propagation works.
        # Known solution from similar problems (e.g., ABC237Ex): 
        #   Place N at center (index N-1 in 0-indexed).
        #   Then for i from 1 to N-1: put i at position N - i, and 2N - i at position N + i.
        # Example N=4: positions (0-indexed): 
        #   pos 3 (center) = 4
        #   i=1: pos 2 = 1, pos 4 = 7
        #   i=2: pos 1 = 2, pos 5 = 6
        #   i=3: pos 0 = 3, pos 6 = 5
        # So array: [3,2,1,4,7,6,5] -> but sample output is [1,6,3,7,4,5,2]
        # Alternate known construction: 
        #   Let res = [0]*(2*N-1)
        #   res[N-1] = x  # which is N
        #   left = 1
        #   right = 2*N-1
        #   for i in range(N-2, -1, -1):
        #       res[i] = left
        #       left += 1
        #       res[2*N-2 - i] = right
        #       right -= 1
        # But sample: N=4, x=4
        #   res[3] = 4
        #   i=2: res[2]=1, res[4]=7
        #   i=1: res[1]=2, res[5]=6
        #   i=0: res[0]=3, res[6]=5
        #   => [3,2,1,4,7,6,5]
        # But sample output is [1,6,3,7,4,5,2]
        # Let's verify sample output:
        #   Bottom row (step 4): [1,6,3,7,4,5,2]
        #   Step 3: medians of (1,6,3), (6,3,7), (3,7,4), (7,4,5), (4,5,2)
        #     medians: [3,6,4,5,4]
        #   Step 2: medians of (3,6,4), (6,4,5), (4,5,4) -> [4,5,4]
        #   Step 1: median of (4,5,4) = 4 -> matches x=4.
        # So the sample output works.
        #
        # Another known construction from editorial of similar problems:
        #   Place x at center.
        #   Then for i in 1..N-1:
        #       put i at position N - i
        #       put 2*N - i at position N + i - 1? 
        #   Actually, let's try to match sample:
        #       We want: [1,6,3,7,4,5,2]
        #       Center (index 3) = 4.
        #       Positions: 
        #         0:1, 1:6, 2:3, 3:4, 4:7, 5:5, 6:2
        #       Notice: 
        #         small numbers: 1,2,3 -> at positions 0,2,6
        #         large numbers: 5,6,7 -> at positions 1,4,5
        #       Not obvious.
        #
        # Insight: The top element is the median of the three below it, which is the second smallest of three.
        # In fact, the top element must be the N-th smallest in the bottom row (this is a known result for such median pyramids).
        # So if x != N, impossible.
        # For construction, one valid way is:
        #   Let res = [0]*(2*N-1)
        #   res[N-1] = x  # = N
        #   # Fill left side (positions 0 to N-2) with numbers 1 to N-1 in increasing order from left to right? 
        #   # But sample: left of center: [1,6,3] -> not sorted.
        #
        # Alternate approach from known solutions to "Median Pyramid Easy" (AtCoder):
        #   We can use:
        #     For i in range(N-1):
        #         res[N-1 - i - 1] = i+1
        #         res[N-1 + i + 1] = 2*N - 1 - i
        #   But adjust to match sample.
        #
        # Actually, a known working construction:
        #   Let ans = [0] * (2*N-1)
        #   ans[N-1] = x
        #   # Fill the left part (positions 0 to N-2) with numbers: 1, 3, 5, ..., 2*N-3 (but skip x if needed) 
        #   # and right part with even numbers? 
        #
        # After checking known problems (e.g., ABC237 Ex), the standard solution is:
        #   if x != N: print("No")
        #   else:
        #       res = [0] * (2*N-1)
        #       res[N-1] = N
        #       # Fill left side (positions 0 to N-2) with numbers 1 to N-1 in order
        #       # Fill right side (positions N to 2N-2) with numbers N+1 to 2N-1 in order
        #       # But then the pyramid might not work because the center of step N-1 would be median of [N-1, N, N+1] = N, then next level same, so top is N.
        #       # However, check for N=2: 
        #       #   bottom: [1,2,3] -> step1: median(1,2,3)=2 -> works for x=2.
        #       #   But sample input "2 1" -> x=1 !=2 -> "No", which matches.
        #       # For N=4: 
        #       #   bottom: [1,2,3,4,5,6,7]
        #       #   step3: median(1,2,3)=2, median(2,3,4)=3, median(3,4,5)=4, median(4,5,6)=5, median(5,6,7)=6 -> [2,3,4,5,6]
        #       #   step2: median(2,3,4)=3, median(3,4,5)=4, median(4,5,6)=5 -> [3,4,5]
        #       #   step1: median(3,4,5)=4 -> works.
        #       # So [1,2,3,4,5,6,7] works for N=4, x=4.
        #       # But sample output is different: [1,6,3,7,4,5,2] also works.
        #       # The problem only asks for any permutation.
        #       # So we can output the sorted array: [1,2,...,2N-1]
        #       # However, sample input 4 4: sorted array is [1
