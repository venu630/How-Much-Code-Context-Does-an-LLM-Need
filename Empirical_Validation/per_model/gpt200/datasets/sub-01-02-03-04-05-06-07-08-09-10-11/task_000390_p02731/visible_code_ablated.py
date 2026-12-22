     
         
    
                
        
     
            r.append(p)
     
     
                divisors.append(i)
                divisors.extend([i,])
     
    
             
        
            
            
        
    
            
            
         
         
    
    
            
        
        
     
     
    
         
        
    
        
        
        
     
     
    
    lis.append(u)
            
     
    
            
            cnc.append(dfs(i,tmp))
     
    
    q.append(s)
    
        
                q.append(v)
                
                
        
    bfs(s,prev)
    
    
        res.append(at)
        
    res.reverse()
         
         
  
 
 
 
 

 
 
 
	
		
		
		    
		    
					
							
					
					self.buffer.seek(0,2),,self.buffer.seek(ptr)
			
			 
					
					  
					
					self.buffer.seek(0,2),,self.buffer.seek(ptr)
			
			 
					
					self.buffer.truncate(0),self.buffer.seek(0)
			
			
			
			 
			
			

'''def isPalindrome(s):
    return s==s[::-1]
for _ in range(ii()):
    s=input()
    n=len(s)
    d=ddl()
    for i in range(n):
        d[s[i]].append(i)
    a=''
    idx=-1
    for i in range(len(s)):
        if s[i]==s[n-1-i]:
            a+=s[i]
        else:
            idx=i
            break
    if idx==-1:
        print(s)
        continue
    idx2,idx3=-1,-1
    ch1,ch2=s[idx],s[n-idx-1]
    f1,f2=False,False
    if len(d[ch1])>1:
        for i in range(1,len(d[ch1])-1):
            if d[ch1][i+1]
    if idx2!=-1:
        f1=isPalindrome(s[idx:idx2+1])
    if idx3!=-1:
        f2=isPalindrome(s[idx3:n-idx])
    l1,l2=idx2-idx+1,n-idx-idx3
    if f1 and f2 and l1>=l2:
        print(a+s[idx:idx2+1]+a[::-1])
    elif f1 and f2 and l1<l2:
        print(a+s[idx3:n-idx]+a[::-1])
    elif f1:
        print(a+s[idx:idx2+1]+a[::-1])
    elif f2:
        print(a+s[idx3:n-idx]+a[::-1])
    else:
        print(a+s[idx]+a[::-1])'''
[MASK]
