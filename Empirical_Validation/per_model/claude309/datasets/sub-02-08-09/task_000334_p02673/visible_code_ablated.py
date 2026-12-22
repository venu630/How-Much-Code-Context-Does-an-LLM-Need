from math import gcd

  input()
  input()
  input()

class Seg_min():
    def __init__(self,x):
          
          

          

         
          

        for i,num in enumerate(x, self.num_max):
              
        for i in range(self.num_max-1,0,-1):
                

    def update(self,i,x):
          
          
        while(i>0):
              
                

    def query(self,i,j):
          
        if i>=j:
            return res
          
           
        [MASK]
        return res


class Seg_max():
    def __init__(self,x):
            
          

          

         
          

        for i,num in enumerate(x, self.num_max):
              
        for i in range(self.num_max-1,0,-1):
                

    def update(self,i,x):
          
          
        while(i>0):
              
                

    def query(self,i,j):
          
        if i>=j:
            return res
          
           
        while(i<=j):
            if(i==j):
                  
                break
            if(i&1):
                  
                  
            if(not j&1):
                  
                  
              
              
        return res

for ind,i in enumerate(a):
    if(i > max_num):
          
          


order.sort(reverse=True)


for i in range(1,n):
        
        

for i in range(1,n):
        
        

a.append(a[0])
b.append(b[0])



def calc_ex(ind):
      
      

        
      
      
            
        

            
        

              

    return ex,div


for ai,ind in order:
    if(ind==0):
        continue

      
    if(ai*div > ex):
          
        seg_left.update(ind,ind)
        seg_right.update(ind,ind)

for ind,flag in enumerate(end[:-1]):
    if(flag==1):
          
    else:
          
          

for ex,div in ans:
      

for ex,div in ans:
      

print(ans_num/(lcm*n))