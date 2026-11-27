    for s, t in zip(S, T):
        if t not in d1:
            d1[t] = s
            d2[s] = t
        if s not in d2:
            d2[s] = t
            d1[t] = s

            #print(t, t, d[s])
        if d1[t] != s or d2[s] != t:
            print("No")
            return
