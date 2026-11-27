#!usr/bin/env python3
from collections import defaultdict
from collections import deque
from heapq import heappush, heappop
import sys
import math
import bisect
import random
def LI():   sys.stdin.readline()
def I():  sys.stdin.readline()
def LS():  sys.stdin.readline()
def S():  sys.stdin.readline()
def IR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = I()
     
def LIR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = LI()
     
def SR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = S()
     
def LSR(n):
    l = [None for i in range(n)]
    for i in range(n):l[i] = LS()
     
sys.setrecursionlimit(1000000)
mod = 1000000007

#A
def A():
    e = LI()
    d = defaultdict(int)
    for i in e:
        d[i] += 1
    for i in d.values():
        if i != 2:
            print("no")
            
    else:
        print("yes")
    

#B
def B():
    n = I()
    a = LI()
    a.sort()
    ans = -float("inf")
    [MASK]
    print(ans)
    

#C
def C():
    

#D
def D():
    

#E
def E():
    

#F
def F():
    

#G
def G():
    

#H
def H():
    

#I
def I_():
    

#J
def J():
    

#Solve
if __name__ == "__main__":
    B()