
n=int()
a=list(map(int,.split()))
b=list(map(int,.split()))

class Seg_min():
    def __init__(self,x):
        
        

        

        
         

            
            

    def update(self,i,x):
        
        
            
            

    def query(self,i,j):
        
        if i>=j:
            return res
        
        
        [MASK]
        return res


class Seg_max():
    def __init__(self,x):
        
        

        

        
         

            
            

    def update(self,i,x):
        
        
            
            

    def query(self,i,j):
        
        if i>=j:
            return res
        
        
            if(i==j):
                
                break
            if(i&1):
                
                
            if(not j&1):
                
                
            
            
        return res

max_ind = 0
max_num = -1
    if(i > max_num):
        
        

a = a[max_ind:] + a[:max_ind]
b = b[max_ind:] + b[:max_ind]

order = [(i,ind) for ind,i in enumerate(a)]
order.sort(reverse=True)

cs1_l = [0] * (n)
cs2_l = [0] * (n)
cs1_r = [0] * (n+1)
cs2_r = [0] * (n+1)

    
    

    
    

a.append(a[0])
b.append(b[0])

seg_left = Seg_max( [0]*(n+1) )
seg_right = Seg_min( [n]*(n+1) )

end = [0] * (n+1)
end[0] = 1
end[-1] = 1

def calc_ex(ind):
    
    

    
    
    
     
    

     
    

    

    return ex,div


    if(ind==0):
        continue

    
    if(ai*div > ex):
        
        seg_left.update(ind,ind)
        seg_right.update(ind,ind)

ans = [0] * (n)
    if(flag==1):
         
    else:
        
         

lcm = 1
     

ans_num = 0
    

