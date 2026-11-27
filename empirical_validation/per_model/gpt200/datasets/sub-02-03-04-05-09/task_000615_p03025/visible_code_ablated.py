import numpy as np
from collections import defaultdict
from functools import reduce

import numpy as np

  return (a+b)%MOD

  return (a+MOD-b)%MOD

  return (a*b)%MOD

    r = (1,0,a)
    w = (0,1,b)
        q = r[2]//w[2]
        r2 = w
        w2 = [r[0]-q*w[0],r[1]-q*w[1],r[2]-q*w[2]]
        r = r2
        w = w2
    return w[0], w[1]

    x, _  = extgcd(a, MOD)
    return (MOD+x%MOD)%MOD

    return a*mod_inv(b)%MOD

    res = 1
            res = res * a * MOD
        a = a * a % MOD
        b >>= 1
    return res



    fac[0] = fac[1] = 1
    finv[0] = finv[1] = 1
    inv[1] = 1
        fac[i] = fac[i - 1] * i % MOD
        inv[i] = MOD - inv[MOD%i] * (MOD / i) % MOD;
        finv[i] = finv[i - 1] * inv[i] % MOD;

        return 0
        return 0
    return fac[n] * (finv[k] * finv[n - k] % MOD) % MOD;


COMinit()
      input()


        return k_factor_memo[M]
        res = fac[M+1]

        res = mod_div(res, mod_sub(1,c))
        k_factor_memo[M] = res
        return res
    res = mod_mul(fac[M], mod_div(c, mod_sub(1, mod_mul(2,c))))
    c2 = mod_div(c, mod_sub(1, c))
    c2 = pow(c2, M, MOD)
    c2 = mod_sub(c2, 1)
    res = mod_mul(res, c2)
    res = mod_div(res, mod_sub(1,c))
    k_factor_memo[M] = res
    return res


[MASK]
print(res)

    tmp = mod_mul(mod_mul(N, finv[N]), finv[j])
    tmp = mod_mul(tmp, bn)
    tmp = mod_mul(tmp, pow(a, j, MOD))
    tmp = mod_mul(tmp, k_factor(N+j))
    res = mod_add(res, tmp)

print(res)