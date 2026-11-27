class UnionFindVerSize():
    def __init__(self, N):
        self._parent = [n for n in range(0, N)]
        self._size = [1] * N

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
        else:
            self._parent[gy] = gx
            self._size[gx] += self._size[gy]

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

mod = 10**9+7 #出力の制限
N = 2*10**5
g1 = [1, 1] # 元テーブル
g2 = [1, 1] #逆元テーブル
inverse = [0, 1] #逆元テーブル計算用テーブル

for i in range( 2, N + 1 ):
    g1.append( ( g1[-1] * i ) % mod )
    inverse.append( ( -inverse[mod % i] * (mod//i) ) % mod )
    g2.append( (g2[-1] * inverse[-1]) % mod )

import sys,bisect

input=sys.stdin.buffer.readline

N,X,Y=map(int,input().split())
cball=[[] for i in range(N)]
ball=[]
color=[-1]*N
for i in range(N):
    c,w=map(int,input().split())
    ball.append((w,c-1,i))
    cball[c-1].append((w,i))
    color[i]=c-1

for i in range(N):
    cball[i].sort()
ball.sort()

if N==1:
    print(1)
    exit()

cmin=[10**20 for i in range(N)]
for i in range(N):
    if cball[i]:
        cmin[i]=min(cball[i][j][0] for j in range(len(cball[i])))

_cmine1=[cmin[i] for i in range(N)]
_cmine2=[cmin[i] for i in range(N)]
for i in range(1,N):
    _cmine1[i]=min(_cmine1[i],_cmine1[i-1])
for i in range(N-2,-1,-1):
    _cmine2[i]=min(_cmine2[i],_cmine2[i+1])
cmine=[0]*N
cmine[0]=_cmine2[1]
cmine[-1]=_cmine1[N-2]
for i in range(1,N-1):
    cmine[i]=min(_cmine1[i-1],_cmine2[i+1])

uf=UnionFindVerSize(N)
for i in range(N):
    n=len(cball[i])
    for j in range(1,n):
        id=bisect.bisect_right(cball[i],(X-cball[i][j][0],10**20))
        if id!=0:
            num1=cball[i][id-1][1]
            num2=cball[i][j][1]
            uf.unite(num1,num2)
        if cball[i][j][0]+cmine[i]<=Y:
            num1=cball[i][j-1][1]
            num2=cball[i][j][1]
            uf.unite(num1,num2)



for i in range(N):
    w, c, idx = ball[i]
    # Check if this ball can be connected to any ball of different color with weight <= Y - w
    # We'll use two pointers or binary search on the sorted ball list
    # But note: we need to connect balls of different colors if their total weight <= Y
    # Since ball is sorted by weight, we can use two pointers from both ends
    pass

# Actually, the above loop is incomplete. Let's fix it properly.
# We need to connect balls of different colors if their total weight <= Y
# Since ball is sorted by weight, we can use two pointers technique

left = 0
right = N - 1
while left < right:
    w1, c1, idx1 = ball[left]
    w2, c2, idx2 = ball[right]
    if w1 + w2 <= Y and c1 != c2:
        uf.unite(idx1, idx2)
        left += 1
        right -= 1
    elif w1 + w2 <= Y and c1 == c2:
        # same color, but we already handle same color in the previous loop
        # so skip this case for cross-color connections
        left += 1
    else:
        if w1 + w2 > Y:
            if w1 <= w2:
                left += 1
            else:
                right -= 1

connect={}
for i in range(N):
    root=uf.find_root(i)
    if root not in connect:
        connect[root]=[]
    connect[root].append(i)

ans=1
for root in connect:
    cc={}
    for i in connect[root]:
        if color[i] not in cc:
            cc[color[i]]=0
        cc[color[i]]+=1
    size=len(connect[root])
    for C in cc:
        ans*=g2[cc[C]]
        ans%=mod
    ans*=g1[size]
    ans%=mod

print(ans)
