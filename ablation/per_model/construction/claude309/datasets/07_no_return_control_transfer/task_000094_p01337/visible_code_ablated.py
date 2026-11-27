# -*- coding: utf-8 -*-

import sys

def input():  sys.stdin.readline()
def list2d(a, b, c):        
def list3d(a, b, c, d):            
def list4d(a, b, c, d, e):                
def ceil(x, y=1):    
def INT():  input()
def MAP():   input()
def LIST(N=None):            
def Yes(): print('Yes')
def No(): print('No')
def YES(): print('YES')
def NO(): print('NO')
sys.setrecursionlimit(10 ** 9)
INF = 10 ** 18
MOD = 10 ** 9 + 7
EPS = 10 ** -8

def bisearch_max(mn, mx, func):
    """ 条件を満たす最大値を見つける二分探索(小数用) """

    ok = mn
    ng = mx
    while abs(ok-ng) > 10**-12:
        mid = (ok+ng) / 2
        if func(mid):
            # 上を探しに行く
            ok = mid
        else:
            # 下を探しに行く
            ng = mid
     

# 2次方程式の解の公式
def dim2formula(a, b, c):
    from math import sqrt

    try:
            
    # 解なしはNoneを返却
    except ValueError:
          

# 3次→2次への微分
def calc1(a, b, c, d):
    a *= 3
    b *= 2
       

# ax^3+bx^2+cx+dを解く
def calc2(x):
           

# /のグラフ用
def check1(x):
    res = calc2(x)
       

# \のグラフ用
def check2(x):
    res = calc2(x)
       

for _ in range(INT()):
    a, b, c, d = MAP()
    ans = [0] * 2

    a2, b2, c2 = calc1(a, b, c, d)
    ans1, ans2 = dim2formula(a2, b2, c2)

    # 微分して解いた結果が解なしなら、元の式は極値なしで解は1つ
    if ans1 is None:
        if a > 0:
            # /のグラフ
            x = bisearch_max(-INF, INF, check1)
        else:
            # \のグラフ
            x = bisearch_max(-INF, INF, check2)
        # x = 0 ならカウントしない
        if abs(x) < EPS:
            pass
        elif x > 0:
            ans[0] += 1
        elif x < 0:
            ans[1] += 1
    # それ以外なら解は重解も含めると解は3つ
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
    print(*ans)