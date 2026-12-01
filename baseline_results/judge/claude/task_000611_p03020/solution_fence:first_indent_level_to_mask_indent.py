import sys
from heapq import heappop, heappush


def min_cost_flow(links, s, t, flow, n, n2, INF, REV):
    remain = flow
    ans = 0

    potentials = [0] * n2  # to adjust negative edge for dijkstra
    predecessors_v = [0] * n2
    predecessors_i = [0] * n2

    while remain:
        distances = [INF] * n2
        distances[s] = 0
        q = [(0, s)]  # (cost, v, (p, v_idx_in_p))
        while q:
            d, v = heappop(q)
            if d > distances[v]:
                continue
            for i, (nv, cap, cost, _) in enumerate(links[v]):
                if cap == 0:
                    continue
                adjusted_cost = cost + potentials[v] - potentials[nv]
                nd = d + adjusted_cost
                if nd < distances[nv]:
                    distances[nv] = nd
                    predecessors_v[nv] = v
                    predecessors_i[nv] = i
                    heappush(q, (nd, nv))

        # print(potentials)
        # print(predecessors)
        # print(distances)

        # if distances[t] == INF:
        #     return -1

        # potentials = list(map(sum, zip(potentials, distances)))
        for i in range(n + 1, n2):
            potentials[i] += distances[i]

        # path = [t]
        min_cap = remain
        v = t
        while v != s:
            p = predecessors_v[v]
            i = predecessors_i[v]
            l = links[p][i]
            min_cap = min(min_cap, l[1])
            v = p
            # path.append(p)
        # path.reverse()
        # print(path, min_cap)
        v = t
        while v != s:
            p = predecessors_v[v]
            i = predecessors_i[v]
            l = links[p][i]
            l[1] -= min_cap
            if v != t:
                links[v][l[3]][1] += min_cap
            v = p
        remain -= min_cap
        ans += min_cap * (REV * 2 - potentials[t])
    return ans


n = int(input())
lines = sys.stdin.readlines()
flow = 0
INF = 10 ** 18
REV = 10 ** 9
n2 = 2 * n + 6
t = 2 * n + 1
links = [[] for _ in range(n2)]  # [[tgt_node, capacity, unit_cost, idx_in_tgt], ]
for ri, line in enumerate(lines[:n], start=1):
    rx, ry, rc = map(int, line.split())
    flow += rc
    links[0].append([ri, rc, 0, 0])
    ki = n2 - 4
    kc = REV - (rx + ry)
    links[ri].append([ki, INF, kc, len(links[ki])])
    links[ki].append([ri, 0, -kc, len(links[ri]) - 1])
    ki = n2 - 3
    kc = REV - (-rx + ry)
    links[ri].append([ki, INF, kc, len(links[ki])])
    links[ki].append([ri, 0, -kc, len(links[ri]) - 1])
    ki = n2 - 2
    kc = REV - (rx - ry)
    links[ri].append([ki, INF, kc, len(links[ki])])
    links[ki].append([ri, 0, -kc, len(links[ri]) - 1])
    ki = n2 - 1
    kc = REV - (-rx - ry)
    links[ri].append([ki, INF, kc, len(links[ki])])
    links[ki].append([ri, 0, -kc, len(links[ri]) - 1])

for bi, line in enumerate(lines[n:], start=n + 1):
    bx, by, bc = map(int, line.split())
    links[bi].append([t, bc, 0, 0])
    ki = n2 - 4
    kc = REV - (-bx - by)
    links[ki].append([bi, INF, kc, len(links[bi])])
    links[bi].append([ki, 0, -kc, len(links[ki]) - 1])
    ki = n2 - 3
    kc = REV - (bx - by)
    links[ki].append([bi, INF, kc, len(links[bi])])
    links[bi].append([ki, 0, -kc, len(links[ki]) - 1])
    ki = n2 - 2
    kc = REV - (-bx + by)
    links[ki].append([bi, INF, kc, len(links[bi])])
    links[bi].append([ki, 0, -kc, len(links[ki]) - 1])
    ki = n2 - 1
    kc = REV - (bx + by)
    links[ki].append([bi, INF, kc, len(links[bi])])
    links[bi].append([ki, 0, -kc, len(links[ki]) - 1])

print(min_cost_flow(links, 0, t, flow, n, n2, INF, REV))
