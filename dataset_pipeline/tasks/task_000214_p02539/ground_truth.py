            for Z in Zeta:
                A = A.reshape(-1,M+M)
                u = A[:,:M]
                t = A[:,M:]
                t *= Z[None,:]
                t += u
                u <<= 1
                u -= t
                M <<= 1
                A %= MOD
