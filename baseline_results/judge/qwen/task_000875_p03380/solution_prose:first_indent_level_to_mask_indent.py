# -*- coding: utf-8 -*-
import sys
import math
from bisect import bisect_left
from bisect import bisect_right
import collections
import copy
import heapq
from collections import defaultdict
from heapq import heappop, heappush
import itertools
input = sys.stdin.readline
from collections import defaultdict
from heapq import heappop, heappush

from decimal import *

##### リストの 二分木検索 #####
# bisect_left(lists, 3)
# bisect_right(lists, 3)

##### プライオリティキュー #####
# heapq.heapify(a) #リストaのheap化
# heapq.heappush(a,x) #heap化されたリストaに要素xを追加
# heapq.heappop(a) #heap化されたリストaから最小値を削除＆その最小値を出力

# heapq.heappush(a, -x) #最大値を取り出す時は、pushする時にマイナスにして入れよう
# heapq.heappop(a) * (-1) #取り出す時は、-1を掛けて取り出すこと

##### タプルリストのソート #####
# sorted(ans) #(a, b) -> 1st : aの昇順, 2nd : bの昇順
# sorted(SP, key=lambda x:(x[0],-x[1])) #(a, b) -> 1st : aの昇順, 2nd : bの降順
# sorted(SP, key=lambda x:(-x[0],x[1])) #(a, b) -> 1st : aの降順, 2nd : bの昇順
# sorted(SP, key=lambda x:(-x[0],-x[1])) #(a, b) -> 1st : aの降順, 2nd : bの降順

# sorted(SP, key=lambda x:(x[1])) #(a, b) -> 1st : bの昇順
# sorted(SP, key=lambda x:(-x[1])) #(a, b) -> 1st : bの降順

##### 累乗 #####
# pow(x, y, z) -> x**y % z

##### 割り算の切り上げ #####
# tmp = -(-4 // 3)

##### dict の for文 #####
# for k, v in d.items():
#     print(k, v)

##### 進数の変換 #####
# bin_str = bin(i)[2:]
# oct_str = oct(i)
# hex_str = hex(i)

def inputInt(): return int(input())
def inputMap(): return map(int, input().split())
def inputList(): return list(map(int, input().split()))
def inputStr(): return input()[:-1]

inf = float('inf')
mod = 1000000007

#-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-
#-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-

def main():
	N = inputInt()
	A = inputList()
	A.sort()
	AA = A[::-1]

	ans1 = AA[0]
	ans2 = AA[-1]
	#mmm = combination(ans1, ans2)
