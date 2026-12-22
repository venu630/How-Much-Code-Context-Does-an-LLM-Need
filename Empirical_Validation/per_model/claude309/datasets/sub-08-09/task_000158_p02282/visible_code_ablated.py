class Node:
      
      
      
    def is_leaf(self):
              
              
        return self.depth > 0 and d == 0
    def num_child(self):
              
              
        return d
    
    def __init__(self, id):
          
          
          
          
          
          
          
    def __str__(self):
              
              
              
              
          
        if self.depth > 0:    
        if d == 0 and self.depth > 0:   
          
        return 'node {0}: parent = {1}, sibling = {2}, degree = {3}, depth = {4}, height = {5}, {6}'.format(self.id, p, s, d, self.depth, h, typ)

def calc_cld_depth(nd):
    """?????????????????±???????¨??????????"""
    if nd.left:
            
        calc_cld_depth(nd.left)
    if nd.right:
            
        calc_cld_depth(nd.right)

def rec(preo, ino):
      
       
    for p in preo:
        if p in ino:
              
              
            break
    else:
        raise 
      
      
      
      
    if prlen == 1:
          
            
          
    if pllen == 1:
          
            
          
    if prlen > 1:
        for r in pright:
              
                
           
          
    if pllen > 1:
        for l in pleft:
              
                
           
          

    if prlen == 0:   
    if pllen == 0:   
    return proot

n = int(input())
nds = [Node(i+1) for i in range(n)] 
preo = [nds[int(i)-1] for i in input().split()]
ino = [nds[int(i)-1] for i in input().split()]
root = rec(preo, ino)
from collections import deque
dq = deque()
visited = [None]*n
cnt = 0
dq.append(root)
[MASK]

ss = ''
for v in visited:    
print(ss[1:])