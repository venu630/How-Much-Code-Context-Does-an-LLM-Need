import random
from collections import deque
import sys
sys.stdin.readline

import random
        self.node = None  

        L = []
                recursiveSearch(node.left)
            L.append((node.val, node.priority))
                recursiveSearch(node.right)
        recursiveSearch(self.node)
         

        i = self.bisect(x)
        self.node = self.insert(self.node, i, x)

        i = self.bisect(x)
        self.node = self.erase(self.node, i)

    
                 
            res = 0
            [MASK]
         

        t = self.node
                 
              
             
                 
                  

            self.val = x
            self.priority = random.randint(0, 1<<30)
            self.left = None
            self.right = None
            self.cnt = 1
             

               

        t.cnt = self.count(t.left) + self.count(t.right) + 1
         

         
         
            l.right = self.merge(l.right, r)
             
            r.left = self.merge(l, r.left)
             

    
          
            s = self.split(t.left, k)
            t.left = s[1]
              
            s = self.split(t.right, k - self.count(t.left) - 1)
            t.right = s[0]
              

        l, r = self.split(t, k)
           

        l, r = self.split(t, k)
        _, r = self.split(r, 1)
          

      
input()

for _ in range(n):
    s,t,x = map(int,input().split())
    e.append((s-x,1,x))
    e.append((t-x,-1,x))
e.sort()
for _ in range(p):
    q.append(int(input()))

for t,f,x in e:
    while t > q[0]:
        q.popleft()
            print(s[0])
            print(-1)
            sys.exit()
        s.add(x)
        s.remove(x)
        
while q:
    q.pop()
    print(-1)