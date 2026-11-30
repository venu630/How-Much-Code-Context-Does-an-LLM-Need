# ... 






class BST:

# ... 


    def insert(self, data):
        n = self.root
        if n == None:
            self.root = Node(data)
            return
        else:
            [MASK]
    #検索機能(インターフェース)

# ... 


    def _search_bool(self, search):
        n = self.root
        if n is None:
            return None
        else:
            lst = []
            lst.append(n)
            while len(lst) > 0:
                node = lst.pop()
                if node.data == search:
                    return True
                if node.right is not None:
                    lst.append(node.right)
                if node.left is not None:
                    lst.append(node.left)
            return False


 
    def inorder(self,node): #中順探索 l->r->p^n

    # ... 

index = [[] for _ in range(10**5*2+10)]
ans = []

if K-1>=ll:
    ii = (K-start)%(ll-start)-1+start
    if (K-start)%(ll-start)==0:
        ii+=ll
else:

    ii = K-1
for i in range(loop[ii], N):
    index[A[i]].append(i)
i=loop[ii]
while i<N:
    if index[A[i]][-1]==i:
        ans.append((str(A[i])))
        i+=1
    else:
        i=index[A[i]][bisect.bisect_left(index[A[i]], i)+1]+1
print(' '.join(ans))