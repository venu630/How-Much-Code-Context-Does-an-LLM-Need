
import sys

 sys.stdin.readline()
       
           
               
   
 input()
  input()
           
print('Yes')
print('No')
print('YES')
print('NO')
sys.setrecursionlimit(10 ** 9)
INF = 10 ** 18
MOD = 10 ** 9 + 7
EPS = 10 ** -8

    """ 条件を満たす最大値を見つける二分探索(小数用) """

    ok = mn
    ng = mx
    while abs(ok-ng) > 10**-12:
        mid = (ok+ng) / 2
        if func(mid):
            ok = mid
        else:
            ng = mid
     

    from math import sqrt

    try:
            
    except ValueError:
          

    a *= 3
    b *= 2
       

           

    res = calc2(x)
       

    res = calc2(x)
       

for _ in range(INT()):
    a, b, c, d = MAP()
    ans = [0] * 2

    a2, b2, c2 = calc1(a, b, c, d)
    ans1, ans2 = dim2formula(a2, b2, c2)

    if ans1 is None:
        if a > 0:
            x = bisearch_max(-INF, INF, check1)
        else:
            x = bisearch_max(-INF, INF, check2)
        if abs(x) < EPS:
            pass
        elif x > 0:
            ans[0] += 1
        elif x < 0:
            ans[1] += 1
    else:
        ans1, ans2 = min(ans1, ans2), max(ans1, ans2)
        if a > 0:
            res1 = bisearch_max(-INF, ans1, check1)
            res2 = bisearch_max(ans1, ans2, check2)
            res3 = bisearch_max(ans2, INF, check1)
        else:
            res1 = bisearch_max(-INF, ans1, check2)
            res2 = bisearch_max(ans1, ans2, check1)
            res3 = bisearch_max(ans2, INF, check2)

        [MASK]
    print(*ans)