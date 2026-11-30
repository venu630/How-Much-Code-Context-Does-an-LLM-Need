import random
from collections import deque
import sys
sys.stdin.readline

import random


class Treap:

# ... 



        def recursiveSearch(node):
            if node.left is not None:
                recursiveSearch(node.left)
            L.append((node.val, node.priority))
            if node.right is not None:
                recursiveSearch(node.right)
        recursiveSearch(self.node)
        return str(L)

# ... 



    def remove(self, x):
        i = self.bisect(x)
        self.node = self.erase(self.node, i)



    def bisect(self, x):  # bisect_left


        def recursiveSearch(node):
            if node is None:
                return 0
            res = 0
            [MASK]
        return recursiveSearch(self.node)

# ... 









    def split(self, t: Node, k: int) -> (Node, Node):  # [0,k),[k,n)
        if t is None: return None, None
        if k <= self.count(t.left):
            s = self.split(t.left, k)
            t.left = s[1]
            return s[0], self.update(t)
        else:
            s = self.split(t.right, k - self.count(t.left) - 1)
            t.right = s[0]
            return self.update(t), s[1]

# ... 


 
    def erase(self, t: Node, k):
        l, r = self.split(t, k)
        _, r = self.split(r, 1)
        return self.merge(l, r)
 
      

n,p=map(int,input().split())
 

    # ... 