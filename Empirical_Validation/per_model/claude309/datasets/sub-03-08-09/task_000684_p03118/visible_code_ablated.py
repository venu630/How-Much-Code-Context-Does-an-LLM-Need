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

      
          
    return F1

      
        
    return F1 % MOD

    """\int_0^x (ae^{-x} + F(x) + G(x)/e)"""
      
      
      
    return -a, F1, G1

    """\int_x^1 (ae^{-x} + F(x) + G(x)/e)"""
      
      
      
    return a, F1, G1

          
      
      
      
    return 0, F, G

      
      
          
    return dp0, dp1, dp2

        
        
          
          
              
    return dp0, dp1, dp2

        
          
        
          
    return dp0, dp1, dp2

        
      
    while len(F) > 0:
          
            
               
    return a, b

       
    if a & 1:
          
        
        
       
      
      
       
      
      
    return ans % MOD

       

        
        
      
        
        
      
      
      
      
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