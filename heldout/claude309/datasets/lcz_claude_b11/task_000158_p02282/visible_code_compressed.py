# Tree - Reconstruction of a Tree


class Node:
    none = 0
    right = 1
    left = -1

# ... 


    def num_child(self):
        d = 1 if self.right else 0
        d += 1 if self.left else 0
        return d


    
    def __init__(self, id):
        self.id = id
        self.parent = None
        self.sibling = None
        # ?????¨?????¨????????¨?????¨????????¨
        self.right,self.left = None,None
        self.depth = 0
        self.height = 0
        self.position = Node.none


    def __str__(self):
        p = self.parent.id if self.parent else -1
        s = self.sibling.id if self.sibling else -1
        d = 1 if self.right else 0
        d += 1 if self.left else 0
        typ = 'root'
        if self.depth > 0: typ = 'internal node'
        if d == 0 and self.depth > 0: typ = 'leaf'
        h = self.height
        return 'node {0}: parent = {1}, sibling = {2}, degree = {3}, depth = {4}, height = {5}, {6}'.format(self.id, p, s, d, self.depth, h, typ)

# ... 


 
def rec(preo, ino):

    idx = -1
    proot = None # ??¨?????¨????????????

    # ... 

        proot.right = pprt
    if pllen > 1:
        for l in pleft:
            l.parent = proot
            l.depth = proot.depth + 1
        pprt = rec(preo[1:1+pllen], pleft)
        proot.left = pprt
 

    if prlen == 0: proot.right = None
    if pllen == 0: proot.left = None
    return proot
 

n = int(input())
nds = [Node(i+1) for i in range(n)] # id??????????????§??????(????????????)????????????id???1
preo = [nds[int(i)-1] for i in input().split()]
ino = [nds[int(i)-1] for i in input().split()]
# ????????°??¨??????????????\????????????????????°???????????±???????????????
root = rec(preo, ino)
from collections import deque
dq = deque()
# Postorder

visited = [None]*n
cnt = 0
dq.append(root)
[MASK]

 
ss = ''
for v in visited: ss += ' '+str(v.id)
print(ss[1:])