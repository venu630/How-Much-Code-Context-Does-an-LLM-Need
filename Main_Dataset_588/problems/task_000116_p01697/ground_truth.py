                while len(q):
                    k, u = heapq.heappop(q)
                    if v[u]:
                        continue
                    v[u] = True
                    if u[0] == tt:
                        return k

                    for uv, ud, uh, ur in e[u[0]]:
                        if u[1] + uh > hh:
                            continue
                        vv = (uv, u[1] + uh)
                        if v[vv]:
                            continue
                        vd = k
                        if ur not in ks:
                            vd += ud
                        if d[vv] > vd:
                            d[vv] = vd
                            heapq.heappush(q, (vd, vv))
