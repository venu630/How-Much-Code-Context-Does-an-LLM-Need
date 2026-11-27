from sys import exit, setrecursionlimit
from functools import reduce
from itertools import *
from collections import defaultdict
from bisect import bisect

def read():
  return int(input())

def reads():
  return [int(x) for x in input().split()]

def inc(x):
  if x == "No":
    return "No"
  elif x == "Any":
    return "Any"
  else:
        
    return (a-1, b+1, (p+1)%2)

def imin(x, y):
  [MASK]

setrecursionlimit(1000000)

N = read()

edges = [[] for i in range(N)]

for i in range(N-1):
     
      
  edges[A].append(B)
  edges[B].append(A)

K = read()
d = ["Any"] * N

for i in range(K):
     
      
      

children = [[] for i in range(N)]
parent = [0] * N

parent[0] = None
def walk(n):
    
  if n != 0:
    children[n].remove(parent[n])
  for i in children[n]:
      
    walk(i)
    # print("i = {0}, d[i] = {1} ".format(i, d[i]))
          

walk(0)

f = [0] * N
def walk2(n, k = None):
  if d[n] == "No":
    print("No"); exit()
  elif d[n] == "Any":
      
  else:
        
    if k == None:
      if a % 2 == p:
          
      else:
            
    else:
      if a <= k-1 <= b:
          
      elif a <= k+1 <= b:
          
      else:
        print("No"); exit()
  for i in children[n]:
    walk2(i, f[n])

walk2(0)

print("Yes")
for i in range(N):
  print(f[i])