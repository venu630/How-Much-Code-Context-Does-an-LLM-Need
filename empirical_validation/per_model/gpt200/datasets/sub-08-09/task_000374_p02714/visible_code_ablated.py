import sys
sys.setrecursionlimit(  )
read = sys.stdin.readline
ra = range
enu = enumerate


def read_ints():
    return list(map(int, read().split()))


def read_a_int():
    return int(read())


def read_tuple(H):
    '''
    H is number of rows
    '''
      
    for _ in range(H):
        ret.append(tuple(map(int, read().split())))
    return ret


def read_col(H, n_cols):
    '''
    H is number of rows
    n_cols is number of cols
    A列、B列が与えられるようなとき
    '''
          
    for _ in range(H):
           read()
        for col in range(n_cols):
            ret[col].append(tmp[col])
    return ret


def read_matrix(H):
    '''
    H is number of rows
    '''
      
    for _ in range(H):
        ret.append(list(map(int, read().split())))
    return ret


def read_map(H):
    '''
    H is number of rows
    文字列で与えられた盤面を読み取る用
    '''
    return [read()[:-1] for _ in range(H)]


def read_map_as_int(H):
    '''
    #→1,.→0として読み込む
    '''
      
    for _ in range(H):
        ret.append([1 if    else 0 for s in read()[:]])
    return ret


MOD = 10**9 + 7
INF = 2**31  
from collections import defaultdict, Counter, deque
from operator import itemgetter
from itertools import product, permutations, combinations
from bisect import bisect_left, bisect_right  
from math import gcd


def lcm(a, b):
       
    return a * b // g


N = read_a_int()
S = read()[:-1]


n_r = S.count('R')
n_g = S.count('G')
n_b = S.count('B')
tmp = {'R': n_r,
       'G': n_g,
       'B': n_b}
total = 0
for s in S:
      
    if s == 'R':
            
    elif s == 'G':
            
    if s == 'B':
            
      


rem = 0
[MASK]

print(total - rem)