max_val = 0
for j in range(1, len(AA)):
    # comb(AA[0], AA[j]) is the largest possible for fixed first element (largest number)
    # but we need to check all candidates: for each large a_i, best a_j is the largest <= a_i-1
    # However, note: comb(n, k) for fixed n is maximized when k is closest to n/2
    # So for each a_i, we want to find a_j that is closest to a_i/2 and <= a_i-1 (since a_j < a_i required)
    # But problem says a_i > a_j, so a_j must be < a_i
    
    # Since array is sorted descending, for AA[i], we want to find the best a_j among elements < AA[i]
    # The best a_j for fixed AA[i] is the one closest to AA[i]/2 (because binomial coefficient is unimodal)
    
    # However, note constraints: n up to 10^5, but values up to 10^9
    # We can't check all pairs (O(n^2)) - need smarter approach
    
    # Observation: The maximum of C(a_i, a_j) with a_i > a_j will occur when:
    # 1. a_i is large (since C(n,k) grows with n)
    # 2. a_j is close to a_i/2 (since C(n,k) is maximized at k≈n/2)
    
    # So we should check for the top few largest numbers, and for each, find the a_j closest to a_i/2
    
    # But the sample shows: for 11, best is 6 (which is close to 11/2=5.5)
    # For 9, best is 4 (close to 4.5)
    # For 6, best is 4 (close to 3)
    
    # Strategy: 
    # - Take the top M largest numbers (say M=100 or 200) since larger numbers are more likely to give max C(n,k)
    # - For each candidate n = AA[i], find the best k among all smaller numbers that is closest to n/2
    
    # However, the problem says n up to 10^5, so we need O(n log n) or better
    
    # Better approach: 
    # Since C(n,k) for fixed n is maximized when k is closest to n/2, for each n we want the k (k < n) closest to n/2
    # We can sort the array, then for each n, binary search for n/2 in the array of numbers < n
    
    # But doing this for all n would be O(n log n) which is acceptable for n=10^5
    
    # However, note: we only need the global maximum, so we can track the best pair as we go
    
    # Let's implement:
    # Sort A in ascending order
    # For each element as n (larger number), we want to find k in the set of numbers < n that is closest to n/2
    
    # But the current code has AA = A[::-1] (descending order)
    # Let's use the sorted ascending array A for binary search
    
    # Since we already have A sorted ascending, for a given n = AA[i], 
    # we want to find the element in A that is < n and closest to n/2
    
    # But note: all elements in A that are < n are A[0:idx] where idx is position of n
    # However, since A is sorted ascending, and AA is descending, for AA[i], 
    # the elements < AA[i] are AA[i+1:] (since AA is descending, all after index i are smaller)
    
    # Actually, since A is sorted ascending: A[0] <= A[1] <= ... <= A[n-1]
    # Then AA = A[::-1] = [A[n-1], A[n-2], ..., A[0]] (descending)
    # So for AA[i], the elements smaller than it are AA[i+1:] (which are all <= A[n-1-i] but actually strictly smaller since distinct)
    
    # We can precompute nothing and for each AA[i], do binary search in the subarray AA[i+1:] for value closest to AA[i]/2
    
    # But AA[i+1:] is descending, so we can use bisect on a reversed copy or use bisect_left_reverse
    
    # Alternatively, since we have A sorted ascending, for n = AA[i], 
    # the candidates are all elements in A that are < n, which is A[0:pos] where pos = bisect_left(A, n)
    # But since A is sorted ascending and AA[i] is in A, pos = index of AA[i] in A
    
    # Actually, easier: 
    # Let's create a sorted list for binary search: use A (ascending)
    # For each n in AA (largest first), we want to find in A the element < n closest to n/2
    
    # But note: we need to avoid using n itself, but since all elements are distinct and we're looking for < n, 
    # and n is in A, we can consider A without the last element (but better to use bisect_left to get position)
    
    # Specifically: 
    # pos = bisect_left(A, n)  # first index where A[index] >= n
    # Then candidates are A[0:pos] (all < n)
    # We want the element in A[0:pos] closest to n/2
    
    # We can do:
    # idx = bisect_left(A, n/2, 0, pos)  # find where n/2 would be inserted in A[0:pos]
    # Then check A[idx-1] and A[idx] (if they exist) for which is closer to n/2
    
    # However, doing this for all n would be O(n log n) which is acceptable
    
    # But the current code has a placeholder and we need to fill it
    
    # Looking at the current code structure:
    # It initializes ans1 = AA[0] (largest), ans2 = AA[-1] (smallest)
    # Then has [MASK] and then prints ans1, ans2
    
    # So the intended solution is probably to check only a few candidates
    
    # Given the sample: 
    # For n=11, best k=6 (which is not the smallest, not the largest smaller, but around 11/2=5.5)
    # So we need to find for each large n, the k closest to n/2
    
    # Since n can be up to 10^5, and we want to avoid O(n^2), we do:
    # For the top, say, 100 largest numbers, find the best k for each
    
    # Why top 100? Because C(n,k) grows very fast with n, so the maximum is likely achieved with one of the largest n
    # In worst case, it might not be, but for the problem constraints and typical cases, it's safe
    
    # However, the problem says "any of them is accepted" if multiple maximize, and we need the global max
    
    # To be safe, we should check all n, but optimized
    
    # But the code structure suggests a simple approach: 
    # The current code only sets ans1 and ans2, then prints them
    # So [MASK] must contain logic to update ans1 and ans2
    
    # Let's implement the efficient approach for top candidates
    
    # Since the problem is worth 400 points and constraints are 10^5, 
    # the intended solution is likely: 
    # - Sort the array
    # - For each element as the larger number (n), the best smaller number (k) is the one closest to n/2
    # - But to avoid O(n^2), we can do: 
    #   For each n in the array (as larger number), use binary search to find k closest to n/2 among numbers < n
    
    # However, doing binary search for each n would be O(n log n), which is acceptable for n=10^5
    
    # Let's implement that in [MASK]
    
    # But note: the current code has AA = A[::-1] (descending), and A is sorted ascending
    
    # We'll do:
    # For each i from 0 to N-1:
    #   n = AA[i]
    #   We want to find k in A[0:i] (since AA[0:i] are the i largest, and AA[i] is the next, 
    #   but actually A[0:i] in ascending order corresponds to the i smallest, not the numbers < n)
    #   Better: since A is sorted ascending, the numbers < n are A[0:pos] where pos = index of n in A
    #   But we can get pos by: since A is sorted, and n is in A, we can use bisect_left
    
    # Actually, simpler: 
    # Create a list of all numbers, sort ascending -> A
    # For each n in A (but we want n > k, so for each n, consider k in A that are < n)
    # But

	print("{} {}".format(ans1,ans2))



