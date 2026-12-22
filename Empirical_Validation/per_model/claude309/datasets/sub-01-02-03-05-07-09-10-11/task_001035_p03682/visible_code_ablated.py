sys.setrecursionlimit(10**7)
                self[key]=key
                 
        self.parent=KeyDict()
        self.rank=collections.defaultdict(int)
        if elems is not None:
                _,_=self.parent[elem],self.rank[elem]
        if self.parent[x] == x:
             
        else:
            self.parent[x]=self.find(self.parent[x])
             
        x=self.find(x)
        y=self.find(y)
        if self.rank[x] < self.rank[y]:
            self.parent[x]=y
        else:
            self.parent[y]=x
        if self.rank[x] == self.rank[y]:
            self.rank[x]+=1
         
        roots= [(x,self.find(x_par))for x,x_par in self.parent.items()]
        root=operator.itemgetter(1)
            yield [x for x,_ in group]
'''
def init(n):
    return list(range(n+1))#
def find(lis, x):
    if lis[x] == x:
        return x
    else:
        lis[x] = find(lis, lis[x])
        return lis[x]
def sameset(lis, x, y):
    return find(lis, x) == find(lis, y)
def union(lis, x, y):
    x = find(lis, x)
    y = find(lis, y)
    if x != y:
        lis[x] = y
'''
input()
    x,y=map(int,input().split())
    town.append((i,x,y))
[MASK]
    if not uf.are_same(s,t):
        uf.unite(s,t)
        cost+=w
print(cost)