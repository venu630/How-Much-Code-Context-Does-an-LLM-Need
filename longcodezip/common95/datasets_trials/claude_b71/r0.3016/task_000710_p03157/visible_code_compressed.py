import sys,collections as cl,bisect as bs
sys.setrecursionlimit(100000)
mod = 10**9+7
Max = sys.maxsize


def l(): #intのlist
    return list(map(int,input().split()))


def m(): #複数文字
    return map(int,input().split())

# ... 




def max2(x): #他のときもどうように作成可能
    return max(map(max,x))


def In(x,a): #aがリスト(sorted)
    k = bs.bisect_left(a,x)
    if k != len(a) and a[k] ==  x:
        return True
    else:
        return False
import collections
import itertools
import operator




class UnionFind:

# ... 









    def grouper(self):
        roots = [(x, self.find(x_par)) for x, x_par in self.parent.items()]
        root = operator.itemgetter(1)
        for _, group in itertools.groupby(sorted(roots, key=root), root):
            yield [x for x, _ in group]


h,w = m()
uf = UnionFind(h*w-1)
s = [list(input()) for i in range(h)]


[MASK]
kkk = list(uf.grouper())
ans = 0

for i in range(len(kkk)):
    black = 0
    white = 0
    for j in kkk[i]:
        if s[j//w][j%w] == ".":
            white += 1
        else:
            black += 1
    ans += black*white
print(ans)