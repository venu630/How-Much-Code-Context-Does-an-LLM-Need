import numpy as np
from collections import defaultdict
from functools import reduce

import numpy as np
MOD = 1000000007

def mod_add(a, b):
  return (a+b)%MOD

def mod_sub(a, b):
  return (a+MOD-b)%MOD

def mod_mul(a, b):
  return (a*b)%MOD

#互いに素なa,bについて、a*x+b*y=1の一つの解
def extgcd(a,b):
      
      
    while w[2]!=1:
          
          
          
          
          
    return w[0], w[1]

def mod_inv(a):
         
    return (MOD+x%MOD)%MOD

def mod_div(a, b):
    return a*mod_inv(b)%MOD

def mod_pow(a, b):
      
    while b > 0:
        if b & 1:
                  
              
          
    return res

MAX = 200010

fac  = np.zeros(MAX, dtype=int)
finv = np.zeros(MAX, dtype=int)
inv  = np.zeros(MAX, dtype=int)

def COMinit():
        
        
      
    for i in range(2, MAX):
                
                  ;
                ;

def mod_COM(n, k):
    if n < k:
        return 0
    if n < 0 or k < 0:
        return 0
    return fac[n] * (finv[k] * finv[n - k] % MOD) % MOD;


# s = input()
# n = int(input())
COMinit()
N, A, B, C = list(map(int, input().split()))

a = mod_div(A, 100)
b = mod_div(B, 100)
c = mod_div(C, 100)

k_factor_memo = {}
def k_factor(M):
    if M in k_factor_memo:
        return k_factor_memo[M]
    if C == 100-C:
          

           
          
        return res
         
        
        
       
       
       
      
    return res

res = 0
an = pow(a, N, MOD)

[MASK]
print(res)

bn = pow(b, N, MOD)
for j in range(N):
        
       
         
       
       

print(res)