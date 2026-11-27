








import sys
sys.setrecursionlimit(1000000)

from collections import deque
        self.name=-1
        self.parent=-1
        self.child=[]
        self.counter=0
        
        
        
        return len(self.child)

    

    
    
        self.tree=[]
        self.node_n=n
            a=Node()
            a.name=i
            self.tree.append(a)
        self.edge=[]
            self.edge.append([int(j) for j in input().split()])
        copyedge=sorted(self.edge)
        checkedge=deque()
            first=self.tree[edge[0]-1]
            second=self.tree[edge[1]-1]
                first.child.append(second)
                second.parent=first
                second.child.append(first)
                first.parent=second
                checkedge.append(edge)
                
        [MASK]
     
        return self.tree[0]
    
        leaf=[]
                leaf.append(i)
        return leaf
    
    
        return self.tree[:]

    
    input()
    opelist.append([int(j) for j in input().split()])



    nodes[ope[0]-1].counter+=ope[1]

    


    children=node.child
            child.counter+=node.counter
            dpm(child)
            
dpm(node)

        print(nodes[i].counter)
        print(nodes[i].counter,end=(" "))