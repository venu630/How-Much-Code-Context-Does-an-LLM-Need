sys.setrecursionlimit()
                
                 
        
        
                
             
            
             
        
        
            
            
            
         
            
        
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

    
    town.append((i,x,y))
[MASK]
        uf.unite(s,t)
        
