








import sys
sys.setrecursionlimit(1000000)

from collections import deque
class Node():
    def __init__(self):
        
        
        
        
        
        
        
    def childnum(self):
        return len(self.child)

    

class Tree():
    
    
    def __init__(self,n):
        
        
        for i in range(self.node_n):
            
            
            self.tree.append(a)
        
        for i in range(self.node_n-1):
            self.edge.append([int(j) for j in input().split()])
        
        
        for edge in copyedge:
            
            
            if first.parent!=-1 or first.name==0:
                first.child.append(second)
                
            elif second.parent!=-1:
                second.child.append(first)
                
            else:
                checkedge.append(edge)
                
        [MASK]
     
    def getroot(self):
        return self.tree[0]
    
    def getleaf(self):
        
        for i in self.tree:
            if i.child==[]:
                leaf.append(i)
        return leaf
    
    
    def gettree(self):
        return self.tree[:]

    
n,q=[int(i) for i in input().split()]
tree=Tree(n)
nodes=tree.tree
opelist=[]
for i in range(q):
    opelist.append([int(j) for j in input().split()])



for ope in opelist:
    

    

node=tree.getroot()

def dpm(node):
    
    if children!=[]:
        for child in children:
            
            dpm(child)
            
dpm(node)

for i in range(n):
    if i==n-1:
        print(nodes[i].counter)
    else:
        print(nodes[i].counter,end=(" "))