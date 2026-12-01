    for zu in range(n):
        fl = True
        for i in range(n):
            for j in range(n):
                if g[i][(j+zu) % n] != g[j][(i+zu) % n]:
                    fl = False
                    break
            if not fl:
                break
        if fl:
            ans += n
