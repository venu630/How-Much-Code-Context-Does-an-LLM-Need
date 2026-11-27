import random 

class Node:
    def __init__(self, data): 
        self.data = data 
        self.left = None 
        self.right = None 


class BST:
    def __init__(self, number_list): 
        self.root = None 
        for node in number_list: 
            self.insert(node) 
    def insert(self, data):
        n = self.root
            self.root = Node(data)
            return
            [MASK]
    def search(self, search):
        searcher = self._search_bool(search)
            return False
            return True
            return False

    def _search_bool(self, search):
        n = self.root
            return None
            lst = []
            lst.append(n)
            while len(lst) > 0:
                node = lst.pop()
                    return True
                    lst.append(node.right)
                    lst.append(node.left)
            return False

    def inorder(self,node): 
            self.inorder(node.left)
            print(node.data)
            self.inorder(node.right)
import bisect
    input()
   input()
for i in range(N)[::-1]:
    ind = index[A[i]]
        last[i] = last[ind+1]
        index[A[i]] = -1
        last[i] = A[i]
        index[A[i]] = i
for i in range(N):
        first_index[A[i]] = i
while True:
    next_index = (first_index[last[ind]]+1)%N
        for i in range(len(loop)):
                start = i
                break
        break
    loop.append(next_index)
    B.insert(next_index)
    ind = next_index
    

    ii = (K-start)%(ll-start)-1+start
        ii+=ll
    ii = K-1
for i in range(loop[ii], N):
    index[A[i]].append(i)
while i<N:
        ans.append((str(A[i])))
        i+=1
        i=index[A[i]][bisect.bisect_left(index[A[i]], i)+1]+1
print(' '.join(ans))