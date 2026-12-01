#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""

input:
5 4
0 1
1 2
2 3
3 4

output:
1
2
3
"""

import sys

UNVISITED, VISITED_IN_STACK, POPPED_OUT = 0, 1, 2


def generate_adj_table(_v_info):
    for v_detail in _v_info:
        v_from, v_to = map(int, v_detail)
        init_adj_table[v_from].append(v_to)
        # undirected graph
        init_adj_table[v_to].append(v_from)
    return init_adj_table


def graph_dfs(root):
    global timer

    # init the first node of overall graph iterations(times >= 1)
    stack.append(root)
    color[root] = VISITED_IN_STACK
    pre_v[root] = lowest_v[root] = timer
    # init end

    while stack:
        v = stack[-1]
        found_unvisited = False
        for u in adj_table[v]:
            if color[u] == UNVISITED:
                color[u] = VISITED_IN_STACK
                timer += 1
                pre_v[u] = lowest_v[u] = timer
                parent_v[u] = v
                stack.append(u)
                found_unvisited = True
                break
        if not found_unvisited:
            stack.pop()
            color[v] = POPPED_OUT
            p = parent_v[v]
            if p != float('inf'):
                lowest_v[p] = min(lowest_v[p], lowest_v[v])
            for u in adj_table[v]:
                if u != p and color[u] == POPPED_OUT:
                    lowest_v[v] = min(lowest_v[v], pre_v[u])

    return parent_v


def art_points():
    graph_dfs(dfs_root)
    np = 0

    for v in range(1, vertices):
        parent = parent_v[v]
        # print(pre_v[parent], lowest_v[v])
        if parent is dfs_root:
            np += 1
        elif pre_v[parent] <= lowest_v[v]:
            art_set.add(parent)

    if np > 1:
        art_set.add(dfs_root)

    return art_set


if __name__ == '__main__':
    _input = sys.stdin.readlines()
    # with open('test.txt', 'rt') as _in:
    #     _input = _in.readlines()
    vertices, edges = map(int, _input[0].split())
    v_info = map(lambda x: x.split(), _input[1:])
    init_adj_table = tuple([] for _ in range(vertices))
    adj_table = generate_adj_table(v_info)

    timer = 1
    dfs_root = 0
    stack = []
    pre_v, parent_v, lowest_v = ([float('inf')] * vertices for _ in range(3))

    art_set = set()
    color = [UNVISITED] * vertices

    res = art_points()
    if not res:
        pass
    else:
        # print(*sorted(art_points()), sep='\n')
        print(*sorted(res), sep='\n')
