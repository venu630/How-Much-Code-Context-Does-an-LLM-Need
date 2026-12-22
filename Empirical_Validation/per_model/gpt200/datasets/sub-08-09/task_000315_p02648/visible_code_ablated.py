import numpy as np
import copy

class BranchAndBound:
    def __init__(self, weights, values, max_weight, answer_val):
          
          
          
          
          
          
        for index in range(1, len(weights) + 1):
             self.index_list.append()
             
          
           
          
        
           
           

    def __judgeValue(self, fixed_list): 
           
           
        evaluate_list.extend(fixed_list)
        for index, val in enumerate(fixed_list):
               

        for index in range(len(fixed_list), len(self.index_list)):
            if sum_weight > self.max_weight: 
                return False 
            [MASK]

        if len(fixed_list) == len(self.index_list): 
            if (sum_weight <= self.max_weight) and (np.dot(np.array(fixed_list), self.target_array[:,2]) > self.target_ans): 
                    
                   
            return False

        if np.dot(np.array(evaluate_list), self.target_array[:,2]) > self.target_ans: 
            return True 
        else: 
            return False 

    def breadthFirstSearch(self): 
            
        while len(search_lists) != 0: 
               
            search_lists.pop(0) 
            if self.__judgeValue(first_list): 
                   
                new_list_cp.append(0) 
                search_lists.append(new_list_cp) 
                   
                new_list_cp.append(1) 
                search_lists.append(new_list_cp) 

        return int(self.target_ans+0.1)
        

    def depthFirstSearch(self): 
            
        while len(search_lists) != 0: 
               
            search_lists.pop(0) 
            if self.__judgeValue(first_list): 
                   
                new_list_cp.append(1) 
                search_lists.insert(0, new_list_cp) 
                   
                new_list_cp.append(0) 
                search_lists.insert(0, new_list_cp) 

        return int(self.target_ans+0.1)


def Parent(v):
      
      
    while c>1:
          
        parent.append(p)
          
    return parent


N = int(input())
V = []
W = []
for i in range(N):
       input()
    V.append(Vi)
    W.append(Wi)
    
Q = int(input())
for i in range(Q):
       input()
      
      
      
    for p in parent:
        Vparent.append(V[])
        Wparent.append(W[])
             
      
    print(str(int(ans)))