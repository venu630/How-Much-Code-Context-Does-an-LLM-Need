n=int(input())
a=list(map(int,input().split()))
b=list(map(int,input().split()))
        
        
        
        
         
        for i,num in enumerate(x, self.num_max):
            
        for i in range(self.num_max-1,0,-1):
            
        
        
        while(i>0):
            
            
        
             
        
        
        [MASK]
         
        
        
        
        
         
        for i,num in enumerate(x, self.num_max):
            
        for i in range(self.num_max-1,0,-1):
            
        
        
        while(i>0):
            
            
        
             
        
        
        while(i<=j):
                
                
                
                
                
                
            
            
         
max_ind = 0
max_num = -1
for ind,i in enumerate(a):
        
        
a = a[max_ind:] + a[:max_ind]
b = b[max_ind:] + b[:max_ind]
order = [(i,ind) for ind,i in enumerate(a)]
order.sort(reverse=True)
cs1_l = [0] * (n)
cs2_l = [0] * (n)
cs1_r = [0] * (n+1)
cs2_r = [0] * (n+1)
for i in range(1,n):
    
    
for i in range(1,n):
    
    
a.append(a[0])
b.append(b[0])
seg_left = Seg_max( [0]*(n+1) )
seg_right = Seg_min( [n]*(n+1) )
end = [0] * (n+1)
end[0] = 1
end[-1] = 1
    
    
    
    
    
     
    
     
    
    
     
for ai,ind in order:
        
    
        
        seg_left.update(ind,ind)
        seg_right.update(ind,ind)
ans = [0] * (n)
for ind,flag in enumerate(end[:-1]):
         
        
         
lcm = 1
for ex,div in ans:
     
ans_num = 0
for ex,div in ans:
    
print(ans_num/(lcm*n))