        for k in sorted(hd.keys(), reverse=True):
            us |= set(hd[k])
            for i in hd[k]:
                for b,c in e[i]:
                    if b not in us:
                        continue
                    if uf.union(i,b):
                        uc += 1
            if uc != len(us):
                ek = k
