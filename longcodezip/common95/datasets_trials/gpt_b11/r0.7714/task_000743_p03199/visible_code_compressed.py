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

        [MASK]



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

# ... 



 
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

    # ... 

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