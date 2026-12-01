from copy import deepcopy
from sys import exit,setrecursionlimit
import math
from collections import defaultdict,Counter,deque
from fractions import Fraction as frac
import bisect
import sys
import logging
import heapq

#logging.basicConfig(level=logging.DEBUG)

input = sys.stdin.readline

setrecursionlimit(1000000)


def main():
	n,k = map(int,input().split())
	a = sorted(list(map(int,input().split())))
	f = sorted(list(map(int,input().split())),reverse=True)

	right = 10**12
	left = -1

def check(x):
    # Calculate minimum training needed to make max time <= x
    need = 0
    for i in range(n):
        # For food i (with difficulty f[i]), member i (with coefficient a[i])
        # We need: a[i] * f[i] <= x after training
        # So: (a[i] - t_i) * f[i] <= x  => t_i >= a[i] - x/f[i]
        # Minimum t_i = max(0, a[i] - floor(x / f[i]))
        # But since t_i must be integer and (a[i] - t_i) * f[i] <= x
        # => t_i >= a[i] - x // f[i] if x % f[i] == 0 else a[i] - (x // f[i])
        # Actually: need t_i such that a[i] - t_i <= x / f[i]
        # => t_i >= a[i] - floor(x / f[i]) if x/f[i] is not integer, but better to use:
        # (a[i] - t_i) * f[i] <= x  => t_i >= a[i] - x // f[i] if x % f[i] != 0, but actually:
        # t_i >= max(0, a[i] - (x // f[i]) - (1 if x % f[i] == 0 else 0)) is wrong
        
        # Correct: we need (a[i] - t_i) * f[i] <= x
        # => a[i] - t_i <= x / f[i]
        # => t_i >= a[i] - x / f[i]
        # Since t_i must be integer >= 0, minimum t_i = max(0, ceil(a[i] - x / f[i]))
        # But ceil(a[i] - x/f[i]) = a[i] - floor(x/f[i]) if x % f[i] == 0, else a[i] - floor(x/f[i])
        # Actually: ceil(a[i] - x/f[i]) = a[i] - floor(x/f[i]) when x/f[i] is not integer? No.
        # Better: t_i >= max(0, a[i] - (x + f[i] - 1) // f[i])? No.
        
        # Simplest: t_i must satisfy (a[i] - t_i) * f[i] <= x
        # => t_i >= a[i] - x // f[i] if x % f[i] == 0, but actually:
        # If x < a[i] * f[i], then we need t_i >= a[i] - x // f[i] if x % f[i] == 0? 
        # Actually: the minimal t_i is max(0, a[i] - (x // f[i]) - (1 if x % f[i] == 0 else 0)) is wrong.
        
        # Correct formula: 
        # We need a[i] - t_i <= x / f[i]
        # => t_i >= a[i] - x / f[i]
        # Since t_i is integer, t_i >= ceil(a[i] - x / f[i])
        # But ceil(a[i] - x/f[i]) = a[i] - floor(x/f[i]) if x % f[i] == 0, else a[i] - floor(x/f[i])
        # Actually: ceil(a - b) = a - floor(b) when a is integer? Yes!
        # Because a - b = a - (floor(b) + frac(b)) = (a - floor(b)) - frac(b)
        # ceil(a - b) = a - floor(b) if frac(b) > 0, and a - floor(b) if frac(b) = 0? 
        # If frac(b) = 0, then a - b is integer, so ceil(a-b) = a-b = a - floor(b)
        # So ceil(a - b) = a - floor(b) always when a is integer.
        # Therefore: t_i >= max(0, a[i] - floor(x / f[i]))
        
        # But wait: if x = 5, f[i] = 3, then x/f[i] = 1.666..., floor(x/f[i]) = 1
        # We need (a[i] - t_i) * 3 <= 5 => a[i] - t_i <= 5/3 ≈ 1.666 => a[i] - t_i <= 1 (since integer)
        # So t_i >= a[i] - 1, which is a[i] - floor(5/3) = a[i] - 1. Correct.
        
        # However, if x = 6, f[i] = 3, then x/f[i] = 2, floor(x/f[i]) = 2
        # We need (a[i] - t_i) * 3 <= 6 => a[i] - t_i <= 2 => t_i >= a[i] - 2. Correct.
        
        # So: t_i = max(0, a[i] - (x // f[i]))
        # But note: if x // f[i] >= a[i], then t_i = 0 is enough.
        
        # However, there's a catch: if x is very small, x // f[i] might be 0, then t_i = a[i]
        # But we cannot reduce below 0, so the actual time would be 0 * f[i] = 0, which is <= x (if x>=0).
        # So the formula still holds: t_i = max(0, a[i] - (x // f[i]))
        
        # But wait: if x=0, f[i]=2, then x//f[i]=0, so t_i = a[i], then time = (a[i]-a[i])*2=0<=0. Correct.
        
        # However, note: if x < 0, but our x starts from 0, so no problem.
        
        # But there's a problem: if x // f[i] is computed as floor division, and x is nonnegative, it's fine.
        
        # However, if x is 0 and f[i] is large, x//f[i] = 0, so t_i = a[i]. Correct.
        
        # But what if x is not enough to make (a[i] - t_i) * f[i] <= x even with t_i = a[i]? 
        # With t_i = a[i], time = 0, which is always <= x (since x >=0 in our binary search).
        # So the formula is safe.
        
        # However, note: if x is negative, but our binary search starts from left=-1, right=10**12, 
        # and we only check nonnegative x? Actually, we set left=-1, and we want to find minimum x>=0.
        # So in check, we assume x>=0.
        
        # Compute required training for this pair
        # We need: (a[i] - t_i) * f[i] <= x
        # => t_i >= a[i] - x // f[i]   [because (a[i]-t_i) <= x // f[i] when using integer division? Not exactly]
        
        # Actually, the condition is: (a[i] - t_i) * f[i] <= x
        # => a[i] - t_i <= x / f[i]
        # => t_i >= a[i] - x / f[i]
        # Since t_i must be integer, the minimal t_i is max(0, ceil(a[i] - x / f[i]))
        # But as established, ceil(a[i] - x/f[i]) = a[i] - floor(x/f[i]) because a[i] is integer.
        
        # However, let's test: a[i]=4, f[i]=3, x=5
        # x/f[i] = 5/3 ≈ 1.666, floor(x/f[i]) = 1
        # ceil(4 - 5/3) = ceil(4 - 1.666) = ceil(2.333) = 3
        # But a[i] - floor(x/f[i]) = 4 - 1 = 3. Correct.
        
        # Another: a[i]=4, f[i]=3, x=6
        # ceil(4 - 6/3)=ceil(4-2)=ceil(2)=2
        # a[i] - floor(6/3)=4-2=2. Correct.
        
        # So: t_i = max(0, a[i] - (x // f[i]))
        # But note: in Python, for nonnegative x and f[i], x//f[i] is floor division.
        
        # However, if x < 0, but we won't have that.
        
        # But wait: what if x is 0? Then x//f[i] = 0, so t_i = a[i]. Correct.
        
        # However, there's a subtle issue: if x is not divisible by f[i], then x//f[i] is floor, which is what we want.
        
        # So:
        # required = max(0, a[i] - (x // f[i]))
        # But note: if x // f[i] >= a[i],
	print(right)

