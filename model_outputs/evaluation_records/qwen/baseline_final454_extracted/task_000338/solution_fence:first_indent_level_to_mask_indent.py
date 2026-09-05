import math
#import sys
#input = sys.stdin.readline

def make_divisors(n):
    divisors = []
    for i in range(1, int(n**0.5)+1):
        if n % i == 0:
            divisors.append(i)
            if i != n // i:
                divisors.append(n//i)

    # divisors.sort()
    return divisors

def ValueToBits(x,digit):
    res = [0 for i in range(digit)]
    now = x
    for i in range(digit):
        res[i]=now%2
        now = now >> 1
    return res

def BitsToValue(arr):
    n = len(arr)
    ans = 0
    for i in range(n):
        ans+= arr[i] * 2**i
    return ans

def ZipArray(a):
    aa = [[a[i],i]for i in range(n)]

    aa.sort(key = lambda x : x[0])
    for i in range(n):
        aa[i][0]=i+1
    aa.sort(key = lambda x : x[1])
    b=[aa[i][0] for i in range(len(a))]
    return b

def ValueToArray10(x, digit):
    ans = [0 for i in range(digit)]
    now = x
    for i in range(digit):
        ans[digit-i-1] = now%10
        now = now //10
    return ans

def Zeros(a,b):
    if(b<=-1):
        return [0 for i in range(a)]
    else:
        return [[0 for i in range(b)] for i in range(a)]

def AddV2(v,w):
    return [v[0]+w[0],v[1]+w[1]]

dir4 = [[1,0],[0,1],[-1,0],[0,-1]]


def clamp(x,y,z):
    return max(y,min(z,x))

class Bit:
    def __init__(self, n):
        self.size = n
        self.tree = [0] * (n + 1)
 
    def sum(self, i):
        s = 0
        while i > 0:
            s += self.tree[i]
            i -= i & -i
        return s
 
    def add(self, i, x):
        while i <= self.size:
            self.tree[i] += x
            i += i & -i
            
#
def Zaatsu(a):
    a.sort()
    now = a[0][0]
    od = 0
    for i in range(n):
        if(now==a[i][0]):
            a[i][0]=od
        else:
            now = a[i][0]
            od+=1
            a[i][0] = od
    
    a.sort(key = lambda x : x[1])
    return a

class UnionFind:
    def __init__(self, n):
        self.par = [i for i in range(n+1)]
        self.rank = [0] * (n+1)

    # 検索
    def find(self, x):
        if self.par[x] == x:
            return x
        else:
            self.par[x] = self.find(self.par[x])
            return self.par[x]

    # 併合
    def union(self, x, y):
        x = self.find(x)
        y = self.find(y)
        if self.rank[x] < self.rank[y]:
            self.par[x] = y
        else:
            self.par[y] = x
            if self.rank[x] == self.rank[y]:
                self.rank[x] += 1

    # 同じ集合に属するか判定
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

# a = list(map(int, input().split()))

#################################################
#################################################
#################################################
#################################################

#31-

n = int(input())
a = list(map(int, input().split()))

left=0
right=0
total = a[0]
xor = a[0]
ans=1
for i in range(n):
    for j in range(i, n):
        if i == 0:
            if j == 0:
                current_xor = a[0]
            else:
                current_xor = a[j] ^ (a[j-1] if j > 0 else 0)
                # Recalculate properly using prefix XOR
        # Better approach: use prefix XOR array
        pass

# Actually, let's use the standard approach for maximum XOR subarray
# Build prefix XOR array: pre[0] = 0, pre[i] = a[0]^a[1]^...^a[i-1]
# Then XOR of subarray [i,j] = pre[j+1] ^ pre[i]

# But since the code already has some variables, let's implement the O(n^2) approach
# which is acceptable for small n (though problem doesn't specify constraints)

# Reinitialize for proper calculation
ans = 0
for i in range(n):
    current_xor = 0
    for j in range(i, n):
        current_xor ^= a[j]
        if current_xor > ans:
            ans = current_xor

# But the code has ans=1 initially, so let's fix that
# Actually, the problem might have negative numbers? But XOR is non-negative
# So ans should start at 0

# However, looking at the given code structure, it seems they want a specific approach
# Let me check the variables: left=0, right=0, total=a[0], xor=a[0], ans=1

# Given the context, the most likely intended solution is the O(n^2) approach
# But since the placeholder is in a loop structure, let's complete it properly

# Actually, the standard efficient solution uses a trie, but given the code structure
# and that it's a simple placeholder, likely they want the O(n^2) approach

# Let's rewrite the loop to compute all subarray XORs
ans = 0
for i in range(n):
    xor_val = 0
    for j in range(i, n):
        xor_val ^= a[j]
        if xor_val > ans:
            ans = xor_val

print(ans)




























































