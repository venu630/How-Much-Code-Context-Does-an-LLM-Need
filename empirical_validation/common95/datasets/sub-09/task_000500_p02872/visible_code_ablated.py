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
sys.setrecursionlimit(10**6)
input=sys.stdin.readline
show_flg=False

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
    state=0 
    cur=1
    
    for t in range(T//2):
        move.append(-1)
    for t in range(T//2,T):
        [MASK]
    return move

move=rand_move()

for i in range(T):
    0


def interactive():
    
    for i in range(T):
    
    	Nnew = int(input())
    	for j in range(Nnew):
    		new_id, dst = map(int, input().split())

    	Nput = int(input())

    	for j in range(Nput):
    		put_id = int(input())
    
    	print(move[i])
    	print(flush=True)
    
    	vardict = input()
    	if vardict == 'NG':
    		sys.exit()
    
    	Nachive = int(input())
    	for j in range(Nachive):
    		achive_id = int(input())
    
    return            
    

try:
    interactive()
except:
    0