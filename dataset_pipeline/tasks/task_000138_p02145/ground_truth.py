    for x in S:
        u = ctoi(x[0])
        v = ctoi(x[-1])
        if u == i:
            u = s
            deg_out += 1
        if v == i:
            v = t
            deg_in += 1

        D.add_edge(u, v, 1)
