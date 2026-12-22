    for i in range(1, n + 1):
        if i == s or i == t:
            continue
        print("?", s, i, flush=True)
        a = II()
        dist[(s, i)], dist[(i, s)] = a, a
        print("?", t, i, flush=True)
        b = II()
        dist[(t, i)], dist[(i, t)] = b, b
        if a + b == dist[(s, t)]:
            dist[(s, t)] = a + b
            m.append((i, a))
