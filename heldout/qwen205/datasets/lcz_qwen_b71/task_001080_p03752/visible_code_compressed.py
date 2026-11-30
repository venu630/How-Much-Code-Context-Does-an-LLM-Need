from heapq import heappush,heappop,heapify
from collections import deque,defaultdict,Counter
from itertools import permutations,combinations,groupby
import functools 
import sys
import bisect
import string
import math
import time
import random

# ... 


def I():return int(input())

# ... 


def IS():return input().split()


def LS():return [i for i in input().split()]


def LI():return [int(i) for i in input().split()]


def LI_():return [int(i)-1 for i in input().split()]

# ... 


def NI_(n):return [int(input())-1 for i in range(n)]

# ... 







def bit_combination(k,n=2):
    rt=[]
    for tb in range(n**k):
        s=[tb//(n**bt)%n for bt in range(k)]
        rt+=[s]
    return rt


def show(*inp,end='\n'):
    if show_flg:print(*inp,end=end)

YN=['YES','NO'];Yn=['Yes','No']
mo=10**9+7
inf=float('inf')
l_alp=string.ascii_lowercase
#sys.setrecursionlimit(10**7)
input=lambda: sys.stdin.readline().rstrip()


 
def ran_input():

    # ... 

N=10**6+2
m=[0]*(N)
 
n,k=LI()
a=LI()
N=1<<n
ans=inf
for i in range(N):
    c=0
    t=[]
    for j in range(n):
        if (i>>j)&1:
            c+=1
            t+=[j]
    if c!=k:
        continue
    

    alt=0
    ti=0
    M=-1
    [MASK]
        

    #show(alt,t,a)
    if alt<ans:
        ans=alt
print(ans)