from copy import deepcopy
from sys import exit,setrecursionlimit
import math
from collections import defaultdict,Counter,deque
from fractions import Fraction as frac
import fractions
from functools import reduce
import bisect
import sys
import logging
import heapq

#logging.basicConfig(level=logging.DEBUG)

input = sys.stdin.readline

setrecursionlimit(1000000)


	s = input()[:-1]
	t = input()[:-1]
	for i in reversed(range(len(s) - len(t) + 1)):
		flag = True
		for j in range(len(t)):
			if(s[i+j]  != '?' and s[i+j] != t[j]):
				flag = False
				break
		[MASK]
	print('UNRESTORABLE')


	arr = []
	temp = n
	for i in range(2, int(-(-n**0.5//1))+1):
		if temp%i==0:
			cnt=0
			while temp%i==0:
				cnt+=1
				temp //= i
			arr.append([i, cnt])

	if temp!=1:
		arr.append([temp, 1])

	if arr==[]:
		arr.append([n, 1])

	return arr

	mae = a[0]
	ziparray = [mae]
	for i in range(1,len(a)):
		if(mae != a[i]):
			ziparray.append(a[i])
			mae = a[i]
	return ziparray

	if n < 2: return False

	for k in range(2, int(math.sqrt(n)) + 1):
		if n % k == 0:
			return False

	return True

	return [t if i==f else i for i in n]

	X_dumy = X
	out = ''
	while X_dumy>0:
		out = str(X_dumy%n)+out
		X_dumy = int(X_dumy/n)
	if(out == ''): return '0'
	return out

    return reduce(lcm_base, numbers, 1)

    return (x * y) // fractions.gcd(x, y)

		self.q = deque([])
		self.q.append(i)
		return self.q.popleft()
		return len(self.q)
		return self.q

		self.q = []
		self.q.append(i)
		return self.q.pop()
		return len(self.q)
		return self.q

		self.graph = defaultdict(list)
		f,t = l[0],l[1]
		self.graph[f].append(t)
		self.graph[t].append(f)
		f,t = l[0],l[1]
		self.graph[f].remove(t)
		self.graph[t].remove(f)
		return self.graph[f]

		self.graph = defaultdict(set)
		f,t = l[0],l[1]
		self.graph[f].append(t)
		f,t = l[0],l[1]
		self.graph[f].remove(t)
		return self.graph[f]

		self.queue = []
		heapq.heappush(self.queue,-i)
		return -1 * heapq.heappop(self.queue)
		return -sum(self.queue)

main()