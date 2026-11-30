     
    for i in range(1, int(n**0.5)+1):
            divisors.append(i)
                divisors.append()
     
        
    
    for i in range(digit):
        
        
     
    
    
    for i in range(n):
        
     
        
    aa.sort(key=lambda x:x[0])
    for i in range(n):
        
    aa.sort(key=lambda x:x[1])
       
     
        
    
    for i in range(digit):
        
        
     
            
               
     
dir4 = [[1,0],[0,1],[-1,0],[0,-1]]
     
        
          
        
        while i > 0:
            
            
         
        while i <= self.size:
            
            
    a.sort()
    
    
    for i in range(n):
            
            
            
            
    a.sort(key=lambda x:x[1])
     
             
          
             
            
             
        
        
            
            
                
         
'''
def cmb(n, r, p):
    if (r < 0) or (n < r):
        return 0
    r = min(r, n - r)
    return fact[n] * factinv[r] * factinv[n-r] % p
p = 2
N = 10 ** 6 + 2
fact = [1, 1]  # fact[n] = (n! mod p)
factinv = [1, 1]  # factinv[n] = ((n!)^(-1) mod p)
inv = [0, 1]  # factinv 計算用
for i in range(2, N + 1):
    fact.append((fact[-1] * i) % p)
    inv.append((-inv[p % i] * (p // i)) % p)
    factinv.append((factinv[-1] * inv[-1]) % p)
'''
     
s=input()
x,y=list(map(int,input().split()))
now = 0
right = 0
while(True):
        
        
    
    
x -= right
chain = 0
xy = 0
seg = [[],[]]
[MASK]
    seg[xy].append(chain)
n = len(seg[0])
m = sum(seg[0])
    print("No")
    exit()
dp=[[0 for i in range(m+1)] for i in range(n+1)]
dp[0][0]=1
for i in range(n):
    
    for j in range(m+1):
                
                
    print("No")
    exit()
n = len(seg[1])
m = sum(seg[1])
    print("No")
    exit()
dp=[[0 for i in range(m+1)] for i in range(n+1)]
dp[0][0]=1
for i in range(n):
    
    for j in range(m+1):
                
                
    print("No")
    exit()
print("Yes")