    divisors= []
        if n % i == 0:
            divisors.append(i)
            if i != n // i:
                divisors.append(n//i)
     
    res= [0for i in range(digit)]
    now=x
        res[i]=now%2
        now=now>>1
     
    n=len(arr)
    ans=0
        ans+=arr[i]*2**i
     
    aa= [[a[i],i]for i in range(n)]
    aa.sort(key=lambda x:x[0])
        aa[i][0]=i+1
    aa.sort(key=lambda x:x[1])
    b=[aa[i][0]for i in range(len(a))]
     
    ans= [0for i in range(digit)]
    now=x
        ans[digit-i-1]=now%10
        now=now//10
     
    if(b<=-1):
            
    else:
               
     
     
        self.size=n
        self.tree= [0]* (n+1)
        s=0
            s+=self.tree[i]
            i-=i&-i
         
            self.tree[i]+=x
            i+=i&-i
    a.sort()
    now=a[0][0]
    od=0
        if(now==a[i][0]):
            a[i][0]=od
        else:
            now=a[i][0]
            od+=1
            a[i][0]=od
    a.sort(key=lambda x:x[1])
     
        self.par= [i for i in range(n+1)]
        self.rank= [0]* (n+1)
        if self.par[x] == x:
             
        else:
            self.par[x]=self.find(self.par[x])
             
        x=self.find(x)
        y=self.find(y)
        if self.rank[x] < self.rank[y]:
            self.par[x]=y
        else:
            self.par[y]=x
            if self.rank[x] == self.rank[y]:
                self.rank[x]+=1
         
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
    if(len(s)==now):
        
    if(s[now]=='T'):
        
    right+=1
    now+=1
[MASK]
if(chain>0):
    seg[xy].append(chain)
if(abs(x)>m):
    print("No")
    exit()
    nowlen=seg[0][i]
        if(dp[i][j]==1):
            if(j+nowlen<=m):
                dp[i+1][j+nowlen]=1
            if(j-nowlen>=0):
                dp[i+1][j-nowlen]=1
if(dp[-1][abs(x)]==0):
    print("No")
    exit()
if(abs(y)>m):
    print("No")
    exit()
    nowlen=seg[1][i]
        if(dp[i][j]==1):
            if(j+nowlen<=m):
                dp[i+1][j+nowlen]=1
            if(j-nowlen>=0):
                dp[i+1][j-nowlen]=1
if(dp[-1][abs(y)]==0):
    print("No")
    exit()
print("Yes")