        for i in range(l):
            p1,t1 = la[i]
            for j in range(l):
                if i == j:
                    continue
                p2,t2 = la[j]
                if wd[p1][p2] <= t2-t1:
                    e2[i].add(j+l)
            e2[l*2].add(i)
            e2[i+l].add(l*2+1)
