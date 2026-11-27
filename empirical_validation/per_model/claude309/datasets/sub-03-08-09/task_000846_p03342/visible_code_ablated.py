import math

      
    for i in range(1, int(n**0.5)+1):
        if n % i == 0:
            divisors.append(i)
            if i != n // i:
                divisors.append()

    return divisors

          
      
    for i in range(digit):
        
            
    return res

      
      
    for i in range(n):
           
    return ans

         

    aa.sort(key = lambda x : x[0])
    for i in range(n):
        
    aa.sort(key = lambda x : x[1])
        
    return b

          
      
    for i in range(digit):
          
           
    return ans

    if(b<=-1):
        return [0 for i in range(a)]
    else:
        return [[0 for i in range(b)] for i in range(a)]

    return [v[0]+w[0],v[1]+w[1]]

dir4 = [[1,0],[0,1],[-1,0],[0,-1]]


    return max(y,min(z,x))

          
              
 
          
        while i > 0:
              
                
        return s
 
        while i <= self.size:
              
                
            
    a.sort()
      
      
    for i in range(n):
        if(now==a[i][0]):
            
        else:
              
            
              
    
    a.sort(key = lambda x : x[1])
    return a

              
            

        if self.par[x] == x:
            return x
        else:
              
            return self.par[x]

          
          
        if self.rank[x] < self.rank[y]:
              
        else:
              
            if self.rank[x] == self.rank[y]:
                  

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

    return range(len(x))




n = int(input())
a = list(map(int, input().split()))

left=0
right=0
total = a[0]
xor = a[0]
ans=1
[MASK]

print(ans)