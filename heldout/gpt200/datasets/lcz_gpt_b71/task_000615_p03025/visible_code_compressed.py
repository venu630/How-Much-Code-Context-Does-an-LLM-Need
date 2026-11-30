# ... 










 
def mod_COM(n, k):

    # ... 


# s = input()
# n = int(input())
COMinit()

    # ... 


def k_factor(M):

    # ... 

res = 0
an = pow(a, N, MOD)
 
[MASK]

print(res)
 

bn = pow(b, N, MOD)
for j in range(N):
    tmp = mod_mul(mod_mul(N, finv[N]), finv[j])
    tmp = mod_mul(tmp, bn)
    tmp = mod_mul(tmp, pow(a, j, MOD))
    tmp = mod_mul(tmp, k_factor(N+j))
    res = mod_add(res, tmp)
 

print(res)