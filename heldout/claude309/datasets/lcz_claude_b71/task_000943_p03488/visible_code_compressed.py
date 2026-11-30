# ... 




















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
 
s = input()
x,y = list(map(int, input().split()))
 

now = 0
right = 0
while(True):
    if(len(s)==now):
        break
    if(s[now]=='T'):
        break
    right+=1
    now+=1
#
x -= right
chain = 0
xy = 0
seg = [[],[]]
[MASK]

    # ... 

#print(seg,x,y)
 

    # ... 

#print(dp)
if(dp[-1][abs(x)]==0):
    print("No")
    exit()
 

    # ... 

#print(dp)
if(dp[-1][abs(y)]==0):
    print("No")
    exit()
 

    # ... 