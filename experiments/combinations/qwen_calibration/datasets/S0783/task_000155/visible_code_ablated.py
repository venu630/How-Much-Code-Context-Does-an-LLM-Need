                self[key] = key
                return key
        self.parent = KeyDict()
        self.rank = defaultdict(int)
        self.weight = defaultdict(int)
            return x
            y = self.find(self.parent[x])           
            self.weight[x] += self.weight[self.parent[x]]   
            self.parent[x] = y      
            return self.parent[x]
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
        return 0
        return self.find(x) == self.find(y)
  input()
   input()
    h = (p-1)//n
    w = (p-1)%n
    return h,w
    return h * n + w + 1
for i in range(n):
    x = min(i,n-1-i)
    for j in range(n):
        y = min(j,n-1-j)
        fs[i][j] = min(x,y)
for i in range(1,n**2+1):
    h,w = hw(i)
    dists[i] = fs[h][w]
for p in Ps:
    h,w = hw(p) 
    a = dists[p]
    for dh,dw in mvs:   
        [MASK]
    ans += a
print(ans)