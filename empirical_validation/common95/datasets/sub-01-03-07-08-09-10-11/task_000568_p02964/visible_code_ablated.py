
    
        
        
        
    
        
        for node in number_list: 
            self.insert(node)
        
        if n == None:
            
            
        else:
            [MASK]
        
        if searcher is None:
             
        elif searcher == True:
             
        elif searcher == False:
             
        
        if n is None:
             
        else:
             
            lst.append(n)
            while len(lst) > 0:
                
                if node.data == search:
                     
                if node.right is not None:
                    lst.append(node.right)
                if node.left is not None:
                    lst.append(node.left)
             
    
        if node is not None:
            self.inorder(node.left)
            print(node.data)
            self.inorder(node.right)
B = BST([0])
N,K=map(int,input().split())
A=list(map(int,input().split()))
index = [-1]*(10**5*2+10)
last = [-1]*(N+1)
for i in range(N)[::-1]:
    
    if ind>=0:
        
        
    else:
        
        
first_index = [-1]*(10**5*2+10)
for i in range(N):
    if first_index[A[i]]<0:
        
loop = [0]
ind = 0
while True:
     
    if B.search(next_index):
        for i in range(len(loop)):
            if loop[i]==next_index:
                
                
        
    loop.append(next_index)
    B.insert(next_index)
    
ll = len(loop)
index = [[] for _ in range(10**5*2+10)]
ans = []
if K-1>=ll:
     
    if (K-start)%(ll-start)==0:
        
else:
    
for i in range(loop[ii], N):
    index[A[i]].append(i)
i=loop[ii]
while i<N:
    if index[A[i]][-1]==i:
        ans.append((str(A[i])))
        
    else:
        
print(' '.join(ans))