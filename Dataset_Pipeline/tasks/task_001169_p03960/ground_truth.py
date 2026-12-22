    for h in range(H + 1):
        cum = [0]
        s = 0
        for c1, c2 in zip(s1, s2[h:]):
            s += c1 == c2
            cum.append(s)
        cum1.append(cum)
        cum = [0]
        s = 0
        for c1, c2 in zip(s1[h:], s2):
            s += c1 == c2
            cum.append(s)
        cum2.append(cum)
