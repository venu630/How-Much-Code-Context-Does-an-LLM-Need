import sys
sys.setrecursionlimit(1 << 25)


    return list(map(int, read().split()))


    return int(read())


    '''
    H is number of rows
    '''
    ret = []
        ret.append(tuple(map(int, read().split())))
    return ret


    '''
    H is number of rows
    n_cols is number of cols
    A列、B列が与えられるようなとき
    '''
    ret = [[] for _ in range(n_cols)]
        tmp = list(map(int, read().split()))
            ret[col].append(tmp[col])
    return ret


    '''
    H is number of rows
    '''
    ret = []
        ret.append(list(map(int, read().split())))
    return ret


    '''
    H is number of rows
    文字列で与えられた盤面を読み取る用
    '''
    return [read()[:-1] for _ in range(H)]


    '''
    #→1,.→0として読み込む
    '''
    ret = []
        ret.append([1 if s == '#' else 0 for s in read()[:-1]])
    return ret



from collections import defaultdict, Counter, deque
from operator import itemgetter
from itertools import product, permutations, combinations
from bisect import bisect_left, bisect_right  
from math import gcd


    g = gcd(a, b)
    return a * b // g


  read()


    tmp[s] -= 1
        n_diff = tmp['G'] * tmp['B']
        n_diff = tmp['R'] * tmp['B']
        n_diff = tmp['G'] * tmp['R']
    total += n_diff


[MASK]

print(total - rem)
