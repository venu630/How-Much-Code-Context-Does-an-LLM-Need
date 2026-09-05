import heapq

class Heapq():
    def __init__(self,arr):
        
            self.que.append()
        heapq.heapify(self.que)

    def pop(self):
        return-heapq.heappop(self.que)

    def push(self,a):
        heapq.heappush(self.que,)

    def top(self):
        return-self.que[0]

#####segfunc#####
def segfunc(x, y):
    return min(x,y)
#################

#####ide_ele#####
ide_ele = 10**15
#################

class SegTree:
    def __init__(self, init_val, segfunc, ide_ele):
        
        
        
         
         

            

            

    def update(self, k, x):
        
        
            
            

    def query(self, l, r):
        

        
        
            if l & 1:
                
                
            if r & 1:
                
            
            
        return res

import sys

input=sys.stdin.readline

N=int(input())
beam=[tuple(map(int,input().split()))for i in range(N)]
beam.sort(key=lambda x:x[1])
data=[min(0,beam[i][0]-beam[i][1]) for i in range(N)]
    

cummin=[beam[i][1] for i in range(N)]
    if beam[i][0]-beam[i][1]>0:
        

    

def cond(m):
    if m==0:
        if data[0]<=0:
            return True
        else:
            return False

    
    
    
        if cnt==m:
            
            if beam[i][0]<test:
                que.pop()
                que.push(beam[i][0])
                
        else:
            que.push(beam[i][0])
            
            
        if cnt==m:
            
            if test<=0:
                return True
    return False

start=0
end=N
    
    if cond(test):
        
    else:
        

if not cond(0):
    exit(print(0,1))

m=start
ans=[0,1]
que=Heapq([])
cnt=0
S=0
if m!=0:
        [MASK]
        if cnt==m:
            
            
            if test<=0:
                
                if B*ans[0]<ans[1]*t:
                    

    
    
    
    
    
    
    
    
        if cnt==m:
            
            
            if val>beam[i][0]:
                heapq.heappop(que)
                heapq.heappush(trash,val)
                
                heapq.heappush(que,(,i))
                
                
            else:
                heapq.heappush(trash,beam[i][0])
        else:
            heapq.heappush(que,(,i))
            
            
            
        if cnt==m:
            if i!=N-1:
                
                if trash:
                    
                else:
                    
            else:
                
                
        if start[i]!=-1 and end[i]==-1:
            

    
    
        if end[i]==m-1:
            
            
            if temp<=0:
                
                
                if B*ans[0]<ans[1]*temp:
                    
        else:
            
            
            
            if temp<=0:
                
                
                if B*ans[0]<ans[1]*temp:
                    
            
            
            if temp<=0:
                
                
                if B*ans[0]<ans[1]*temp:
                    
        if beam[i][0]-beam[i][1]<=0 and 1:
            if start[i]==-1:
                
                
                if temp<=0:
                    
                    
                    if B*ans[0]<ans[1]*temp:
                        
            elif 1:
                
                
                
                
                if temp<=0:
                    
                    
                    if B*ans[0]<ans[1]*temp:
                        
                
                
                if temp<=0:
                    
                    
                    if B*ans[0]<ans[1]*temp:
                        
        else:
            if start[i]==-1 and 1:
                
                
                if temp<=0:
                    
                    
                    if B*ans[0]<ans[1]*temp:
                        
            else:
                if 1:
                    
                    
                    
                    
                    if temp<=0:
                        
                        
                        if B*ans[0]<ans[1]*temp:
                            
                    
                    
                    if temp<=0:
                        
                        
                        if B*ans[0]<ans[1]*temp:
                            
else:
        
        
        if test<=0:
            
            if B*ans[0]<ans[1]*t:
                
    
        if beam[i][0]-beam[i][1]>0:
            
            if temp<=0:
                
                
                if B*ans[0]<ans[1]*temp:
                    

p,q=ans
res=[q*m+p,N*q]
from math import gcd
g=gcd(res[0],res[1])
print(res[0]//g,res[1]//g)