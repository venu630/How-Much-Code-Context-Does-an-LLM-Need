from heapq import heappush, heappop
from collections import deque,defaultdict,Counter
import itertools
from itertools import permutations,combinations
import sys
import bisect
import string
import math
import time
import random
def I():
    return int(input())
def MI():
    return map(int,input().split())
def LI():
    return [int(i) for i in input().split()]
def LI_():
    return [int(i)-1 for i in input().split()]
def show(*inp,end='\n'):
    if show_flg:
        print(*inp,end=end)
YN=['Yes','No']
mo=10**9+7
inf=float('inf')
ts=time.time()
sys.setrecursionlimit()
input=sys.stdin.readline
show_flg=False
#show_flg=True

V,E=MI()
g=[[] for _ in range(V+1)]
for i in range(E):
    
    g[u].append((v,d))
    g[v].append((u,d))
f=LI()
T=I()
order=[0]*T

'''
for i in range(T):
    n=I()
    if n>0:
        oid,v=MI()
        order[i]=v
'''

def rand_move():
    
     # on vertex
    
    
    for t in range(T//2):
        move.append()
    for t in range(T//2,T):
        [MASK]
    return move

move=rand_move()

for i in range(T):
    0#print(move[i])


# recieve info
def interactive():
    
    for i in range(T):
    
    	# the number of new order
    	  input()
    	for j in range(Nnew):
    		    input()

    	# the number of items transfered into the car at time t.
    	  input()

    	for j in range(Nput):
    		  input()
    
    	# insert your code here to get more meaningful output
    	# you have to output a command here
    	print(move[i])
    	print(flush=True)
    
    	  input()
    	if vardict == 'NG':
    		sys.exit()
    
    	# the number of orders that have been delivered at time t.
    	  input()
    	for j in range(Nachive):
    		  input()
    
    return            
    

try:
    interactive()
except:
    0