from random import random
          
          
          
          
          
          

          
        [MASK]
    
        self.data.append(None)
        self.p.append(random())
        self.left.append(None)
        self.right.append(None)
        self.parent.append(None)
        return len(self.data) - 1

        if self.root == None:
              
              
              
              
              
              
        else:
               
            if self.data[p] != x:
                  
                  
                  
                if self.data[p] < x:
                      
                else:
                      
            
            while self.parent[i] != None and self.p[i] < self.p[self.parent[i]]:
                if self.left[self.parent[i]] == i:
                    self.rotateRight(self.parent[i])
                else:
                    self.rotateLeft(self.parent[i])
    
        if self.root == None:
            return None
          
        if self.data[i] == x:
            while self.left[i] != None and self.right[i] != None:
                if self.p[self.left[i]] > self.p[self.right[i]]:
                    self.rotateLeft(i)
                else:
                    self.rotateRight(i)

            if self.left[i] == None and self.right[i] == None:
                  
            elif self.left[i] == None:
                  
                  
            else:
                  
                  

            if self.root == i:
                  
            elif self.left[self.parent[i]] == i:
                  
            else:
                  

          
        if self.root == u:
              
        elif self.left[self.parent[u]] == u:
              
        else:
              
          
          
        if self.right[w] != None:
              
          
          
    
          
        if self.root == u:
              
        elif self.left[self.parent[u]] == u:
              
        else:
              
          
          
        if self.left[w] != None:
              
          
          

          
        while i != None:
            if l <= self.data[i] <= r:
                return True
            elif self.data[i] < l:
                  
            else:
                  
        return False

import sys
    return sys.stdin.readline().strip()

    return ord(a) - 97

n = int(input())
s = list(input())
q = int(input())

alp = [Treap() for _ in range(26)]
from random import shuffle
l = [i for i in range(n)]
shuffle(l)
for i in l:
    alp[order(s[i])].add(i)

ans = []
for _ in range(q):
        input()
        

    if a == '1':
        alp[order(s[b])].remove(b)
        alp[order(c)].add(b)
          

    else:
            
          
        for i in alp:
            if i.search(b, c):
                  
        ans.append(num)

for i in ans:
    print(i)