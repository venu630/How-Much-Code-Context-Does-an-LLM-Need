import sys
import math
import collections
import itertools
import array
import inspect

# Set max recursion limit
sys.setrecursionlimit(1000000)


# Debug output
def chkprint(*args):
    names = {
        id(v): k
        for k, v in inspect.currentframe().f_back.f_locals.items()
    }
    print(', '.join(
        names.get(id(arg), '???') + ' = ' + repr(arg) for arg in args))


# Binary converter
def to_bin(x):
    return bin(x)[2:]


def li_input():
    return [int(_) for _ in input().split()]


def gcd(n, m):
    if n % m == 0:
        return m
    else:
        return gcd(m, n % m)


def gcd_list(L):
    v = L[0]

    for i in range(1, len(L)):
        v = gcd(v, L[i])

    return v


def lcm(n, m):
    return (n * m) // gcd(n, m)


def lcm_list(L):
    v = L[0]

    for i in range(1, len(L)):
        v = lcm(v, L[i])

    return v


# Width First Search (+ Distance)
def wfs_d(D, N, K):
    """
    D: 隣接行列(距離付き)
    N: ノード数
    K: 始点ノード
    """

    dfk = [-1] * (N + 1)
    dfk[K] = 0

    cps = [(K, 0)]
    r = [False] * (N + 1)
    r[K] = True
    while len(cps) != 0:
        n_cps = []
        for cp, cd in cps:
            for i, dfcp in enumerate(D[cp]):
                if dfcp != -1 and not r[i]:
                    dfk[i] = cd + dfcp
                    n_cps.append((i, cd + dfcp))
                    r[i] = True

        cps = n_cps[:]

    return dfk


# Depth First Search (+Distance)
def dfs_d(v, pre, dist):
    """
    v:  現在のノード
    pre: １つ前のノード
    dist: 現在の距離

    以下は別途用意する
    D: 隣接リスト(行列ではない)
    D_dfs_d: dfs_d関数で用いる，始点ノードから見た距離リスト
    """

    global D
    global D_dfs_d

    D_dfs_d[v] = dist

    for next_v, d in D[v]:
        if next_v != pre:
            dfs_d(next_v, v, dist + d)

    return


def sigma(N):
    ans = 0
    for i in range(1, N + 1):
        ans += i
    return ans


def comb(n, r):
    if n - r < r: r = n - r
    if r == 0: return 1
    if r == 1: return n

    numerator = [n - r + k + 1 for k in range(r)]
    denominator = [k + 1 for k in range(r)]

    for p in range(2, r + 1):
        pivot = denominator[p - 1]
        if pivot > 1:
            offset = (n - r) % p
            for k in range(p - 1, r, p):
                numerator[k - offset] /= pivot
                denominator[k] /= pivot

    result = 1
    for k in range(r):
        if numerator[k] > 1:
            result *= int(numerator[k])

    return result


# --------------------------------------------

dp = None

H, W = None, None

def dfs(y, x, dy, dx, l, RR):
    # print(x, y, dx, dy, l)

    if x == dx and y == dy:
        RR[y][x] = False
        return l

    a1, a2, a3, a4 = -1, -1, -1, -1

    store_l = l[:]
    store_R = RR[:]


    if 0 <= x + 1 < W and store_R[y][x+1]:
        store_l.append([y, x + 1])
        store_R[y][x] = False
        a1 = dfs(y, x + 1, dy, dx, store_l, store_R)
    

    store_l = l[:]
    store_R = RR[:]

    if 0<= y + 1 < H and store_R[y + 1][x]:
        store_l.append([y + 1, x])
        store_R[y][x] = False
        a2 = dfs(y + 1, x, dy, dx, store_l, store_R)
    

    store_l = l[:]
    store_R = RR[:]

    if 0 <= x -1 < W and store_R[y][x-1]:
        store_l.append([y, x - 1])
        store_R[y][x] = False
        a3 = dfs(y, x - 1, dy, dx, store_l, store_R)
    

    store_R = RR[:]
    store_l = l[:]

    if 0<=y - 1 < H and store_R[y - 1][x]:
        store_l.append([y - 1, x])
        store_R[y][x] = False
        a4 = dfs(y - 1, x, dy, dx, store_l, store_R)

        
    if a1 == a2 == a3 == a4 == -1:
        return - 1
    else:
        if a1 != -1:
            return a1

        if a2 != -1:
            return a2

        if a3 != -1:
            return a3

        if a4 != -1:
            return a4

def main():
    global H
    global W

    H, W = li_input()
    A = [li_input() for _ in range(H)]
    R = [[True] * W for _ in range(H)]

    ansL = []

    odd_pairs = []
    tmp_odd_pairs = []

    for i in range(H):
        for j in range(W):
            # 偶数ならスキップ
            if A[i][j] % 2 == 0:
                continue
            
            tmp_odd_pairs.append((i, j))

            if len(tmp_odd_pairs) == 2:
                odd_pairs.append(tmp_odd_pairs)
                tmp_odd_pairs = []
    
    for odd_pair in odd_pairs:
        odd1, odd2 = odd_pair

        RR = [r[:] for r in R]

        retval = dfs(odd1[0], odd1[1], odd2[0], odd2[1], [[odd1[0], odd1[1]]], RR)

        if retval == -1:
            continue
        
        ansL.append("/")
        ansL.extend(retval)

        for cell in retval:
            R[cell[0]][cell[1]] = False

    ans = 0
    ansL2 = []
    i = 0
    while i < len(ansL):
        if i == len(ansL) - 1 or ansL[i] == "/" or ansL[i+1] == "/":
            i += 1
            continue

        ans += 1
        ansL2.append([ansL[i][0]+1, ansL[i][1]+1, ansL[i + 1][0]+1, ansL[i + 1][1]+1])
        i += 1

    print(ans)
    for l in ansL2:
        print(" ".join(list(map(str, l))))
                

main()
