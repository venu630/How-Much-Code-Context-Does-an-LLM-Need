          
        
           
        

            return (nd_.value,(nd_.value - 1)>>self.id_size, nd_.pivot , nd_.left.value - 1 if nd_.left else -1, nd_.right.value - 1 if nd_.right else -1,nd_.cnt)

              
            if nd.left:
                  
            if nd.value: re.append(debug_info(nd))
            if nd.right:
                  
            return re
        print("Debug - root =", self.root.value - 1, debug_node(self.root)[:50])

        
         
        
        for val in self.val_dic:
            
            
            for j in range(cnt):
                self.append(val)
        self.append(v)

        if v not in self.val_dic:
            
        
        if id>=2**self.id_size:
            self.rebuild(v)
        else:
            
            
            self._append(V)

          
          
        while True:
            if v == nd.value:
                return 0
            else:
                
                
                      
                if mi < nd.pivot:
                      
                    if nd.left:
                          
                          
                    else:
                          
                             
                        break
                else:
                      
                    if nd.right:
                          
                          
                    else:
                          
                             
                        break

        
        
        [MASK]

        if k==-1:
            return 0
        
        
        
        while True:
            if nd.left:
                if nd.left.cnt<k:
                    
                    
                    if nd.right:
                        
                    else:
                        raise IndexError("BalancingTree doesn't hold kth number")
                elif nd.left.cnt==k:
                    
                    return res_sum
                else:
                    
            else:
                if k==0:
                    return res_sum+((nd.value-1)>>self.id_size)
                if nd.right:
                    
                    
                    
                else:
                    print(cnt,self.size,nd.value-1,nd.right)
                    self.debug()
                    raise IndexError("BalancingTree doesn't hold kth number")

        
        if self.size>k:
            
            return res_sum
        else:
            raise IndexError("BalancingTree doesn't hold kth number")

        while nd.left:
            
        return nd

        while nd.right:
            
        return nd

          
          
          
        if nd.value < v:   
        while True:
            if v <= nd.value:
                if nd.left:
                      
                else:
                    return (prev - 1)>>self.id_size
            else:
                  
                if nd.right:
                      
                else:
                    return (prev - 1)>>self.id_size

          
          
          
        if nd.value > v:   
        while True:
            if v < nd.value:
                  
                if nd.left:
                      
                else:
                    return (prev - 1)>>self.id_size
            else:
                if nd.right:
                      
                else:
                    return (prev - 1)>>self.id_size

    @property
        if self.size:
            return self.find_l((1<<(self.N+self.id_size))-1)
        return 0

    @property
        if self.size:
            return self.find_r(-1)
        return 0

    @property
        return self.root.sum-((self.root.value-1)>>self.id_size)

    @property
        return self.root.cnt-1

        
        if id==-1:
            raise IndexError("You are an idiot")
        
        self._delete(V)
        

          
        if not nd:   
        if not prev:   
        while v != nd.value:
              
            
            
            if v <= nd.value:
                if nd.left:
                      
                else:
                    return
            else:
                if nd.right:
                      
                else:
                    return
        
        
        if (not nd.left) and (not nd.right):
            if not prev.left:
                
            elif not prev.right:
                
            else:
                if nd.pivot==prev.left.pivot:
                    
                else:
                    
        elif nd.right:
              
            self._delete(  , nd.right, nd)
        else:
              
            self._delete(  , nd.left, nd)


        return self.find_r(v - 1) == v

        return self.size

              
              
              
              
            
            

import sys

input=sys.stdin.readline

A=BalancingTree(31)
B=0
S=0

for _ in range(int(input())):
    input()
    if q[0]==1:
        
        A.append()
        
        
    else:
        
        
        
        
        print(mid,S-2*smallsum+B+(n%2)*mid)