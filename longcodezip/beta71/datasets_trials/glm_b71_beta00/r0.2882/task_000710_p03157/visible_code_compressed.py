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

# ... 









 
    def grouper(self):
        roots = [(x, self.find(x_par)) for x, x_par in self.parent.items()]
        root = operator.itemgetter(1)
        for _, group in itertools.groupby(sorted(roots, key=root), root):
            yield [x for x, _ in group]
 

    # ... 


[MASK]

    # ... 