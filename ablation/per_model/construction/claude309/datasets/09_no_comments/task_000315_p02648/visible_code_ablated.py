import numpy as np
import copy

class BranchAndBound:
    def __init__(self, weights, values, max_weight, answer_val):
        self.weights = np.array(weights)
        self.values = np.array(values)
        self.max_weight = max_weight
        self.answer_val = answer_val
        self.evaluates = self.values/self.weights
        self.index_list = []
        for index in range(1, len(weights) + 1):
             self.index_list.append(int(index)-1)
        self.target_array = np.c_[self.evaluates, self.weights, self.values, np.array(self.answer_val)]
        self.target_array = self.target_array[np.argsort(self.target_array[:,0])[::-1],:]
        self.answer_val = self.target_array[:,3].tolist() 
        self.target_array = self.target_array[:,:3]
        
        self.target_ans = np.dot(np.array(answer_val), values)
        self.index_list = np.argsort(self.target_array[:,0])[::-1] 

    def __judgeValue(self, fixed_list): 
        sum_weight = 0 
        evaluate_list = [] 
        evaluate_list.extend(fixed_list)
        for index, val in enumerate(fixed_list):
            sum_weight += self.target_array[self.index_list[index],1]*val 

        for index in range(len(fixed_list), len(self.index_list)):
            if sum_weight > self.max_weight: 
                return False 
            [MASK]

        if len(fixed_list) == len(self.index_list): 
            if (sum_weight <= self.max_weight) and (np.dot(np.array(fixed_list), self.target_array[:,2]) > self.target_ans): 
                self.target_ans = np.dot(np.array(fixed_list), self.target_array[:,2]) 
                self.answer_val = fixed_list 
            return False

        if np.dot(np.array(evaluate_list), self.target_array[:,2]) > self.target_ans: 
            return True 
        else: 
            return False 

    def breadthFirstSearch(self): 
        search_lists = [[0], [1]] 
        while len(search_lists) != 0: 
            first_list = search_lists[0] 
            search_lists.pop(0) 
            if self.__judgeValue(first_list): 
                new_list_cp = copy.deepcopy(first_list) 
                new_list_cp.append(0) 
                search_lists.append(new_list_cp) 
                new_list_cp = copy.deepcopy(first_list) 
                new_list_cp.append(1) 
                search_lists.append(new_list_cp) 

        return int(self.target_ans+0.1)
        

    def depthFirstSearch(self): 
        search_lists = [[0], [1]] 
        while len(search_lists) != 0: 
            first_list = search_lists[0] 
            search_lists.pop(0) 
            if self.__judgeValue(first_list): 
                new_list_cp = copy.deepcopy(first_list) 
                new_list_cp.append(1) 
                search_lists.insert(0, new_list_cp) 
                new_list_cp = copy.deepcopy(first_list) 
                new_list_cp.append(0) 
                search_lists.insert(0, new_list_cp) 

        return int(self.target_ans+0.1)


def Parent(v):
    parent = [v]
    c = v
    while c>1:
        p = int((c+0.1)//2)
        parent.append(p)
        c = p
    return parent


N = int(input())
V = []
W = []
for i in range(N):
    Vi,Wi = map(int, input().split())
    V.append(Vi)
    W.append(Wi)
    
Q = int(input())
for i in range(Q):
    v,L = map(int, input().split())
    parent = Parent(v)
    Vparent = []
    Wparent = []
    for p in parent:
        Vparent.append(V[p-1])
        Wparent.append(W[p-1])
    bb = BranchAndBound(Wparent,Vparent, L, [0 for _ in range(len(parent))] )
    ans = bb.breadthFirstSearch()
    print(str(int(ans)))