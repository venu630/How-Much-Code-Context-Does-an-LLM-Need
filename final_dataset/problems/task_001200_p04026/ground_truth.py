    for i in range(26):
        tgt = chr(ord("a") + i)
        prev = -2
        for j, c in enumerate(s):
            if c == tgt:
                if j - prev < 2:
                    print(prev + 1, j + 1)
                    return
                else:
                    prev = j
