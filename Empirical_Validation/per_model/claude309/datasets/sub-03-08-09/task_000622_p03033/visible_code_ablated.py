import random
from collections import deque
import sys
sys.stdin.readline

import random
            

          
            if node.left is not None:
                recursiveSearch(node.left)
            L.append((node.val, node.priority))
            if node.right is not None:
                recursiveSearch(node.right)
        recursiveSearch(self.node)
        return str(L)

          
            

          
           

    
            if node is None:
                return 0
              
            [MASK]
        return recursiveSearch(self.node)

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

              
               
              
              
              
            return str(self.val)

        return 0 if t is None else t.cnt

              
        return t

        if l is None: return r
        if r is None: return l
        if l.priority > r.priority:
               
            return self.update(l)
        else:
               
            return self.update(r)

    
        if t is None: return None, None
        if k <= self.count(t.left):
               
              
            return s[0], self.update(t)
        else:
                   
              
            return self.update(t), s[1]

            
        return self.merge(self.merge(l, self.Node(x)), r)

            
            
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