        if 0<=h+dh<n and 0<=w+dw<n:
            p1 = uf.find(p)
            p2 = uf.find(toP(h+dh,w+dw))
            if not visited[toP(h+dh, w+dw)]:
                x = dists[p2] + 1
            a = min(x, a)
            if p1 != p2:
                if dists[p1] <= dists[p2]:
                    dists[p2] = dists[p1]
                else:
                    dists[p1] = dists[p2]
                uf.union(p1,p2)
