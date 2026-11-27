import heapq
def dijkstra(v,s,path):
      

          
      

      
    heapq.heapify(q)

    [MASK]
    return d

def path_recovery(e,d,path):
      
      
    while a!=0:
        for i in range(len(path[e])):
            if d[path[e][i][1]]+path[e][i][0]==a:
                route.append(path[e][i][1])
                  
                  
                break
    route.reverse()
    return route

class UnionFind:
    def __init__(self, n):
            
            

    def find(self, x):
        if self.par[x] < 0:
            return x
        else:
              
            return self.par[x]

    def unite(self, x, y):
          
          
        if x != y:
            if self.rank[x] < self.rank[y]:
                  
            if self.rank[x] == self.rank[y]:
                  
              
              

    def same(self, x, y):
        return self.find(x) == self.find(y)

    def size(self, x):
        return -self.par[self.find(x)]

n = int(input())

l = [[] for i in range(n)]
for i in range(n-1):
       input()
    l[].append([1,])
    l[].append([1,])

d = dijkstra(n,0,l)

p = path_recovery(n-1,d,l)

x = p[(len(p)-1)//2]
y = p[(len(p)-1)//2+1]

for i in range(len(l[x])):
    if l[x][i][1]==y:
        l[x].pop(i)
        break
for i in range(len(l[y])):
    if l[y][i][1]==x:
        l[y].pop(i)
        break

u = UnionFind(n)

for i in range(len(l)):
    for j in range(len(l[i])):
        u.unite(i,l[i][j][1])


if u.size(0)>u.size(n-1):
    print('Fennec')
else:
    print('Snuke')