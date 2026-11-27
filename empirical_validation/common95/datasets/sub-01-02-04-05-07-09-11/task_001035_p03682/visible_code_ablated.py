sys.setrecursionlimit(10**7)



class UnionFind:
    def __init__(self, elems=None):
        class KeyDict(dict):
            def __missing__(self, key):
                self[key]=key
                 

        self.parent=KeyDict()
        self.rank=collections.defaultdict(int)

                _,_=self.parent[elem],self.rank[elem]

    def find(self, x):
             
            self.parent[x]=self.find(self.parent[x])
             

    def unite(self, x, y):
        x=self.find(x)
        y=self.find(y)
            self.parent[x]=y
            self.parent[y]=x
            self.rank[x]+=1

    def are_same(self, x, y):
         

    def grouper(self):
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


        uf.unite(s,t)
        cost+=w
print(cost)