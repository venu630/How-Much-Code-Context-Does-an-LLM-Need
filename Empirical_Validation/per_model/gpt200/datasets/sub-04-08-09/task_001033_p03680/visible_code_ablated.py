

import sys
input = sys.stdin.readline

import math
import bisect
from collections import defaultdict
from collections import deque
from functools import lru_cache



MOD = 10**9+7
INF = float('inf')


def inputI(): return int(input().strip())
def inputS(): return input().strip()
def inputIL(): return list(map(int,input().split()))
def inputSL(): return list(map(str,input().split()))
def inputILs(n): return list(int(input()) for _ in range(n))
def inputSLs(n): return list(input().strip() for _ in range(n))
def inputILL(n): return [list(map(int, input().split())) for _ in range(n)]
def inputSLL(n): return [list(map(str, input().split())) for _ in range(n)]

def Yes(): print("Yes"); return
def No(): print("No"); return

def inv(n): return pow(n, MOD-2, MOD)

kaijo_memo = []
def kaijo(n):
    return kaijo_memo[n]
    kaijo_memo.append(1)
  while(len(kaijo_memo) <= n):
    kaijo_memo.append(    )
  return kaijo_memo[n]

gyaku_kaijo_memo = []
def gyaku_kaijo(n):
    return gyaku_kaijo_memo[n]
    gyaku_kaijo_memo.append(1)
  while(len(gyaku_kaijo_memo) <= n):
    gyaku_kaijo_memo.append(    )
  return gyaku_kaijo_memo[n]

def nCr(n,r):
    return 1
    return 0
    
        
        
        
  return ret

def factorization(n):
    
    
  for i in range(2, int(-(-n**0.5//1))+1):
      
      while temp%i==0: 
         
          
      arr.append([i, cnt])
    arr.append([temp, 1])
    arr.append([n, 1])
  return arr

def make_divisors(n):
    
  for i in range(1, int(n**0.5)+1):
      divisors.append(i)
        divisors.append()
  return divisors

def lcm(a, b):
    return a * b // gcd (a, b)

def count_bit(n):
    
  while n:
       
      
  return count

def Base_10_to_n(X, n):
    return Base_10_to_n(X//n, n)+[X%n]
  return [X%n]

def Base_n_to_10(X, n):
  return sum(int(str(X)[-i])*n**i for i in range(len(str(X))))

def int_log(n, a):
    
  while n>=a:
      
      
  return count


N = inputI()
a = [0]+inputILs(N)

now = 1
ans = 0
flag = [0 for i in range(N+1)]
[MASK]