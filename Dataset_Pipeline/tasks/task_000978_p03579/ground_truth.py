    while update:
        update = False

        adding = set()
        for i in range(1, N+1):
            adding |= f([i])
        for a, b in adding:
            if b not in g[a]:
                g[a].add(b)
                g[b].add(a)
                update = True
                ans += 1
