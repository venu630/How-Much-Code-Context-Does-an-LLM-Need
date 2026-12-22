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
            self.edge.append([int(j)for j in input().split()])
        copyedge=sorted(self.edge)
        checkedge=deque()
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
         
        leaf=[]
            if i.child==[]:
                leaf.append(i)
         
         
   input()
    opelist.append([int(j)for j in input().split()])
    nodes[ope[0]-1].counter+=ope[1]
    children=node.child
    if children!=[]:
            child.counter+=node.counter
            dpm(child)
dpm(node)
    if i==n-1:
        print(nodes[i].counter)
    else:
        print(nodes[i].counter,end=(" "))