import sys
import os
import time
import collections
from collections import Counter, deque
import itertools
import math
import timeit
import random
from io import BytesIO, IOBase
from bisect import bisect_left as bl
from bisect import bisect_right as br 
#########################
# imgur.com/Pkt7iIf.png #
#########################

# ... 


 
def divs(n, start=1):
    divisors = []
    for i in range(start, int(math.sqrt(n) + 1)):
        if n % i == 0:
            if n / i == i:
                divisors.append(i)
            else:
                divisors.extend([i, n // i])
    return divisors

# ... 













def ceil(n, k): return n // k + (n % k != 0)


def ii(): return int(input())


def mi(): return map(int, input().split())


def li(): return list(map(int, input().split()))

# ... 












	def __init__(self, file):
			self.buffer = FastIO(file)

	# ... 

 
sys.stdin, sys.stdout = IOWrapper(sys.stdin), IOWrapper(sys.stdout)
input = lambda: sys.stdin.readline().rstrip("\r\n")
 

'''def isPalindrome(s):
    return s==s[::-1]
 

for _ in range(ii()):
    s=input()
    n=len(s)
    d=ddl()

	# ... 

n=ii()
mx=0
a=[i for i in range(1,n+1)]
[MASK]

print(mx)