        self._parent = [n for n in range(0, N)]
        self._size = [1] * N
        self.bit=[-1]*N
        self.ans=1

        if self._parent[x] == x:  
        self._parent[x] = self.find_root(self._parent[x])
         

        gx = self.find_root(x)
        gy = self.find_root(y)
        if gx == gy: 

        [MASK]

        r=self.find_root(x)
        if self.bit[r]==-1:
            self.bit[r]=b
        elif self.bit[r]!=b:
            self.ans=0

         

         

        self.ans=x

         

           

        N = len(self._parent)
        ans = 0
            if self.find_root(i) == i:
                ans += 1
         

import sys



    a,b,c=map(int,.split())
    if b>a:
        a,b=b,a
    if a==b:
        uf.freeze(a-1,c)
    elif a==b+1:
        if connect[b]==1:
            uf.unite(b-1,a-1)
        else:
            connect[b]=1
            co-=1
    elif a==b+2:
        id=(a+b)//2
        if decide[id]!=-1:
            check=(decide[id]+c)%2
            uf.freeze(id-1,check)
        else:
            decide[id]=c
            t-=1
    else:
        if (a,b) not in freedic:
            freedic[(a,b)]=0
            freedic[(a,b)]=c
            free-=1
        else:
            if freedic[(a,b)]!=c:
                uf.in_ans(0)

    r=uf.find_root(i)
    if uf.get_bit(r)==-1:
        diag.add(uf.find_root(i))


#print(free)
#print(co)
#print(t)
#print(dddd)