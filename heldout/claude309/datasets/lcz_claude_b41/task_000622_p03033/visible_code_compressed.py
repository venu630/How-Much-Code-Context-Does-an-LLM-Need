import random
from collections import deque
import sys
sys.stdin.readline

import random


class Treap:

# ... 



        def recursiveSearch(node):
            if node.left is not None:
                recursiveSearch(node.left)
            L.append((node.val, node.priority))
            if node.right is not None:
                recursiveSearch(node.right)
        recursiveSearch(self.node)
        return str(L)



    def add(self, x):
        i = self.bisect(x)
        self.node = self.insert(self.node, i, x)



    def remove(self, x):
        i = self.bisect(x)
        self.node = self.erase(self.node, i)



    def bisect(self, x):  # bisect_left


        def recursiveSearch(node):
            if node is None:
                return 0
            res = 0
            [MASK]
        return recursiveSearch(self.node)

# ... 






    def count(self, t: Node):
        return 0 if t is None else t.cnt



    def update(self, t: Node):
        t.cnt = self.count(t.left) + self.count(t.right) + 1
        return t

# ... 



    def split(self, t: Node, k: int) -> (Node, Node):  # [0,k),[k,n)
        if t is None: return None, None
        if k <= self.count(t.left):
            s = self.split(t.left, k)
            t.left = s[1]
            return s[0], self.update(t)
        else:
            s = self.split(t.right, k - self.count(t.left) - 1)
            t.right = s[0]
            return self.update(t), s[1]



    def insert(self, t: Node, k: int, x):
        l, r = self.split(t, k)
        return self.merge(self.merge(l, self.Node(x)), r)


 
    def erase(self, t: Node, k):
        l, r = self.split(t, k)
        _, r = self.split(r, 1)
        return self.merge(l, r)
 
      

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
 

    # ... 

while q:
    q.pop()
    print(-1)