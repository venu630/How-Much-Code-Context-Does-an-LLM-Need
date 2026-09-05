        for revd in range(len(len_c_ret[-1][2])):

            zmul = 1
            for i in range(len(len_c_ret)):
                if revd < len(len_c_ret[i][2]):
                    zmul *= ( pow(2,len_c_ret[i][1],mod) - len_c_ret[i][2][revd] )
                else:
                    zmul *= pow(2,len_c_ret[i][1],mod)
                zmul %= mod

            nsum = 0
            for i in range(len(len_c_ret)):
                if revd < len(len_c_ret[i][2]):
                    nsum += zmul * inverse(pow(2,len_c_ret[i][1],mod)-len_c_ret[i][2][revd])*len_c_ret[i][2][revd]
                    nsum %= mod
            len_c_ret[-1][2][revd] = nsum * 2 % mod
