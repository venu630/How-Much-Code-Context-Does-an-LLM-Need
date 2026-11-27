import random
from collections import deque
import sys
sys.stdin.readline

import random
        self.node = None  

        L = []
            if node.left is not None:
                recursiveSearch(node.left)
            L.append((node.val, node.priority))
            if node.right is not None:
                recursiveSearch(node.right)
        recursiveSearch(self.node)
         

        i = self.bisect(x)
        self.node = self.insert(self.node, i, x)

        i = self.bisect(x)
        self.node = self.erase(self.node, i)

    
            if node is None:
                 
            res = 0
            [MASK]
         

        if t is None: t = self.node
        if k < self.count(t.left):
            if t.left is None:
                 
              
        elif k == self.count(t.left):
             
        else:
            if t.right is None:
                 
                  

            self.val = x
            self.priority = random.randint(0, 1<<30)
            self.left = None
            self.right = None
            self.cnt = 1
             

               

        t.cnt = self.count(t.left) + self.count(t.right) + 1
         

        if l is None:  
        if r is None:  
        if l.priority > r.priority:
            l.right = self.merge(l.right, r)
             
        else:
            r.left = self.merge(l, r.left)
             

    
        if t is None:   
        if k <= self.count(t.left):
            s = self.split(t.left, k)
            t.left = s[1]
              
        else:
            s = self.split(t.right, k - self.count(t.left) - 1)
            t.right = s[0]
              

        l, r = self.split(t, k)
           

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