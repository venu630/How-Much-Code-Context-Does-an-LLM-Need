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
def inputI():  input()
def inputS():  input()
def inputIL():  input()
def inputSL():  input()
def inputILs(n):  input()    
def inputSLs(n):  input()    
def inputILL(n):   input()    
def inputSLL(n):   input()    

######OUTPUT######
def Yes(): print("Yes"); 
def No(): print("No"); 

#####Inverse#####
def inv(n):    

######Combination######
kaijo_memo = []
def kaijo(n):
  if(len(kaijo_memo) > n):
     
  if(len(kaijo_memo) == 0):
    kaijo_memo.append(1)
  while(len(kaijo_memo) <= n):
    kaijo_memo.append(kaijo_memo[-1] * len(kaijo_memo) % MOD)
   

gyaku_kaijo_memo = []
def gyaku_kaijo(n):
  if(len(gyaku_kaijo_memo) > n):
     
  if(len(gyaku_kaijo_memo) == 0):
    gyaku_kaijo_memo.append(1)
  while(len(gyaku_kaijo_memo) <= n):
    gyaku_kaijo_memo.append(gyaku_kaijo_memo[-1] * pow(len(gyaku_kaijo_memo),MOD-2,MOD) % MOD)
   

def nCr(n,r):
  if(n == r):
     
  if(n < r or r < 0):
     
  ret = 1
  ret = ret * kaijo(n) % MOD
  ret = ret * gyaku_kaijo(r) % MOD
  ret = ret * gyaku_kaijo(n-r) % MOD
   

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
   

#####MakeDivisors######
def make_divisors(n):
  divisors = []
  for i in range(1, int(n**0.5)+1):
    if n % i == 0:
      divisors.append(i)
      if i != n // i: 
        divisors.append(n//i)
   

#####LCM#####
def lcm(a, b):
           

#####BitCount#####
def count_bit(n):
  count = 0
  while n:
    n &= n -1
    count += 1
   

#####ChangeBase#####
def Base_10_to_n(X, n):
  if X//n:
      
   

def Base_n_to_10(X, n):
       

#####IntLog#####
def int_log(n, a):
  count = 0
  while n>=a:
    n //= a
    count += 1
   

#############
# Main Code #
#############

N = inputI()
a = [0]+inputILs(N)

now = 1
ans = 0
flag = [0 for i in range(N+1)]
[MASK]