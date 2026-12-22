        if len(vx) == 2:
            s = [0]*2
            for i in vx:
                fi = f[i]
                if fi >= 3:
                    s[0] += 1
                    s[1] += 1
                else:
                    s[fi-1] += 1
                if s[d[x]] > 1:
                    return 1
