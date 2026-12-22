        if S[i-1] == '0':
            continue
        else:
            c = 0
            while c < i:
                c, (u, chs) = heapq.heappop(comp)
                if c < i:
                    for v in chs:
                        e.append((u, v))

            l = chs[:i]
            v = l.pop()
            e.append((u, v))
            heapq.heappush(comp, (len(l), (v, l)))

            r = chs[i:]
            v = r.pop()
            e.append((u, v))
            heapq.heappush(comp, (len(r), (v, r)))
