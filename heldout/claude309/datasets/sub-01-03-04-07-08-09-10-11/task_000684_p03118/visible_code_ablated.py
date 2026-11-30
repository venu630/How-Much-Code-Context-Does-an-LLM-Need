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
    
    
     
    
    
     
    """\int_0^x (ae^{-x} + F(x) + G(x)/e)"""
    
    
    
    
    """\int_x^1 (ae^{-x} + F(x) + G(x)/e)"""
    
    
    
     
    
    
    
    
     
    
    
     
     
    
    
     
     
     
     
    
     
     
     
     
    
    
    while len(F) > 0:
        
        
        
     
    
        
    
    
    
    
    
    
    
    
     
    
    
    
    
    
    
    
    
    
    
     
N=int(readline())
S= [1if x=='X'else 0for x in readline().rstrip().decode()]
N += 10
dp0 = [0, np.zeros(N, np.int64), np.zeros(N, np.int64)]
dp1 = [0, np.zeros(N, np.int64), np.zeros(N, np.int64)]
dp2 = [0, np.zeros(N, np.int64), np.zeros(N, np.int64)]
    
    
    
    
[MASK]
print(*get_ans(dp0, dp1, dp2))