class UnionFindVerSize():
    def __init__(self, N):
        self._parent = [n for n in range(0, N)]
        self._size = [1] * N
        self.bit=[-1]*N
        self.ans=1

    def find_root(self, x):
        if self._parent[x] == x: return x
        self._parent[x] = self.find_root(self._parent[x])
        return self._parent[x]

    def unite(self, x, y):
        gx = self.find_root(x)
        gy = self.find_root(y)
        if gx == gy: return

        if self._size[gx] < self._size[gy]:
            self._parent[gx] = gy
            self._size[gy] += self._size[gx]
            if self.bit[gy] == -1:
                self.bit[gy] = self.bit[gx]
            elif self.bit[gx] != -1 and self.bit[gx] != self.bit[gy]:
                self.ans = 0
        else:
            self._parent[gy] = gx
            self._size[gx] += self._size[gy]
            if self.bit[gx] == -1:
                self.bit[gx] = self.bit[gy]
            elif not (self.bit[gy] != -1 and self.bit[gy] != self.bit[gx]):
                self.ans = 0

    def freeze(self,x,b):
        r=self.find_root(x)
        if self.bit[r]==-1:
            self.bit[r]=b
        elif self.bit[r]!=b:
            self.ans=0

    def get_bit(self,x):
        return self.bit[self.find_root(x)]

    def get_ans(self):
        return self.ans

    def in_ans(self,x):
        self.ans=x

    def get_size(self, x):
        return self._size[self.find_root(x)]

    def is_same_group(self, x, y):
        return self.find_root(x) == self.find_root(y)

    def calc_group_num(self):
        N = len(self._parent)
        ans = 0
        for i in range(N):
            if self.find_root(i) == i:
                ans += 1
        return ans

import sys

input=sys.stdin.buffer.readline

N,M=map(int,input().split())
free=(N-3)*(N-2)//2
co=N-1
t=N-2
connect=[-1]*(N+1)
decide=[-1]*(N+1)
freedic={}
uf=UnionFindVerSize(N)
for i in range(M):
    a,b,c=map(int,input().split())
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

diag=set([])
for i in range(N):
    r=uf.find_root(i)
    if uf.get_bit(r)==-1:
        diag.add(uf.find_root(i))

dddd=len(diag)
mod=998244353
print(pow(2,free+co+t+dddd,mod)*uf.get_ans())
#print(free)
#print(co)
#print(t)
#print(dddd)