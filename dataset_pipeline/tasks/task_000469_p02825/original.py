import sys
import numpy as np
import random
import copy
import datetime

sys.setrecursionlimit(10 ** 7)


def isValid(N, grids, q=None):
    q0 = cntQuality(N, grids, 0, 0) if q == None else q

    for i in range(N):
        q = cntQuality(N, grids, i, 0)
        if q0 != q:
            return False

    for i in range(N):
        q = cntQuality(N, grids, i, 1)
        if q0 != q:
            return False
    return True


def hasOver(N, grids, q0):
    for i in range(N):
        q = cntQuality(N, grids, i, 0)
        if q > q0:
            return True

    for i in range(N):
        q = cntQuality(N, grids, i, 1)
        if q > q0:
            return True
    return False


def cntQuality(N, grids, num, axis):
    q = 0

    if axis == 0:
        g = grids[num, :]
    else:
        g = grids[:, num]

    last = -1

    for i in range(N):
        d = g[i]
        if last != d and d != 0:
            q += 1
            last = d

    return q


def dfs(N, grids, pos, num, q):
    x = pos // N
    y = pos % N

    if hasOver(N, grids, q):
        return False

    # end grids
    if x == N-1 and y == N-1:
        # valid
        if isValid(N, grids, q):
            return grids
        else:
            return False

    # not yet
    # can arrange domino
    # vertical
    pos += 1
    if y < N-1 and grids[x][y] == 0 and grids[x][y+1] == 0:
        v_num = num + 1
        #v_grids = copy.copy(grids)
        grids[x][y] = v_num
        grids[x][y+1] = v_num
        g = dfs(N, grids, pos, v_num, q)
        if g is not False:
            return g
        grids[x][y] = 0
        grids[x][y+1] = 0
    # horizontal
    if x < N-1 and grids[x][y] == 0 and grids[x+1][y] == 0:
        h_num = num + 1
        #h_grids = copy.copy(grids)
        grids[x][y] = h_num
        grids[x+1][y] = h_num
        g = dfs(N, grids, pos, h_num, q)
        if g is not False:
            return g
        grids[x][y] = 0
        grids[x+1][y] = 0
    # dont arrange domino
    g = dfs(N, grids, pos, num, q)
    if g is not False:
        return g

    return False

exit()

start = datetime.datetime.now()
print("start", start)


N = 7
q = 3
grids = np.zeros((N, N))
g = dfs(N, grids, 0, 0, q)

end = datetime.datetime.now()
print("end", end)


print(g)
