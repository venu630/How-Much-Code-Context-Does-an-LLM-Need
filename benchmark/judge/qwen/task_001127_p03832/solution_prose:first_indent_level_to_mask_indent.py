
import sys
from collections import deque, defaultdict
import copy
import bisect
#sys.setrecursionlimit(10 ** 9)
import math
import heapq
from itertools import product, permutations,combinations
import fractions

import sys
def input():
	return sys.stdin.readline().strip()


def pow(x, y, mod=1000000007):
	pow_list = [x]
	i = 1
	while 2**i <= y:
		a = pow_list[-1]**2
		if mod != 0:
			a = a % mod
		pow_list.append(a)
		i += 1
	ans = 1
	for bit in range(len(pow_list)):
		if (2**bit) & y != 0:
			ans *= pow_list[bit]
			if mod != 0:
				ans = ans % mod
	return ans

def fact(n, mod=100000007):
	ans = 1
	for i in range(n):
		ans *= i + 1
		if mod != 0 and ans >= mod:
			ans = ans % mod
	return ans

def mod_rev(x, mod):
	"""
	関数powが必要
	"""
	return pow(x, mod - 2, mod)

N, A, B, C, D = list(map(int, input().split()))
mod = 1000000007

mod_sho = [0]
for i in range(N):
	mod_sho.append(mod_rev(i + 1, mod))

comb = [[0]*(N + 1) for _ in range(N + 1)]
comb[0][0] = 1
for n in range(1, N + 1):
	comb[n][0] = 1
	comb[n][n] = 1
	for i in range(1, n):
		comb[n][i] = comb[n - 1][i - 1] + comb[n - 1][i]
		comb[n][i] = comb[n][i] % mod
plus_list = []
for i in range(A, B + 1):
	G = []
	for j in range(C, D + 1):
		if i*j > N:
			break
		else:
			G.append(i*j)
	if len(G) > 0:
		plus_list.append(G)

sum = [0]*(N + 1)
sum[0] = 1

if len(plus_list) == 0:
	print(0)
	exit()
num = A - 1
for number in plus_list:
	#print(number)
	num += 1
	sum_next = [0] * (N + 1)
	for n in range(0, N + 1):
		if sum[n] == 0:
			continue
		sum_next[n] += sum[n]
		sum_next[n] = sum_next[n] % mod
		times = 1
		rest = N - n
		seki = 1
		for x in range(1, D + 1):

            if num * x > rest:
                break
            # Calculate number of ways to form x groups of size 'num'
            # First, choose num*x people from rest people: C(rest, num*x)
            # Then, partition them into x unlabeled groups of size 'num'
            # Number of ways to partition k*m people into m unlabeled groups of size k is:
            # (k*m)! / ((k!)^m * m!)
            # But since people are labeled and groups are unlabeled, we use:
            # C(rest, num) * C(rest - num, num) * ... / x! 
            # = (rest)! / ((num!)^x * x! * (rest - num*x)!)
            # However, we can compute incrementally:
            # When adding the x-th group of size 'num', we choose 'num' people from remaining rest - num*(x-1) people
            # But since groups are unordered, we divide by x! at the end or avoid overcounting by dividing as we go
            # Better approach: use combinatorial selection with division for group ordering
            # seki represents the number of ways to form x groups of size 'num' from the remaining people
            # seki = C(rest, num) * C(rest - num, num) * ... * C(rest - num*(x-1), num) / x!
            # But we can compute incrementally:
            if x == 1:
                seki = comb[rest][num]
            else:
                # Add one more group of size 'num'
                # We have rest - num*(x-1) people left, choose 'num' of them
                # But since groups are indistinct, we divide by x (because we're building groups one by one)
                # Actually, the standard way is: 
                # seki = seki * comb[rest - num*(x-1)][num] // x
                # But division in modular arithmetic requires modular inverse
                seki = seki * comb[rest - num*(x-1)][num] % mod
                seki = seki * mod_rev(x, mod) % mod
            
            # Update sum_next for n + num*x people
            if n + num * x <= N:
                sum_next[n + num * x] = (sum_next[n + num * x] + sum[n] * seki) % mod
	sum = copy.deepcopy(sum_next)


print(sum[N])
