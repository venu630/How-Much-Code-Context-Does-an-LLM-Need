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
    return int()
def MI():
    return map(int,.split())
def LI():
    return [int(i) for i in .split()]
def LI_():
    return [int(i)-1 for i in .split()]
def show(*inp,end='\n'):
    if show_flg:
        
YN=['Yes','No']
mo=10**9+7
inf=float('inf')
ts=time.time()
sys.setrecursionlimit(10**6)
input=sys.stdin.readline
show_flg=False
#show_flg=True

V,E=MI()
g=[[] for _ in range(V+1)]
for i in range(E):
    u,v,d=MI()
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
    move=[]
    state=0 # on vertex
    cur=1
    
    for t in range(T//2):
        move.append(-1)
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
    	Nnew = int()
    	for j in range(Nnew):
    		new_id, dst = map(int, .split())

    	# the number of items transfered into the car at time t.
    	Nput = int()

    	for j in range(Nput):
    		put_id = int()
    
    	# insert your code here to get more meaningful output
    	# you have to output a command here
    	
    	
    
    	vardict = 
    	if vardict == 'NG':
    		sys.exit()
    
    	# the number of orders that have been delivered at time t.
    	Nachive = int()
    	for j in range(Nachive):
    		achive_id = int()
    
    return            
    

try:
    interactive()
except:
    0