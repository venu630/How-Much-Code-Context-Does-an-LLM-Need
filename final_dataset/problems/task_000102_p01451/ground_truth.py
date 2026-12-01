            while len(q):
                k, u = heapq.heappop(q)
                if v[u]:
                    continue
                v[u] = True
                if u == t:
                    return d[u]

                for uv in rg:
                    if v[uv]:
                        continue
                    if kosa(a[u],a[uv], b1,b2):
                        continue
                    ud = distance_p(a[u],a[uv])
                    vd = k + ud
                    if d[uv] > vd:
                        d[uv] = vd
                        heapq.heappush(q, (vd, uv))
