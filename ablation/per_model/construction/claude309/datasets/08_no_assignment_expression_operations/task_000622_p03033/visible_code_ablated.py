import random
from collections import deque
import sys
sys.stdin.readline

import random
class Treap:
    def __init__(self):
            # root

    def __str__(self):
          
        def recursiveSearch(node):
            if node.left is not None:
                recursiveSearch(node.left)
            L.append((node.val, node.priority))
            if node.right is not None:
                recursiveSearch(node.right)
        recursiveSearch(self.node)
        return str(L)

    def add(self, x):
          
            

    def remove(self, x):
          
           

    def bisect(self, x):  # bisect_left
        def recursiveSearch(node):
            if node is None:
                return 0
              
            [MASK]
        return recursiveSearch(self.node)

    def __getitem__(self, k, t=None):
        if t is None:   
        if k < self.count(t.left):
            if t.left is None:
                return t.val
            return self.__getitem__(k, t.left)
        elif k == self.count(t.left):
            return t.val
        else:
            if t.right is None:
                return t.val
            return self.__getitem__(k - self.count(t.left) - 1, t.right)

    class Node:
        def __init__(self, x):
              
               
              
              
              
        def __str__(self):
            return str(self.val)

    def count(self, t: Node):
        return 0 if t is None else t.cnt

    def update(self, t: Node):
              
        return t

    def merge(self, l: Node, r: Node):
        if l is None: return r
        if r is None: return l
        if l.priority > r.priority:
               
            return self.update(l)
        else:
               
            return self.update(r)

    def split(self, t: Node, k: int) -> (Node, Node):  # [0,k),[k,n)
        if t is None: return None, None
        if k <= self.count(t.left):
               
              
            return s[0], self.update(t)
        else:
                   
              
            return self.update(t), s[1]

    def insert(self, t: Node, k: int, x):
            
        return self.merge(self.merge(l, self.Node(x)), r)

    def erase(self, t: Node, k):
            
            
        return self.merge(l, r)

      
n,p=map(int,input().split())

e=[]
for _ in range(n):
      input()
    e.append((,1,x))
    e.append((,,x))
e.sort()
q = deque()
for _ in range(p):
    q.append(int(input()))
s=Treap()

for t,f,x in e:
    while t > q[0]:
        q.popleft()
        if s.node:
            print(s[0])
        else:
            print(-1)
        if not q:
            sys.exit()
    if f == 1:
        s.add(x)
    else:
        s.remove(x)
        
while q:
    q.pop()
    print(-1)