                if k & (1<<i):
                    ti,th = ff(k-(1<<i))
                    th += p[i]
                    if th > hm:
                        th = hm
                    tj = dl
                    for j in range(ti,dl):
                        if dms[j] >= th:
                            tj = j
                            break
                        th -= dms[j]
                    t = (tj,th)
                    if r < t:
                        r = t
