        
        for a in arr:
            self.que.append()
        heapq.heapify(self.que)
        
        heapq.heappush(self.que,)
        
     
ide_ele = 10**15
        
        
        
         
         
        for i in range(n):
            
        for i in range(self.num - 1, 0, -1):
            
        
        
        while k > 1:
            
            
        
        
        
        while l < r:
                
                
                
            
            
         
input=sys.stdin.readline
N=int(input())
beam=[tuple(map(int,input().split()))for i in range(N)]
beam.sort(key=lambda x:x[1])
data=[min(0,beam[i][0]-beam[i][1]) for i in range(N)]
for i in range(N-2,-1,-1):
    
cummin=[beam[i][1] for i in range(N)]
for i in range(N):
        
for i in range(N-2,-1,-1):
    
             
             
    
    
    
    for i in range(N-1):
            
                que.pop()
                que.push(beam[i][0])
                
            que.push(beam[i][0])
            
            
            
                 
     
start=0
end=N
while end-start>1:
    
        
        
    exit(print(0,1))
m=start
ans=[0,1]
que=Heapq([])
cnt=0
S=0
    for i in range(N-1):
        [MASK]
            
            
                
                    
    
    
    
    
    
    
    
    
    for i in range(N):
            
            
                heapq.heappop(que)
                heapq.heappush(trash,val)
                
                heapq.heappush(que,(,i))
                
                
                heapq.heappush(trash,beam[i][0])
            heapq.heappush(que,(,i))
            
            
            
                
                    
                    
                
                
    for i in range(N):
            
    
    
    for i in range(m):
            
            
                
                
                    
            
            
            
                
                
                    
            
            
                
                
                    
    for i in range(m,N):
                
                
                    
                    
                        
                
                
                
                
                    
                    
                        
                
                
                    
                    
                        
                
                
                    
                    
                        
                    
                    
                    
                    
                        
                        
                            
                    
                    
                        
                        
                            
    for i in range(N):
        
        
            
                
    
    for i in range(N):
            
                
                
                    
p,q=ans
res=[q*m+p,N*q]
g=gcd(res[0],res[1])
print(res[0]//g,res[1]//g)