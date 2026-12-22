        while leaves:
            r = aa[0]
            # print('aa', aa)
            if r in leaves:
                gci = leaves[r]
                # print('gci', r, gci, aa)
                while True:
                    a = aa[gci]
                    if not fixed[a] or a < r:
                        put(gci, r, where)
                        fixed[r] = True
                        break
                    gci = ps[gci - 1]
                del leaves[r]
            else:
                mi = max(where[i] for i in leaves if not fixed[i])
                put(mi, r, where)
