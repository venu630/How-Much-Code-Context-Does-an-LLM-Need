            if data[0] == 0:
                f, t = data[1], data[2]
                if updated:
                    costs[f] = dijkstra(f, d)
                    updated = False
                if costs[f][t] == float('inf'):
                    print(-1)
                else:
                    print(costs[f][t])
            else:
                f, t, c = data[1], data[2], data[3]
                if t in d[f]:
                    d[f][t] = min(d[f][t], c)
                else:
                    d[f][t] = c
                if f in d[t]:
                    d[t][f] = min(d[t][f], c)
                else:
                    d[t][f] = c
                updated = True
