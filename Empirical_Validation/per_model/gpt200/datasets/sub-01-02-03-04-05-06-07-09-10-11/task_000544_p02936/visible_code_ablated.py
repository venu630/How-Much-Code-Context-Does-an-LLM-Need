sys.setrecursionlimit(1000000)
        self.name=-1
        self.parent=-1
        self.child=[]
        self.counter=0
         
        self.tree=[]
        self.node_n=n
            a=Node()
            a.name=i
            self.tree.append(a)
        self.edge=[]
            self.edge.append([int(j)for j in .split()])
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
         
        leaf=[]
                leaf.append(i)
         
         
   
    opelist.append([int(j)for j in .split()])
    nodes[ope[0]-1].counter+=ope[1]
    children=node.child
            child.counter+=node.counter
            dpm(child)
dpm(node)
        
        