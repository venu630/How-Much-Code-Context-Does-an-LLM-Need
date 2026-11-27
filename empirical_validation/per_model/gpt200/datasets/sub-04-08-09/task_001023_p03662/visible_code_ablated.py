import heapq
def dijkstra(v,s,path):
      

          
      

      
    heapq.heapify(q)

    [MASK]
    return d

def path_recovery(e,d,path):
      
      
    while a!=0:
        for i in range(len(path[e])):
                route.append(path[e][i][1])
                  
                  
                break
    route.reverse()
    return route

class UnionFind:
    def __init__(self, n):
            
            

    def find(self, x):
            return x
              
            return self.par[x]

    def unite(self, x, y):
          
          
                  
                  
              
              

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
        l[x].pop(i)
        break
for i in range(len(l[y])):
        l[y].pop(i)
        break

u = UnionFind(n)

for i in range(len(l)):
    for j in range(len(l[i])):
        u.unite(i,l[i][j][1])


    print('Fennec')
    print('Snuke')