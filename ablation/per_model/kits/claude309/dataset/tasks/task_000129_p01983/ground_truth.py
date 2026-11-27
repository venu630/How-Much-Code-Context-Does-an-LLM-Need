            for b in range(10):
                for c in range(10):
                    for d in range(10):
                        s0 = [s[i] for i in range(n)]
                        for i in range(n):
                            if s0[i] == "a":
                                s0[i] = a
                            elif s0[i] == "b":
                                s0[i] = b
                            elif s0[i] == "c":
                                s0[i] = c
                            elif s0[i] == "d":
                                s0[i] = d
                        p0 = parse_hash(s0,0)[0]
                        if p == p0:
                            ans += 1
