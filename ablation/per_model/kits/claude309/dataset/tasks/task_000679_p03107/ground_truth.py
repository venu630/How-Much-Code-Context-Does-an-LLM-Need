        if i > 0:
            #print(S, i, i-1)
            if S[i] != S[i-1]:
                a += 2
                S = str_del(S, i-1, i)
                i = 0
                sz = len(S)
            else:
                i += 1
        else:
            i += 1
