class BalancingTree:
    def __init__(self, n):
          
        
           
        

    def debug(self):
        def debug_info(nd_):
            return (nd_.value,(nd_.value - 1)>>self.id_size, nd_.pivot , nd_.left.value - 1 if nd_.left else -1, nd_.right.value - 1 if nd_.right else -1,nd_.cnt)

        def debug_node(nd):
              
            if nd.left:
                  
            if nd.value: re.append(debug_info(nd))
            if nd.right:
                  
            return re
        print("Debug - root =", self.root.value - 1, debug_node(self.root)[:50])

    def rebuild(self,v):
        
        #print("rebuild:",self.id_size)
         
        
        for val in self.val_dic:
            
            
            for j in range(cnt):
                self.append(val)
        self.append(v)

    def append(self,v):
        if v not in self.val_dic:
            
        
        if id>=2**self.id_size:
            self.rebuild(v)
        else:
            
            
            self._append(V)

    def _append(self, v):
          
          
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

    def kth(self,k):
        
        
        [MASK]

    def kth_sum(self,k):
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

    def kth_sum_big(self,k):
        
        if self.size>k:
            
            return res_sum
        else:
            raise IndexError("BalancingTree doesn't hold kth number")

    def leftmost(self, nd):
        while nd.left:
            
        return nd

    def rightmost(self, nd):
        while nd.right:
            
        return nd

    def find_l(self, v):
          
          
          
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

    def find_r(self, v):
          
          
          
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
    def max(self):
        if self.size:
            return self.find_l((1<<(self.N+self.id_size))-1)
        return 0

    @property
    def min(self):
        if self.size:
            return self.find_r(-1)
        return 0

    @property
    def sum(self):
        return self.root.sum-((self.root.value-1)>>self.id_size)

    @property
    def size(self):
        return self.root.cnt-1

    def delete(self,v):
        
        if id==-1:
            raise IndexError("You are an idiot")
        
        self._delete(V)
        

    def _delete(self, v, nd = None, prev = None):
          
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


    def __contains__(self, v: int) -> bool:
        return self.find_r(v - 1) == v

    def __len__(self):
        return self.size

    class node:
        def __init__(self, v, p, m):
              
              
              
              
            
            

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