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

N, K = map(int, input().split())
A = list(map(int, input().split()))
index = [-1]*(10**5*2+10)
last = [-1]*(N+1)
for i in range(N)[::-1]:
    ind = index[A[i]]
    if ind>=0:
        last[i] = last[ind+1]
        index[A[i]] = -1
    else:
        last[i] = A[i]
        index[A[i]] = i
first_index = [-1]*(10**5*2+10)
for i in range(N):
    if first_index[A[i]]<0:
        first_index[A[i]] = i
loop = [0]

    # ... 

index = [[] for _ in range(10**5*2+10)]
ans = []

    # ... 