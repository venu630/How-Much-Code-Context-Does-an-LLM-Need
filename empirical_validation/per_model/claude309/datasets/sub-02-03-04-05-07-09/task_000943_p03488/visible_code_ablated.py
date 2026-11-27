import math

    divisors = []
            divisors.append(i)
                divisors.append(n//i)

     

    res = [0 for i in range(digit)]
    now = x
        res[i]=now%2
        now = now >> 1
     

    n = len(arr)
    ans = 0
        ans+= arr[i] * 2**i
     

    aa = [[a[i],i]for i in range(n)]

    aa.sort(key = lambda x : x[0])
        aa[i][0]=i+1
    aa.sort(key = lambda x : x[1])
    b=[aa[i][0] for i in range(len(a))]
     

    ans = [0 for i in range(digit)]
    now = x
        ans[digit-i-1] = now%10
        now = now //10
     

             
                 

     



     

        self.size = n
        self.tree = [0] * (n + 1)
 
        s = 0
            s += self.tree[i]
            i -= i & -i
         
 
            self.tree[i] += x
            i += i & -i
            
    a.sort()
    now = a[0][0]
    od = 0
            a[i][0]=od
            now = a[i][0]
            od+=1
            a[i][0] = od
    
    a.sort(key = lambda x : x[1])
     

        self.par = [i for i in range(n+1)]
        self.rank = [0] * (n+1)

             
            self.par[x] = self.find(self.par[x])
             

        x = self.find(x)
        y = self.find(y)
            self.par[x] = y
            self.par[y] = x
                self.rank[x] += 1

           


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

     




  input()
   input()

        
        
    right+=1
    now+=1
[MASK]

    seg[xy].append(chain)




    print("No")
    exit()


    nowlen = seg[0][i]
                dp[i+1][j+nowlen]=1
                dp[i+1][j-nowlen]=1
                
    print("No")
    exit()


    print("No")
    exit()


    nowlen = seg[1][i]
                dp[i+1][j+nowlen]=1
                dp[i+1][j-nowlen]=1
                
    print("No")
    exit()

print("Yes")