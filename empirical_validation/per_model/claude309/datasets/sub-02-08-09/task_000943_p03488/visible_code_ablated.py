import math

def make_divisors(n):
      
    for i in range(1, int(n**0.5)+1):
        if n % i == 0:
            divisors.append(i)
            if i != n // i:
                divisors.append()

    return divisors

def ValueToBits(x,digit):
          
      
    for i in range(digit):
        
            
    return res

def BitsToValue(arr):
      
      
    for i in range(n):
           
    return ans

def ZipArray(a):
         

    aa.sort(key = lambda x : x[0])
    for i in range(n):
        
    aa.sort(key = lambda x : x[1])
        
    return b

def ValueToArray10(x, digit):
          
      
    for i in range(digit):
          
           
    return ans

def Zeros(a,b):
    if(b<=-1):
        return [0 for i in range(a)]
    else:
        return [[0 for i in range(b)] for i in range(a)]

def AddV2(v,w):
    return [v[0]+w[0],v[1]+w[1]]



def clamp(x,y,z):
    return max(y,min(z,x))

class Bit:
    def __init__(self, n):
          
              
 
    def sum(self, i):
          
        while i > 0:
              
                
        return s
 
    def add(self, i, x):
        while i <= self.size:
              
                
            
def Zaatsu(a):
    a.sort()
      
      
    for i in range(n):
        if(now==a[i][0]):
            
        else:
              
            
              
    
    a.sort(key = lambda x : x[1])
    return a

class UnionFind:
    def __init__(self, n):
              
            

    def find(self, x):
        if self.par[x] == x:
            return x
        else:
              
            return self.par[x]

    def union(self, x, y):
          
          
        if self.rank[x] < self.rank[y]:
              
        else:
              
            if self.rank[x] == self.rank[y]:
                  

    def same_check(self, x, y):
        return self.find(x) == self.find(y)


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

def rl(x):
    return range(len(x))




  input()
   input()

while(True):
    if(len(s)==now):
        break
    if(s[now]=='T'):
        break
    
    
[MASK]

if(chain>0):
    seg[xy].append(chain)




if(abs(x)>m):
    print("No")
    exit()


for i in range(n):
      
    for j in range(m+1):
        if(dp[i][j]==1):
            if(j+nowlen<=m):
                
            if(j-nowlen>=0):
                
                
if(dp[-1][abs(x)]==0):
    print("No")
    exit()


if(abs(y)>m):
    print("No")
    exit()


for i in range(n):
      
    for j in range(m+1):
        if(dp[i][j]==1):
            if(j+nowlen<=m):
                
            if(j-nowlen>=0):
                
                
if(dp[-1][abs(y)]==0):
    print("No")
    exit()

print("Yes")