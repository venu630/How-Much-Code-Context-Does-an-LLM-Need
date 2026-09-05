import sys
sys.setrecursionlimit(1 << 25)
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
    ret = []
    for _ in range(H):
        ret.append(tuple(map(int, read().split())))
    return ret


def read_col(H, n_cols):
    '''
    H is number of rows
    n_cols is number of cols
    A列、B列が与えられるようなとき
    '''
    ret = [[] for _ in range(n_cols)]
    for _ in range(H):
        tmp = list(map(int, read().split()))
        for col in range(n_cols):
            ret[col].append(tmp[col])
    return ret


def read_matrix(H):
    '''
    H is number of rows
    '''
    ret = []
    for _ in range(H):
        ret.append(list(map(int, read().split())))
    return ret
    # return [list(map(int, read().split())) for _ in range(H)] # 内包表記はpypyでは遅いため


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
    ret = []
    for _ in range(H):
        ret.append([1 if s == '#' else 0 for s in read()[:-1]])
        # 内包表記はpypyでは若干遅いことに注意
        # #numpy使うだろうからこれを残しておくけど
    return ret


MOD = 10**9 + 7
INF = 2**31  # 2147483648 > 10**9
# default import
from collections import defaultdict, Counter, deque
from operator import itemgetter
from itertools import product, permutations, combinations
from bisect import bisect_left, bisect_right  # , insort_left, insort_right
from math import gcd


def lcm(a, b):
    # 最小公倍数
    g = gcd(a, b)
    return a * b // g


N = read_a_int()
S = read()[:-1]
# 3文字選んで全部違う文字かつ、同じ分離れてるものじゃない
# 全通り-同じ分離れてる通り

# 全通り→sum_i i文字
# i文字目は何通りできるか？→(i:]文字の中でi文字目と違う文字の数nに対してnC2

# 同じ分離れている通り(削除する分)はどうやって数えるか？
# →O(n^2)かけてスライドさせて見てみるか...
# n_diff = []  # i文字目と違う文字が何文字あるか
n_r = S.count('R')
n_g = S.count('G')
n_b = S.count('B')
tmp = {'R': n_r,
       'G': n_g,
       'B': n_b}
total = 0
for s in S:
    tmp[s] -= 1
    if s == 'R':
        n_diff = tmp['G'] * tmp['B']
    elif s == 'G':
        n_diff = tmp['R'] * tmp['B']
    if s == 'B':
        n_diff = tmp['G'] * tmp['R']
    total += n_diff


# O(nn)かけて条件を満たさない個数を探す
# 条件がないときに違う組み合わせの通りの数はわかっている
# 条件を満たしてしまうときは？組み合わせの中で
rem = 0
for i in range(N):
    for j in range(i+2, N):
        if S[i] != S[j]:
            # count the number of k such that i < k < j and S[k] is different from both S[i] and S[j]
            # but actually we want to count triplets where two are adjacent or all three are not distinct
            # Wait, re-reading problem: "no two chosen characters are adjacent"
            # So invalid triplets are those where at least two are adjacent
            # But the code seems to be counting total triplets with all distinct characters, then subtracting invalid ones
            # Looking at the total calculation: it counts triplets (i,j,k) with i<j<k and S[i],S[j],S[k] all different
            # So invalid triplets are those with all different characters but at least two adjacent
            
            # For triplets with all distinct characters that are invalid, they must have at least one adjacent pair
            # Cases:
            # 1. positions (i, i+1, k) where k > i+1 and S[i], S[i+1], S[k] all different
            # 2. positions (i, j, j+1) where j > i+1 and S[i], S[j], S[j+1] all different
            # 3. positions (i, i+1, i+2) where all three are different
            
            # But the current approach seems to be counting adjacent pairs that break the condition
            
            # Actually, looking at the pattern, the [MASK] should count triplets where at least two positions are adjacent
            # and all three characters are distinct (since total only counts distinct triplets)
            
            # Simpler approach: count triplets with at least one adjacent pair and all distinct characters
            
            # For each adjacent pair (i, i+1), count how many k such that k not in {i-1, i, i+1, i+2} and S[k] is different from both S[i] and S[i+1]
            # But wait, the condition is "no two chosen characters are adjacent", so invalid triplets are those where any two are adjacent
            
            # So invalid triplets = triplets with at least one adjacent pair
            
            # Let's count:
            # Case 1: positions (i, i+1, k) where k != i-1, i+2 (to avoid double counting triplets like (i,i+1,i+2))
            # But easier: count all triplets with at least one adjacent pair by inclusion-exclusion
            
            # Actually, the code seems to be doing a simpler approach: for each adjacent pair (i, i+1), count the number of k such that S[k] is different from both S[i] and S[i+1], and k is not adjacent to either i or i+1? No, the problem just requires no two chosen are adjacent, so if we have (i, i+1, k), then i and i+1 are adjacent, so it's invalid regardless of k.
            
            # So for each adjacent pair (i, i+1), the number of k such that S[k] is different from both S[i] and S[i+1] (to make all three distinct) is what we need to subtract.
            
            # But wait, triplets like (i, i+1, i+2) would be counted twice if we just do adjacent pairs.
            
            # Let's use inclusion-exclusion:
            # Let A = set of triplets with adjacent pair at (i, i+1) for some i
            # |A| = sum_i |A_i| - sum_{i} |A_i ∩ A_{i+1}|
            # where A_i = triplets containing positions i and i+1
            # |A_i| = number of k such that S[k] is different from both S[i] and S[i+1] (to have all distinct)
            # |A_i ∩ A_{i+1}| = triplets containing positions i, i+1, i+2 (only one such triplet for each i)
            
            # So for each adjacent pair (i, i+1), count the number of k where S[k] is different from both S[i] and S[i+1]
            # Then subtract the triplets (i, i+1, i+2) that were counted twice
            
            # But the code structure suggests it's doing a simpler O(n) or O(n^2) count
            
            # Looking at the total calculation, it's counting triplets (i,j,k) with i<j<k and all distinct characters
            # So invalid triplets are those with all distinct characters but at least two adjacent
            
            # For each position j from

print(total - rem)
# print(total, rem)
