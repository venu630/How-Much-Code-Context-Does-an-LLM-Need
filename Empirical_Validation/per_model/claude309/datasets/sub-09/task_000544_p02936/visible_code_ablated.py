








import sys
sys.setrecursionlimit(1000000)

from collections import deque
class Node():
    def __init__(self):
        self.name=-1
        self.parent=-1
        self.child=[]
        self.counter=0
        
        
        
    def childnum(self):
        return len(self.child)

    

class Tree():
    
    
    def __init__(self,n):
        self.tree=[]
        self.node_n=n
        for i in range(self.node_n):
            a=Node()
            a.name=i
            self.tree.append(a)
        self.edge=[]
        for i in range(self.node_n-1):
            self.edge.append([int(j) for j in input().split()])
        copyedge=sorted(self.edge)
        checkedge=deque()
        for edge in copyedge:
            first=self.tree[edge[0]-1]
            second=self.tree[edge[1]-1]
            if first.parent!=-1 or first.name==0:
                first.child.append(second)
                second.parent=first
            elif second.parent!=-1:
                second.child.append(first)
                first.parent=second
            else:
                checkedge.append(edge)
                
        [MASK]
     
    def getroot(self):
        return self.tree[0]
    
    def getleaf(self):
        leaf=[]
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
    nodes[ope[0]-1].counter+=ope[1]

    

node=tree.getroot()

def dpm(node):
    children=node.child
    if children!=[]:
        for child in children:
            child.counter+=node.counter
            dpm(child)
            
dpm(node)

for i in range(n):
    if i==n-1:
        print(nodes[i].counter)
    else:
        print(nodes[i].counter,end=(" "))