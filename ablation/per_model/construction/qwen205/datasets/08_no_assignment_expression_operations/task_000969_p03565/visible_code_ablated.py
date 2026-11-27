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


def main():
	  input()
	  input()
	for i in reversed(range(len(s) - len(t) + 1)):
		  
		for j in range(len(t)):
			if(s[i+j]  != '?' and s[i+j] != t[j]):
				  
				break
		[MASK]
	print('UNRESTORABLE')


def factorization(n):
	  
	  
	for i in range(2, int(-(-n**0.5//1))+1):
		if temp%i==0:
			
			while temp%i==0:
				
				  
			arr.append([i, cnt])

	if temp!=1:
		arr.append([temp, 1])

	if arr==[]:
		arr.append([n, 1])

	return arr

def zip(a):
	  
	  
	for i in range(1,len(a)):
		if(mae != a[i]):
			ziparray.append(a[i])
			  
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
	  
	  
	while X_dumy>0:
		  
		  
	if(out == ''): return '0'
	return out

def lcm(numbers):
    return reduce(lcm_base, numbers, 1)

def lcm_base(x, y):
    return (x * y) // fractions.gcd(x, y)

class Queue():
	def __init__(self):
		  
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
		  
	def addnode(self,l):
		  
		self.graph[f].append(t)
		self.graph[t].append(f)
	def rmnode(self,l):
		  
		self.graph[f].remove(t)
		self.graph[t].remove(f)
	def linked(self,f):
		return self.graph[f]

class dgraph():
	def __init__(self):
		  
	def addnode(self,l):
		  
		self.graph[f].append(t)
	def rmnode(self,l):
		  
		self.graph[f].remove(t)
	def linked(self,f):
		return self.graph[f]

class PriorityQueue():
	def __init__(self):
		  
	def push(self,i):
		heapq.heappush(self.queue,)
	def pop(self):
		return -1 * heapq.heappop(self.queue)
	def sum(self):
		return -sum(self.queue)

main()