import sys
import numpy as np

read = sys.stdin.buffer.read
readline = sys.stdin.buffer.readline
readlines = sys.stdin.buffer.readlines

MOD = 1_000_000_007

lim = 1 << 10
fact = np.ones(lim, np.int64)
for n in range(1, lim):
            
fact_inv = np.ones(lim, np.int64)
fact_inv[-1] = pow(int(fact[-1]), MOD - 2, MOD)
for n in range(lim - 1, 0, -1):
            
inv = np.zeros(lim, np.int64)
inv[1:] = fact[:-1] * fact_inv[1:] % MOD

def integrate_poly_0x(F):
      
          
    return F1

def integrate_poly_x1(F):
      
        
    return F1 % MOD

def integrate_0x(a, F, G):
    """\int_0^x (ae^{-x} + F(x) + G(x)/e)"""
      
      
      
    return -a, F1, G1

def integrate_x1(a, F, G):
    """\int_x^1 (ae^{-x} + F(x) + G(x)/e)"""
      
      
      
    return a, F1, G1

def integrate_01(a, F, G):
          
      
      
      
    return 0, F, G

def one_to_zero(dp0, dp1, dp2):
      
      
          
    return dp0, dp1, dp2

def zero_to_one(dp0, dp1, dp2):
        
        
          
          
              
    return dp0, dp1, dp2

def zero_to_zero(dp0, dp1, dp2):
        
          
        
          
    return dp0, dp1, dp2

def integrate_poly_01_with_exp(F):
    # int_0^1 e^{-x}F(x)dx = a + b/e の計算
        
      
    while len(F) > 0:
          
            
               
    return a, b

def integrate_01_with_exp(a, F, G):
    # int_0^1 e^{-x}(ae^{-x}+F(x)+G(x)/e) = a + b/e +c/e^2の計算
       
    if a & 1:
          
        
        
       
      
      
       
      
      
    return ans % MOD

def get_ans(dp0, dp1, dp2):
       

        
        
      
        
        
      
      
      
      
    return ans

N = int(readline())
S = [1 if x == 'X' else 0 for x in readline().rstrip().decode()]
N += 10

dp0 = [0, np.zeros(N, np.int64), np.zeros(N, np.int64)]
dp1 = [0, np.zeros(N, np.int64), np.zeros(N, np.int64)]
dp2 = [0, np.zeros(N, np.int64), np.zeros(N, np.int64)]

if S[0] == 1:
      
else:
      
      
      
[MASK]
print(*get_ans(dp0, dp1, dp2))