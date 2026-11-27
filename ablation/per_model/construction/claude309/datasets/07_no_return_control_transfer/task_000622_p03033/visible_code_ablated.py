import random
from collections import deque
import sys
sys.stdin.readline

import random
class Treap:
    def __init__(self):
        self.node = None  # root

    def __str__(self):
        L = []
        def recursiveSearch(node):
            if node.left is not None:
                recursiveSearch(node.left)
            L.append((node.val, node.priority))
            if node.right is not None:
                recursiveSearch(node.right)
        recursiveSearch(self.node)
         

    def add(self, x):
        i = self.bisect(x)
        self.node = self.insert(self.node, i, x)

    def remove(self, x):
        i = self.bisect(x)
        self.node = self.erase(self.node, i)

    def bisect(self, x):  # bisect_left
        def recursiveSearch(node):
            if node is None:
                 
            res = 0
            [MASK]
         

    def __getitem__(self, k, t=None):
        if t is None: t = self.node
        if k < self.count(t.left):
            if t.left is None:
                 
              
        elif k == self.count(t.left):
             
        else:
            if t.right is None:
                 
                  

    class Node:
        def __init__(self, x):
            self.val = x
            self.priority = random.randint(0, 1<<30)
            self.left = None
            self.right = None
            self.cnt = 1
        def __str__(self):
             

    def count(self, t: Node):
               

    def update(self, t: Node):
        t.cnt = self.count(t.left) + self.count(t.right) + 1
         

    def merge(self, l: Node, r: Node):
        if l is None:  
        if r is None:  
        if l.priority > r.priority:
            l.right = self.merge(l.right, r)
             
        else:
            r.left = self.merge(l, r.left)
             

    def split(self, t: Node, k: int) -> (Node, Node):  # [0,k),[k,n)
        if t is None:   
        if k <= self.count(t.left):
            s = self.split(t.left, k)
            t.left = s[1]
              
        else:
            s = self.split(t.right, k - self.count(t.left) - 1)
            t.right = s[0]
              

    def insert(self, t: Node, k: int, x):
        l, r = self.split(t, k)
           

    def erase(self, t: Node, k):
        l, r = self.split(t, k)
        _, r = self.split(r, 1)
          

      
n,p=map(int,input().split())

e=[]
for _ in range(n):
    s,t,x = map(int,input().split())
    e.append((s-x,1,x))
    e.append((t-x,-1,x))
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