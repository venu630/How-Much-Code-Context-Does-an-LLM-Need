import sys
input = sys.stdin.readline
import math
import bisect
from collections import defaultdict
from collections import deque
from functools import lru_cache
MOD = 10**9+7
INF = float('inf')
def inputI():  input()
def inputS():  input()
def inputIL():  input()
def inputSL():  input()
def inputILs(n):  input()   
def inputSLs(n):  input()   
def inputILL(n):  input()   
def inputSLL(n):  input()   
def Yes(): print("Yes");
def No(): print("No");
def inv(n):  
kaijo_memo = []
def kaijo(n):
     
    kaijo_memo.append(1)
    kaijo_memo.append(kaijo_memo[-1]*len(kaijo_memo)%MOD)
   
gyaku_kaijo_memo = []
def gyaku_kaijo(n):
     
    gyaku_kaijo_memo.append(1)
    gyaku_kaijo_memo.append(gyaku_kaijo_memo[-1]*pow(len(gyaku_kaijo_memo),MOD-2,MOD)%MOD)
   
def nCr(n,r):
     
     
  ret=1
  ret=ret*kaijo(n)%MOD
  ret=ret*gyaku_kaijo(r)%MOD
  ret=ret*gyaku_kaijo(n-r)%MOD
   
def factorization(n):
  arr= []
  temp=n
      cnt=0
        cnt+=1
        temp//=i
      arr.append([i,cnt])
    arr.append([temp,1])
    arr.append([n,1])
   
def make_divisors(n):
  divisors= []
      divisors.append(i)
        divisors.append(n//i)
   
def lcm(a, b):
      
def count_bit(n):
  count=0
    n&=n-1
    count+=1
   
def Base_10_to_n(X, n):
     
   
def Base_n_to_10(X, n):
       
def int_log(n, a):
  count=0
    n//=a
    count+=1
   
N = inputI()
a = [0]+inputILs(N)
now = 1
ans = 0
flag = [0 for i in range(N+1)]
[MASK]