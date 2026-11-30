# ... 





def popcount64(x):

    # ... 

N, K, S, T = map(int, readline().split())
lim = 60
calc = [0]*lim
for n in range(lim):
    for j in range(K):
        calc[n] += comb(n, j)
 

A = list(map(int, readline().split()))
 

ans = 1
table = [-1]*Jm
[MASK]

    # ... 

    Jm = ctr
    L = len(B)
    JJ = (1<<L)-1
 

    # ... 

            for r in R:
                cnt &= G[r][idx]
            #print('c', cnt)
            res += calc[popcount64(cnt)]
        #print(U, (-1 if len(R)&1 else 1)*res)
        ans += (-1 if len(R)&1 else 1)*res
    print(ans)