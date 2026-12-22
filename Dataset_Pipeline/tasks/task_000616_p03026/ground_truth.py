    while True:
        haichi[g] = c.pop()
        if ans == -1:
            ans = 0
        else:
            ans += haichi[g]
        if prev[g] == None:
            break
        else:
            g = prev[g]
