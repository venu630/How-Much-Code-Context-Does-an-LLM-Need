
    
        self.data=data
        self.left=None
        self.right=None
    
        self.root=None
        
            self.insert(node)
        n=self.root
        if n == None:
            self.root=Node(data)
            
        else:
            [MASK]
        searcher=self._search_bool(search)
        if searcher is None:
             
        elif searcher == True:
             
        elif searcher == False:
             
        n=self.root
        if n is None:
             
        else:
            lst= []
            lst.append(n)
                node=lst.pop()
                if node.data == search:
                     
                if node.right is not None:
                    lst.append(node.right)
                if node.left is not None:
                    lst.append(node.left)
             
    
        if node is not None:
            self.inorder(node.left)
            print(node.data)
            self.inorder(node.right)
input()
input()
    ind=index[A[i]]
    if ind>=0:
        last[i]=last[ind+1]
        index[A[i]]=-1
    else:
        last[i]=A[i]
        index[A[i]]=i
    if first_index[A[i]]<0:
        first_index[A[i]]=i
    next_index= (first_index[last[ind]]+1)%N
    if B.search(next_index):
            if loop[i]==next_index:
                start=i
                
        
    loop.append(next_index)
    B.insert(next_index)
    ind=next_index
if K-1>=ll:
    ii= (K-start)%(ll-start)-1+start
    if (K-start)%(ll-start)==0:
        ii+=ll
else:
    ii=K-1
    index[A[i]].append(i)
    if index[A[i]][-1]==i:
        ans.append((str(A[i])))
        i+=1
    else:
        i=index[A[i]][bisect.bisect_left(index[A[i]],i)+1]+1
print(' '.join(ans))