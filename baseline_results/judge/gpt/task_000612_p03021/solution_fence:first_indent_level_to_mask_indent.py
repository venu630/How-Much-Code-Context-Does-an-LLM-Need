import sys

sys.setrecursionlimit(10000)


def first_dfs(v, p, stones, dists, costs):
    stone = s[v]
    dist = 0
    cost = 0
    children_dists = []
    for u in links[v]:
        if u == p:
            continue
        us, ud, uc = first_dfs(u, v, stones, dists, costs)
        stone += us
        dist += us + ud
        cost += uc
        children_dists.append((us + ud, uc))
    # print(v, p, stone, dist, cost, children_dists)
    if len(children_dists) > 1:
        md, mc = max(children_dists)
        cost = dist // 2
        mdf = md - mc * 2
        if cost - mc < mdf:
            cost = dist - md + mc
        # print(v, p, md, hd, dist, cost)
    stones[v] = stone
    dists[v] = dist
    costs[v] = cost
    return stone, dist, cost


def second_dfs(v, p, pd, pc):
    children_dists = []
    dist = 0

    for u in links[v]:
        if u == p:
            dist += pd
            children_dists.append((pd, pc))
            continue
        ud = stones[u] + dists[u]
        uc = costs[u]
        dist += ud
        children_dists.append((ud, uc))
    # print(v, p, pd, pc, dist, children_dists)

    if len(children_dists) == 1:
        u = next(iter(links[v]))
        second_dfs(u, v, s[v], 0)
        return

    children_dists.sort(reverse=True)
    md1, mc1 = children_dists[0]
    md2, mc2 = children_dists[1]

    hd, m = divmod(dist, 2)
    mdf = md1 - mc1 * 2
    # print(' ', hd, m, md1, mc1, mdf)
    if m == 0 and hd - mc1 >= mdf:
        print(hd)
        exit()

    for u in links[v]:
        if u == p:
            continue
        us = stones[u]
        ud = dists[u]
        uc = costs[u]
        if u == links[v].__iter__().__next__():
            continue
        nd = dist - ud + pd
        nm = len(children_dists) - 1
        if p != -1:
            nm += 1
        if nm == 1:
            second_dfs(u, v, s[v] + (dist - ud), 0)
            continue
        tmp = children_dists[:]
        tmp.remove((ud, uc))
        tmp.append((pd, pc))
        tmp.sort(reverse=True)
        md1, mc1 = tmp[0]
        hd, m = divmod(nd, 2)
        mdf = md1 - mc1 * 2
        if m == 0 and hd - mc1 >= mdf:
            print(hd)
            exit()
        second_dfs(u, v, s[v] + (dist - ud), 0)


n = int(input())
s = list(map(int, input()))
all_stones = sum(s)
if all_stones == 1:
    print(0)
    exit()
links = [set() for _ in [0] * n]
for line in sys.stdin:
    a, b = map(int, line.split())
    a -= 1
    b -= 1
    links[a].add(b)
    links[b].add(a)
# print(links)
stones = [0] * n  # 1を根とした木の、頂点vの部分木以下（自身含む）にある石の数
dists = [0] * n  # 頂点vの部分木以下にある石 x それぞれのvとの距離 の和
costs = [0] * n  # 頂点v以下同士の石で、最大限頂点vに近づけておくためにできる操作の数
first_dfs(0, -1, stones, dists, costs)
# print(stones)
# print(dists)
# print(costs)
second_dfs(0, -1, 0, 0)
print(-1)
