import heapq

class Heapq():
    def __init__(self,arr):
        self.que=[]
        for a in arr:
            self.que.append(-a)
        heapq.heapify(self.que)

    def pop(self):
        return -heapq.heappop(self.que)

    def push(self,a):
        heapq.heappush(self.que,-a)

    def top(self):
        return -self.que[0]

#####segfunc#####
def segfunc(x, y):
    return min(x,y)
#################

#####ide_ele#####
ide_ele = 10**15
#################

class SegTree:
    def __init__(self, init_val, segfunc, ide_ele):
        n = len(init_val)
        self.segfunc = segfunc
        self.ide_ele = ide_ele
        self.num = 1 << (n - 1).bit_length()
        self.tree = [ide_ele] * 2 * self.num

        for i in range(n):
            self.tree[self.num + i] = init_val[i]

        for i in range(self.num - 1, 0, -1):
            self.tree[i] = self.segfunc(self.tree[2 * i], self.tree[2 * i + 1])

    def update(self, k, x):
        k += self.num
        self.tree[k] = x
        while k > 1:
            self.tree[k >> 1] = self.segfunc(self.tree[k], self.tree[k ^ 1])
            k >>= 1

    def query(self, l, r):
        res = self.ide_ele

        l += self.num
        r += self.num
        while l < r:
                res = self.segfunc(res, self.tree[l])
                l += 1
                res = self.segfunc(res, self.tree[r - 1])
            l >>= 1
            r >>= 1
        return res

import sys

input=sys.stdin.readline

N=int(input())
beam=[tuple(map(int,input().split())) for i in range(N)]
beam.sort(key=lambda x:x[1])
data=[min(0,beam[i][0]-beam[i][1]) for i in range(N)]
for i in range(N-2,-1,-1):
    data[i]+=data[i+1]

cummin=[beam[i][1] for i in range(N)]
for i in range(N):
        cummin[i]=10**10

for i in range(N-2,-1,-1):
    cummin[i]=min(cummin[i],cummin[i+1])

def cond(m):
            return True
            return False

    que=Heapq([])
    cnt=0
    S=0
    for i in range(N-1):
            test=que.top()
                que.pop()
                que.push(beam[i][0])
                S+=beam[i][0]-test
            que.push(beam[i][0])
            S+=beam[i][0]
            cnt+=1
            test=S+data[i+1]
                return True
    return False

start=0
end=N
while end-start>1:
    test=(end+start)//2
        start=test
        end=test

    exit(print(0,1))

m=start
ans=[0,1]
que=Heapq([])
cnt=0
S=0
    for i in range(N-1):
        [MASK]
            test=S+data[i+1]
            B=cummin[i+1]
                t=abs(test)
                    ans=[t,B]

    start=[-1]*N
    end=[-1]*N
    que=[]
    trash=[]
    cnt=0
    S=0
    data1=[ide_ele]*N
    data2=[ide_ele]*N
    for i in range(N):
            val,id=que[0]
            val=-val
                heapq.heappop(que)
                heapq.heappush(trash,val)
                end[id]=i-1
                heapq.heappush(que,(-beam[i][0],i))
                start[i]=i
                S+=beam[i][0]-val
                heapq.heappush(trash,beam[i][0])
            heapq.heappush(que,(-beam[i][0],i))
            start[i]=i
            S+=beam[i][0]
            cnt+=1
                data1[i]=S+data[i+1]
                    data2[i]=S+data[i+1]+trash[0]
                    data2[i]=S+data[i+1]
                data1[i]=S
                data2[i]=S+trash[0]
    for i in range(N):
            end[i]=N-1

    Seg1=SegTree(data1,segfunc,ide_ele)
    Seg2=SegTree(data2,segfunc,ide_ele)
    for i in range(m):
            temp=Seg1.query(m,N)
            temp+=beam[i][0]-beam[i][1]
                temp=abs(temp)
                B=beam[i][1]
                    ans=[t,B]
            L,R=m,end[i]
            temp=Seg2.query(L,R+1)-beam[i][0]
            temp+=beam[i][0]-beam[i][1]
                temp=abs(temp)
                B=beam[i][1]
                    ans=[t,B]
            temp=Seg1.query(R+1,N)
            temp+=beam[i][0]-beam[i][1]
                temp=abs(temp)
                B=beam[i][1]
                    ans=[t,B]
    for i in range(m,N):
                temp=Seg1.query(i,N)
                temp+=beam[i][0]-beam[i][1]
                    temp=abs(temp)
                    B=beam[i][1]
                        ans=[t,B]
                L=start[i]
                R=end[i]
                temp=Seg2.query(L,R+1)-beam[i][0]
                temp+=beam[i][0]-beam[i][1]
                    temp=abs(temp)
                    B=beam[i][1]
                        ans=[t,B]
                temp=Seg1.query(R+1,N)
                temp+=beam[i][0]-beam[i][1]
                    temp=abs(temp)
                    B=beam[i][1]
                        ans=[t,B]
                temp=Seg1.query(m-1,N)
                temp+=beam[i][0]-beam[i][1]
                    temp=abs(temp)
                    B=beam[i][1]
                        ans=[t,B]
                    L=start[i]
                    R=end[i]
                    temp=Seg2.query(L,R+1)-beam[i][0]
                    temp+=beam[i][0]-beam[i][1]
                        temp=abs(temp)
                        B=beam[i][1]
                            ans=[t,B]
                    temp=min(Seg1.query(R+1,N),Seg1.query(m-1,L))
                    temp+=beam[i][0]-beam[i][1]
                        temp=abs(temp)
                        B=beam[i][1]
                            ans=[t,B]
    for i in range(N):
        test=data[i]
        B=cummin[i]
            t=abs(test)
                ans=[t,B]
    M=min(data)
    for i in range(N):
            temp=M+beam[i][0]-beam[i][1]
                temp=abs(temp)
                B=beam[i][1]
                    ans=[t,B]

p,q=ans
res=[q*m+p,N*q]
from math import gcd
g=gcd(res[0],res[1])
print(res[0]//g,res[1]//g)