        self.weights=np.array(weights)
        self.values=np.array(values)
        self.max_weight=max_weight
        self.answer_val=answer_val
        self.evaluates=self.values/self.weights
        self.index_list= []
             self.index_list.append(int(index)-1)
        self.target_array=np.c_[self.evaluates,self.weights,self.values,np.array(self.answer_val)]
        self.target_array=self.target_array[np.argsort(self.target_array[:,0])[::-1],:]
        self.answer_val=self.target_array[:,3].tolist()
        self.target_array=self.target_array[:,:3]
        self.target_ans=np.dot(np.array(answer_val),values)
        self.index_list=np.argsort(self.target_array[:,0])[::-1]
    
        sum_weight=0
        evaluate_list= []
        evaluate_list.extend(fixed_list)
            sum_weight+=self.target_array[self.index_list[index],1]*val
            if sum_weight > self.max_weight: 
                 
            [MASK]
        if len(fixed_list) == len(self.index_list): 
            if (sum_weight <= self.max_weight) and (np.dot(np.array(fixed_list), self.target_array[:,2]) > self.target_ans): 
                self.target_ans=np.dot(np.array(fixed_list),self.target_array[:,2])
                self.answer_val=fixed_list
             
        if np.dot(np.array(evaluate_list), self.target_array[:,2]) > self.target_ans: 
             
        else: 
             
    
        search_lists= [[0], [1]]
        
            first_list=search_lists[0]
            search_lists.pop(0)
            if self.__judgeValue(first_list): 
                new_list_cp=copy.deepcopy(first_list)
                new_list_cp.append(0)
                search_lists.append(new_list_cp)
                new_list_cp=copy.deepcopy(first_list)
                new_list_cp.append(1)
                search_lists.append(new_list_cp)
         
    
        search_lists= [[0], [1]]
        
            first_list=search_lists[0]
            search_lists.pop(0)
            if self.__judgeValue(first_list): 
                new_list_cp=copy.deepcopy(first_list)
                new_list_cp.append(1)
                search_lists.insert(0,new_list_cp)
                new_list_cp=copy.deepcopy(first_list)
                new_list_cp.append(0)
                search_lists.insert(0,new_list_cp)
         
    parent= [v]
    c=v
        p=int((c+0.1)//2)
        parent.append(p)
        c=p
     
input()
    Vi,Wi=map(int,input().split())
    V.append(Vi)
    W.append(Wi)
input()
    v,L=map(int,input().split())
    parent=Parent(v)
    Vparent= []
    Wparent= []
        Vparent.append(V[p-1])
        Wparent.append(W[p-1])
    bb=BranchAndBound(Wparent,Vparent,L, [0for _ in range(len(parent))])
    ans=bb.breadthFirstSearch()
    print(str(int(ans)))