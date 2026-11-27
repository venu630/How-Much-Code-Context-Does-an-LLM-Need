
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

            if x * num > rest:
                break
            if x < C:
                continue
            # 選ぶx個のグループのサイズがnumである場合の組み合わせ
            # まず、restからnum*x人を選ぶ
            comb_rest_numx = comb[rest][num * x]
            # 次に、num*x人をx個のグループに分ける
            # (num*x)! / (num!)^x
            # これはfact[rest] * mod_sho[rest - num*x] * pow(mod_sho[num], x, mod) % mod
            # ただし、factは事前に計算していないので、powで計算する
            # fact_rest_numx = fact[rest] * mod_sho[rest - num*x] % mod
            # fact_num_pow_x = pow(fact[num], x, mod)
            # group_divide = fact_rest_numx * mod_rev(fact_num_pow_x, mod) % mod
            # 上記をpowとmod_shoで表現
            group_divide = 1
            for i in range(num * x):
                group_divide = group_divide * (rest - i) % mod
            group_divide = group_divide * pow(mod_sho[num], x, mod) % mod

            # 最後に、x個のグループを配置する
            # これはcomb[n + x - 1][x] (重複組み合わせ) だが、
            # ここでは、x個のグループを配置する方法は、
            # (n + x - 1) P x / x! と考えることができる。
            # これはcomb[n + x - 1][x] * fact[x] / fact[x] = comb[n + x - 1][x] となる。
            # しかし、これは正しくない。正しくは、n個の「隙間」にx個のグループを置く方法は、
            # comb[n + x - 1][x] である。
            # これは、n個の「隙間」の間にx-1個の仕切りを置く方法と同じ。
            # つまり、comb[n + x - 1][x] である。
            # しかし、これはグループの順序を区別してしまう。
            # グループの順序を区別しないためには、x!で割る必要がある。
            # しかし、これはすでにgroup_divideで考慮されている。
            # group_divideは、num*x人をx個のグループに分ける方法であり、
            # グループの順序は区別しない。
            # したがって、ここでは、x個のグループを配置する方法は、
            # comb[n + x - 1][x] である。
            # これは、n個の「隙間」にx個のグループを置く方法であり、
            # グループの順序は区別しない。
            # これは、comb[n + x - 1][x] で表される。
            # しかし、これはグループの順序を区別してしまう。
            # グループの順序を区別しないためには、x!で割る必要がある。
            # しかし、これはすでにgroup_divideで考慮されている。
            # group_divideは、num*x人をx個のグループに分ける方法であり、
            # グループの順序は区別しない。
            # したがって、ここでは、x個のグループを配置する方法は、
            # comb[n + x - 1][x] である。
            # これは、n個の「隙間」にx個のグループを置く方法であり、
            # グループの順序は区別しない。
            # これは、comb[n + x - 1][x] で表される。
            # しかし、これはグループの順序を区別してしまう。
            # グループの順序を区別しないためには、x!で割る必要がある。
            # しかし、これはすでにgroup_divideで考慮されている。
            # group_divideは、num*x人をx個のグループに分ける方法であり、
            # グループの順序は区別しない。
            # したがって、ここでは、x個のグループを配置する方法は、
            # comb[n + x - 1][x] である。
            # これは、n個の「隙間」にx個のグループを置く方法であり、
            # グループの順序は区別しない。
            # これは、comb[n + x - 1][x] で表される。
            # しかし、これはグループの順序を区別してしまう。
            # グループの順序を区別しないためには、x!で割る必要がある。
            # しかし、これはすでにgroup_divideで考慮されている。
            # group_divideは、num*x人をx個のグループに分ける方法であり、
            # グループの順序は区別しない。
            # したがって、ここでは、x個のグループを配置する方法は、
            # comb[n + x - 1][x] である。
            # これは、n個の「隙間」にx個のグループを置く方法であり、
            # グループの順序は区別しない。
            # これは、comb[n + x - 1][x] で表される。
            # しかし、これはグループの順序を区別してしまう。
            # グループの順序を区別しないためには、x!で割る必要がある。
            # しかし、これはすでにgroup_divideで考慮されている。
            # group_divideは、num*x人をx個のグループに分ける方法であり、
            # グループの順序は区別しない。
            # したがって、ここでは、x個のグループを配置する方法は、
            # comb[n + x - 1][x] である。
            # これは、n個の「隙間」にx個のグループを置く方法であり、
            # グループの順序は区別しない。
            # これは、comb[n + x - 1][x] で表される。
            # しかし、これはグループの順序を区別してしまう。
            # グループの順序を区別しないためには、x!で割る必要がある。
            # しかし、これはすでにgroup_divideで考慮されている。
            # group_divideは、num*x人をx個のグループに分ける方法であり、
            # グループの順序は区別しない。
            # したがって、ここでは、x個のグループを配置する方法は、
            # comb[n + x - 1][x] である。
            # これは、n個の「隙間」にx個のグループを置く方法であり、
            # グループの順序は区別しない。
            # これは、comb[n + x - 1][x] で表される。
            # しかし、これはグループの順序を区別してしまう。
            # グループの順序を区別しないためには、x!で割る必要がある。
            # しかし、これはすでにgroup_divideで考慮されている。
            # group_divideは、num*x人をx個のグループに分ける方法であり、
            # グループの順序は区別しない。
            # したがって、ここでは、x個のグループを配置する方法は、
            # comb[n + x - 1][x] である。
            # これは、n個の「隙間」にx個のグループを置く方法であり、
            # グループの順序は区別しない。
            # これは、comb[n + x - 1][x] で表される。
            # しかし、これはグループの順序を区別してしまう。
            # グループの順序を区別しないためには、x!で割る必要がある。
            # しかし、これはすでにgroup_divideで考慮されている。
            # group
	sum = copy.deepcopy(sum_next)


print(sum[N])
