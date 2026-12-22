

class Node:
    def __init__(self, data): 
        self.data=data
        self.left=None
        self.right=None


class BST:
    def __init__(self, number_list): 
        self.root=None
        
            self.insert(node)
    def insert(self, data):
        n=self.root
            self.root=Node(data)
            
            [MASK]
    def search(self, search):
        searcher=self._search_bool(search)
             
             
             

    def _search_bool(self, search):
        n=self.root
             
            lst= []
            lst.append(n)
                node=lst.pop()
                     
                    lst.append(node.right)
                    lst.append(node.left)
             

    def inorder(self,node): 
            self.inorder(node.left)
            print(node.data)
            self.inorder(node.right)
input()
input()
    ind=index[A[i]]
        last[i]=last[ind+1]
        index[A[i]]=-1
        last[i]=A[i]
        index[A[i]]=i
        first_index[A[i]]=i
    next_index= (first_index[last[ind]]+1)%N
                start=i
                
        
    loop.append(next_index)
    B.insert(next_index)
    ind=next_index
    

    ii= (K-start)%(ll-start)-1+start
        ii+=ll
    ii=K-1
    index[A[i]].append(i)
        ans.append((str(A[i])))
        i+=1
        i=index[A[i]][bisect.bisect_left(index[A[i]],i)+1]+1
print(' '.join(ans))