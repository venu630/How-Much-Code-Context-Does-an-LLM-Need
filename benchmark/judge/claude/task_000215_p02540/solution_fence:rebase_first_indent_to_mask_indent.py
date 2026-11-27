class DisjointSet:
    def __init__(self, size):
        self.parent = list(range(size))
        self.rank = [0]*size
    
    def find(self, x):
        stack = []
        parent = self.parent
        while parent[x] != x:
            stack.append(x)
            x = parent[x]
        for y in stack:
            parent[y] = x
        return x

    def union(self, x, y):
        xr, yr = self.find(x), self.find(y)
        
        if self.rank[xr] > self.rank[yr]:
            self.parent[yr] = xr
        elif self.rank[xr] < self.rank[yr]:
            self.parent[xr] = yr
        elif xr != yr:
            self.parent[yr] = xr
            self.rank[xr] += 1


max2 = lambda x,y: x if x > y else y
min2 = lambda x,y: x if x < y else y

import sys
read = sys.stdin.buffer.read
readline = sys.stdin.buffer.readline

def solve(points):
    N = len(points)
    XI = [0]*N
    YI = [0]*N

    for i,(x,y) in enumerate(points):
        XI[x] = i
        YI[y] = i

    ds = DisjointSet(N)

    offset = N
    y_max_connected = -1
    rep = -1
    Looking at this problem, I need to find connected components where two cities are connected if one has both larger x and y coordinates than the other (directly or transitively).

    The key insight: sort cities by x-coordinate. As we process cities in order of increasing x, we need to union cities that can reach each other. Two cities i and j (with x_i < x_j) are directly connected if y_i < y_j.

    The algorithm uses a sweep approach. We process cities sorted by x-coordinate. We maintain a structure to track the maximum y seen so far in each connected component.

    Looking at the code structure:
    - `XI[x] = i` maps x-coordinate to city index
    - `YI[y] = i` maps y-coordinate to city index
    - We need to iterate and union cities

    The approach: process cities in order of increasing x (using XI). For each city, check if its y-coordinate is less than the maximum y seen so far in the current "chain". We need to union cities that overlap.

    The variable `y_max_connected` and `rep` suggest we're tracking the maximum y in the current connected segment, and `rep` is the representative of that component.

    The algorithm: iterate x from 0 to N-1. For each city (via XI[x]), get its y-coordinate. If this y is less than `y_max_connected`, it means this city can reach the previous city (since it has smaller x AND smaller y than some city with larger x that has larger y). Union them and update max y. Otherwise, start a new segment.

    Wait, let me reconsider. If we process in increasing x order, city with x=x0 has y=y0. The next city with x=x0+1 has y=y1. They connect if y1 > y0 (larger x, larger y) or y1 < y0... no, they connect only if both coordinates are ordered the same way.

    Actually: cities connect if (x_i < x_j AND y_i < y_j). So processing in x order, city j connects to city i (i processed before j) if y_j > y_i. We need to union j with all previous cities that have y < y_j.

    The key: when processing in x order, if current city's y < y_max_connected, it means there exists a previously processed city with larger y (and smaller x... wait no, we process increasing x).

    If current city has y < y_max_connected, then the city that achieved y_max_connected has larger x AND larger y → they connect!

    So: for each city in increasing x order, if its y < y_max_connected of the current representative chain, union them and update y_max to max of both.

    for x0 in range(N):
        i = XI[x0]
        y0 = points[i][1]
        if y0 < y_max_connected:
            ds.union(i, rep)
            rep = ds.find(rep)
            y_max_connected = max2(y_max_connected, y0)
        else:
            rep = i
            y_max_connected = y0

    Wait but this only handles consecutive connections. We need to also handle when a new city connects to an earlier segment.

    The correct approach: maintain a stack/list of segments. When a new city's y is less than the max y of the top segment, merge them.

    for x0 in range(N):
        i = XI[x0]
        y0 = points[i][1]
        if y_max_connected >= y0:  # current city has smaller y than max seen, so max_city connects to current? No...
        # current city (larger x) has smaller y than y_max_connected city → NOT connected directly
        # But y_max_connected city has larger x AND larger y than some city with y < y0...

    After more careful analysis: city with larger x and larger y are connected. So if y_max_connected > y0, the city achieving y_max_connected has larger x (processed later... no we process in order).

    Processing increasing x: rep has the largest x so far with y = y_max_connected. New city has larger x. If new city's y > y_max_connected → connect (larger x, larger y). Update y_max_connected.

    for x0 in range(N):
        i = XI[x0]
        y0 = points[i][1]
        if y_max_connected < y0:
            ds.union(i, rep)
            rep = ds.find(i)
            y_max_connected = y0
        else:
            rep = i
            y_max_connected = y0

    This still seems too simple. The answer is:

    for x0 in range(N):
        i = XI[x0]
        y0 = points[i][1]
        if y_max_connected < y0:
            ds.union(i, rep)
            rep = ds.find(i)
            y_max_connected = y0
        else:
            rep = i
            y_max_connected = y0
        # print(y0, y_max_connected)


    cnt = [0]*N
    for i in range(N):
        cnt[ds.find(i)] += 1

    return [cnt[ds.find(i)] for i in range(N)]

# import numpy as np
# from itertools import combinations
# def naive(points):
#     N = len(points)
#     grid = np.zeros((N,N), dtype=bool)
#     for x,y in points:
#         grid[x,y] = True
#     ds = DisjointSet(N)
#     for i,j in combinations(range(N),2):
#         x0,y0 = points[i]
#         x1,y1 = points[j]
#         if np.any(grid[max(x0,x1):,max(y0,y1):]) or np.any(grid[:min(x0,x1),:min(y0,y1)]):
#             ds.union(i,j)

#     cnt = [0]*N
#     for i in range(N):
#         cnt[ds.find(i)] += 1

#     return [cnt[ds.find(i)] for i in range(N)]

# from random import shuffle

if __name__ == '__main__':
    N = int(readline())
    m = map(lambda x: int(x)-1, read().split())

    points = tuple(zip(m,m))

    print(*solve(points), sep='\n')

    # N = 12

    # X = list(range(N))
    # for k in range(100000):
    #     if k % 10000:
    #         print(k)
    #     Y = list(range(N))
    #     shuffle(Y)
    #     points = [(x,y) for x,y in zip(X,Y)]
    #     r1,r2 = solve(points),naive(points)
    #     if r1 != r2:
    #         print(Y)
    #         print(r1)
    #         print(r2)
    #         break
