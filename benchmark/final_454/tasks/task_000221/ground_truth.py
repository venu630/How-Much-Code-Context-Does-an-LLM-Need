        while len(de) > 0 and fl:
            po = []
            for i in de:
                for j in g[i]:
                    if cost[j] < 0:
                        cost[j] = cost[i] + 1
                        po.append(j)
                        if j == opt:
                            fl = False
            de = po
