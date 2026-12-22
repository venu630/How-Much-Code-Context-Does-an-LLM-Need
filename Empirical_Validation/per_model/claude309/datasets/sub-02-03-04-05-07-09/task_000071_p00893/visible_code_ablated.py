from string import digits
import sys
    M = 32768

    cur = 0

        p, q, v = m
        res = [[0]*p for i in range(q)]
                res[i][j] = v[j][i]
           

        p0, q0, v0 = m
        pa, qa, va = a
        pb, qb, vb = b
        assert pa == pb == 1
        va0 = va[0]; vb0 = vb[0]
        res = [[0]*qb for i in range(qa)]
            ei = va0[i]
                ej = vb0[j]
                res[i][j] = v0[ei-1][ej-1]
           

        p0, q0, v0 = m0
        res = [[0]*q0 for i in range(p0)]
                res[i][j] = (-v0[i][j]) % M
           

        p, q, v = m
        res = [[0]*q for i in range(p)]
                res[i][j] = k * v[i][j] % M
           

        p0, q0, v0 = m0
        p1, q1, v1 = m1
            k0 = v0[0][0]
                k1 = v1[0][0]
                   
              
            k1 = v1[0][0]
              

        assert q0 == p1
        res = [[0]*q1 for i in range(p0)]
                res[i][j] = sum(v0[i][k] * v1[k][j] for k in range(q0)) % M
           

        p0, q0, v0 = m0
        p1, q1, v1 = m1
        assert p0 == p1 and q0 == q1
        res = [[0]*q0 for i in range(p0)]
                res[i][j] = (v0[i][j] + v1[i][j]) % M
           

        p0, q0, v0 = m0
        p1, q1, v1 = m1
        assert p0 == p1 and q0 == q1
        res = [[0]*q0 for i in range(p0)]
                res[i][j] = (v0[i][j] - v1[i][j]) % M
           

        nonlocal cur
        cur += 1 
        R = []
        r = 0
        [MASK]
        cur += 1 
        res = [[0]*c for i in range(r)]
                    res[r0+i][c0+j] = v[i][j]
           

        nonlocal cur
        v = 0
            v = (10*v + int(S[cur])) % M
            cur += 1 
           

        nonlocal cur
        s = 0
            s ^= 1
            cur += 1 
        c = S[cur]
            cur += 1 
            r = expr()
            cur += 1 
            r = matrix()
            r = number()
            r = mp[c]
            cur += 1 

                t = 0
                    t ^= 1
                    cur += 1 
                    r = transpose(r)
                cur += 1 
                a = expr()
                cur += 1 
                b = expr()
                cur += 1 
                r = submatrix(r, a, b)
             

        nonlocal cur
        r = factor()
            cur += 1 
            r1 = factor()
            r = mul(r, r1)
         

        nonlocal cur
        r = term()
            op = S[cur]
            cur += 1 
            r1 = term()

                r = add(r, r1)
                r = sub(r, r1)
         
     

    N = int(readline())
         
    mp = {}
        v, s = readline().strip().split("=")
        mp[v] = res = parse(s, mp)
        p, q, v = res
            write(" ".join(map(str, cs)))
            write("\n")
    write("-"*5)
    write("\n")
     
    ...