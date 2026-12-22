import sys

    assert 0 <= i < 0x100000000
    i = i - ((i >> 1) & 0x55555555)
    i = (i & 0x33333333) + ((i >> 2) & 0x33333333)
                 


    frac = [1]*limit
        frac[i] = i * frac[i-1]%MOD
    fraci = [None]*limit
    fraci[-1] = pow(frac[-1], MOD -2, MOD)
        fraci[i] = fraci[i+1] * (limit + i + 1) % MOD
      
         
     


    x = (x&fila1) + ((x&filb1)>>1)
    x = (x&fila2) + ((x&filb2)>>2)
    x = (x&fila3) + ((x&filb3)>>4)
    x = (x&fila4) + ((x&filb4)>>8)
    x = (x&fila5) + ((x&filb5)>>16)
    x = (x&fila6) + ((x&filb6)>>32)
     



      readline()
        calc[n] += comb(n, j)

   readline()

[MASK]


    print(ans)
    ans = 0
    B = []
                    
                    
            res = 0
            cnt = -1
            ctr = 0
                    ctr += 1
                    cnt += 1
                        res |= (1<<cnt)
            B.append(res)
    
    Jm = ctr
    L = len(B)
    JJ = (1<<L)-1

    G = [[0]*L for _ in range(Jm)]
            res = 0
                    res |= 1<<jdx
            G[i][idx] = res
    
    
    ans = 0
        ans += comb(L, k)
        R = []
        res = 0
                R.append(i)
            cnt = JJ
                cnt &= G[r][idx]
            res += calc[popcount64(cnt)]
        ans += (-1 if len(R)&1 else 1)*res
    print(ans)