from collections import defaultdict
                self[key] = key
                 
        self.parent = KeyDict()
        self.rank = defaultdict(int)
        self.weight = defaultdict(int)

             
            y = self.find(self.parent[x])           
            self.weight[x] += self.weight[self.parent[x]]   
            self.parent[x] = y      
             

        x = self.find(x)
        y = self.find(y)
            self.parent[x] = y
            self.parent[y] = x
        
            self.rank[x] += 1

        px = self.find(x)
        py = self.find(y)
            self.parent[px] = py
            self.weight[px] = - w - self.weight[x] + self.weight[y]
            self.parent[py] = px
            self.weight[py] =  w + self.weight[x] - self.weight[y]
            self.rank[px] += 1
         

           
  input()
   input()
    h = (p-1)//n
    w = (p-1)%n
     

           

    x = min(i,n-1-i)
        y = min(j,n-1-j)
        fs[i][j] = min(x,y)



    h,w = hw(i)
    dists[i] = fs[h][w]

    h,w = hw(p) 
    a = dists[p]
        [MASK]
    ans += a
print(ans)