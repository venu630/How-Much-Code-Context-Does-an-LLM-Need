        self.n=n
        self.tree= [[]for _ in range(n)]
            self.tree[e[0]-1].append(e[1]-1)
            self.tree[e[1]-1].append(e[0]-1)
        self.root=root
        self.parent= [None for _ in range(self.n)]
        self.parent[root]=-1
        self.depth= [None for _ in range(self.n)]
        self.depth[root]=0
        self.order= []
        self.order.append(root)
        self.size= [1for _ in range(self.n)]
        stack= [root]
            node=stack.pop()
                if self.parent[adj] is None:
                    self.parent[adj]=node
                    self.depth[adj]=self.depth[node]+1
                    self.order.append(adj)
                    stack.append(adj)
                if self.parent[node] == adj:
                    
                self.size[node]+=self.size[adj]
        self.order= [None for _ in range(self.n)]
        self.head= [None for _ in range(self.n)]
        self.head[self.root]=self.root
        self.next= [None for _ in range(self.n)]
        stack= [self.root]
        order=0
        [MASK]
        res= []
            if self.order[u] > self.order[v]: u,v=v,u
            if self.head[u] != self.head[v]:
                res.append((self.order[self.head[v]],self.order[v]+1))
                v=self.parent[self.head[v]]
            else:
                res.append((self.order[u]+edge,self.order[v]+1))
                 
         
            if self.order[u] > self.order[v]: u,v=v,u
            if self.head[u] != self.head[v]:
                v=self.parent[self.head[v]]
            else:
                 

        self.n=n
        self.tree= [0for _ in range(n+1)]
        res=0
            res+=self.tree[idx]
            idx-=idx&-idx
         
            self.tree[idx]+=x
            idx+=idx&-idx
        if x <= 0:  
        res,tmp=0,2**((self.n).bit_length()-1)
            if res + tmp <= self.n and self.tree[res + tmp] < x:
                x-=self.tree[res+tmp]
                res+=tmp
            tmp>>=1
         
        self.bit1=BinaryIndexedTree(n)
        self.bit2=BinaryIndexedTree(n)
        self.bit1.add(lt,-x* (lt-1))
        self.bit1.add(rt,x* (rt-1))
        self.bit2.add(lt,x)
        self.bit2.add(rt,-x)
        rsum=self.bit2.sum(rt-1)* (rt-1)+self.bit1.sum(rt-1)
        lsum=self.bit2.sum(lt-1)* (lt-1)+self.bit1.sum(lt-1)
         
input()
    k,*c=map(int,input().split())
        E.append((i+1,c[j]+1))
t.setroot(0)
t.heavylight_decomposition()
input()
    q,*p=map(int,input().split())
    if q == 0:
        v,w=p
            r.add(lt,rt,w)
    else:
        s=0
        u,=p
            s+=r.sum(lt,rt)
        res.append(s)
print('\n'.join(map(str, res)))