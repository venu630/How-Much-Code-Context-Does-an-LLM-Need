from random import random
class Treap():
    def __init__(self):
          
          
          
          
          
          

    def find(self, x):
          
        [MASK]
    
    def next_place(self):
        self.data.append(None)
        self.p.append(random())
        self.left.append(None)
        self.right.append(None)
        self.parent.append(None)
        return len(self.data) - 1

    def add(self, x):
              
              
              
              
              
              
               
                  
                  
                  
                      
                      
            
            while self.parent[i] != None and self.p[i] < self.p[self.parent[i]]:
                    self.rotateRight(self.parent[i])
                    self.rotateLeft(self.parent[i])
    
    def remove(self, x):
            return None
          
            while self.left[i] != None and self.right[i] != None:
                    self.rotateLeft(i)
                    self.rotateRight(i)

                  
                  
                  
                  
                  

                  
                  
                  

    def rotateRight(self, u):
          
              
              
              
          
          
              
          
          
    
    def rotateLeft(self, u):
          
              
              
              
          
          
              
          
          

    def search(self, l, r):
          
        while i != None:
                return True
                  
                  
        return False

import sys
def input():
    return sys.stdin.readline().strip()

def order(a):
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
        

        alp[order(s[b])].remove(b)
        alp[order(c)].add(b)
          

            
          
        for i in alp:
                  
        ans.append(num)

for i in ans:
    print(i)