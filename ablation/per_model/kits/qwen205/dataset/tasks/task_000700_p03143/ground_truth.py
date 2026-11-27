    if ap == bp:
        return True
    else:

        if rank[ap] > rank[bp]:
            p[bp] = ap
            h[ap] += h[bp]
            w[ap] += w[bp]
        elif rank[ap] < rank[bp]:
            p[ap] = bp
            h[bp] += h[ap]
            w[bp] += w[ap]
        else:
            p[bp] = ap
            rank[ap] += 1
            h[ap] += h[bp]
            w[ap] += w[bp]

        return False