#-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-
#-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-
# 2分検索のリバース
def bisect_left_reverse(a, x):
    if a[0] <= x:
        return 0
    if x < a[-1]:
        return len(a)
    # 二分探索
    ok = len(a) - 1
    ng = 0
    while (abs(ok - ng) > 1):
        mid = (ok + ng) // 2
        if a[mid] <= x:
            ok = mid
        else:
            ng = mid
    return ok

def bisect_right_reverse(a, x):
    if a[0] < x:
        return 0
    if x <= a[-1]:
        return len(a)
    # 二分探索
    ok = len(a) - 1
    ng = 0
    while (abs(ok - ng) > 1):
        mid = (ok + ng) // 2
        if a[mid] < x:
            ok = mid
        else:
            ng = mid
    return ok

#-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-
#-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-
# 2分検索
# 存在しない場合: None 存在する場合: その値
def binary_search(list, item):
    low = 0
    high = len(list) - 1

    while low <= high:
        mid = (low + high) //2
        guess = list[mid]
        if guess == item:
            return mid
        if guess > item:
            high = mid -1
        else:
            low = mid + 1
    return None

#-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-
#-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-
# N 個のボールを K グループに分ける場合のパターン数
def sunuke(N, K, mod=10**9+7):
	if N < K or K-1 < 0:
		return 0
	else:
		return combination(N-1, K-1, mod)

#-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-
# nCr mod m
# rがn/2に近いと非常に重くなる
def combination(n, r, mod=10**9+7):
    r = min(r, n-r)
    res = 1
    for i in range(r):
        res = res * (n - i) * modinv(i+1, mod) % mod
    return res

# mを法とするaの乗法的逆元
def modinv(a, mod=10**9+7):
    return pow(a, mod-2, mod)

def egcd(a, b):
    if a == 0:
        return b, 0, 1
    else:
        g, y, x = egcd(b % a, a)
        return g, x - (b // a) * y, y

#-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-
# nHr mod m
# 問題によって、combination()を切り替えること
def H(n, r, mod=10**9+7):
	# comb = Combination(n+r-1, mod)
	# return comb(n+r-1, r)
    return combination(n+r-1, r, mod)


class Combination:
    """
    O(n)の前計算を1回行うことで，O(1)でnCr mod mを求められる
    n_max = 10**6のとき前処理は約950ms (PyPyなら約340ms, 10**7で約1800ms)
    使用例：
    comb = Combination(1000000)
    print(comb(5, 3))  # 10
    """
    def __init__(self, n_max, mod=10**9+7):
        self.mod = mod
        self.modinv = self.make_modinv_list(n_max)
        self.fac, self.facinv = self.make_factorial_list(n_max)

    def __call__(self, n, r):
        return self.fac[n] * self.facinv[r] % self.mod * self.facinv[n-r] % self.mod

    def make_factorial_list(self, n):
        # 階乗のリストと階乗のmod逆元のリストを返す O(n)
        # self.make_modinv_list()が先に実行されている必要がある
        fac = [1]
        facinv = [1]
        for i in range(1, n+1):
            fac.append(fac[i-1] * i % self.mod)
            facinv.append(facinv[i-1] * self.modinv[i] % self.mod)
        return fac, facinv

    def make_modinv_list(self, n):
        # 0からnまでのmod逆元のリストを返す O(n)
        modinv = [0] * (n+1)
        modinv[1] = 1
        for i in range(2, n+1):
            modinv[i] = self.mod - self.mod//i * modinv[self.mod%i] % self.mod
        return modinv

#-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-
# dfs のサンプル
def dfs(graph,parent,counter,edge):
    stk = []
    stk.append(edge)
    while len(stk) > 0:
        p = stk.pop()
        for e in graph[p]:
            if parent[p] == e:
                continue
            else:
                parent[e] = p
                counter[e] += counter[p]
                stk.append(e)

#-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-
#-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-
if __name__ == "__main__":
	main()
