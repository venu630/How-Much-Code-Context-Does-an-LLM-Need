# -*- coding: utf-8 -*-

import sys



def input(): return sys.stdin.readline().strip()

# ... 





def INT(): return int(input())


def MAP(): return map(int, input().split())


def LIST(N=None): return list(MAP()) if N is None else [INT() for i in range(N)]

# ... 




def NO(): print('NO')
sys.setrecursionlimit(10 ** 9)
INF = 10 ** 18
MOD = 10 ** 9 + 7
EPS = 10 ** -8


 
def bisearch_max(mn, mx, func):

    # ... 

# 2次方程式の解の公式


def dim2formula(a, b, c):
    from math import sqrt

    try:
        return (-b+sqrt(pow(b, 2)-4*a*c))/(2*a), (-b-sqrt(pow(b, 2)-4*a*c))/(2*a)
    # 解なしはNoneを返却
    except ValueError:
        return (None, None)

# 3次→2次への微分

# ... 


def calc2(x):
    return a*x**3 + b*x**2 + c*x + d

# /のグラフ用


def check1(x):
    res = calc2(x)
    return res < 0

# \のグラフ用


def check2(x):

    res = calc2(x)
    return res > 0
 

for _ in range(INT()):
    a, b, c, d = MAP()
    ans = [0] * 2
 

    # ... 

    else:
        ans1, ans2 = min(ans1, ans2), max(ans1, ans2)
        # /\/のグラフ
        if a > 0:
            res1 = bisearch_max(-INF, ans1, check1)
            res2 = bisearch_max(ans1, ans2, check2)
            res3 = bisearch_max(ans2, INF, check1)
        # \/\のグラフ
        else:
            res1 = bisearch_max(-INF, ans1, check2)
            res2 = bisearch_max(ans1, ans2, check1)
            res3 = bisearch_max(ans2, INF, check2)
 

        # 3つの解候補
        [MASK]

    # ... 