def factorization(n):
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

def zip(a):
	mae = a[0]
	ziparray = [mae]
	for i in range(1,len(a)):
		if(mae != a[i]):
			ziparray.append(a[i])
			mae = a[i]
	return ziparray

def is_prime(n):
	if n < 2: return False

	for k in range(2, int(math.sqrt(n)) + 1):
		if n % k == 0:
			return False

	return True

def list_replace(n,f,t):
	return [t if i==f else i for i in n]

def base_10_to_n(X, n):
	X_dumy = X
	out = ''
	while X_dumy>0:
		out = str(X_dumy%n)+out
		X_dumy = int(X_dumy/n)
	if(out == ''): return '0'
	return out

def gcd(l):
	x = l.pop()
	y = l.pop()
	while(x%y!=0):
		z = x%y
		x = y
		y = z
	l.append(min(x,y))
	return gcd(l) if len(l) > 1 else l[0]

class Queue():
	def __init__(self):
		self.q = deque([])
	def push(self,i):
		self.q.append(i)
	def pop(self):
		return self.q.popleft()
	def size(self):
		return len(self.q)
	def debug(self):
		return self.q

class Stack():
	def __init__(self):
		self.q = []
	def push(self,i):
		self.q.append(i)
	def pop(self):
		return self.q.pop()
	def size(self):
		return len(self.q)
	def debug(self):
		return self.q

class graph():
	def __init__(self):
		self.graph = defaultdict(list)
	def addnode(self,l):
		f,t = l[0],l[1]
		self.graph[f].append(t)
		self.graph[t].append(f)
	def rmnode(self,l):
		f,t = l[0],l[1]
		self.graph[f].remove(t)
		self.graph[t].remove(f)
	def linked(self,f):
		return self.graph[f]

class dgraph():
	def __init__(self):
		self.graph = defaultdict(set)
	def addnode(self,l):
		f,t = l[0],l[1]
		self.graph[f].append(t)
	def rmnode(self,l):
		f,t = l[0],l[1]
		self.graph[f].remove(t)
	def linked(self,f):
		return self.graph[f]

class PriorityQueue():
	def __init__(self):
		self.queue = []
	def push(self,i):
		heapq.heappush(self.queue,-i)
	def pop(self):
		return -1 * heapq.heappop(self.queue)
	def sum(self):
		return -sum(self.queue)

main()
