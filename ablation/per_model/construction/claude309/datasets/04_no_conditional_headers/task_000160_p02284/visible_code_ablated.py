NIL = -1

class Node():
    def __init__(self, key):
        self.key = key
        self.right = NIL
        self.left = NIL
        self.parent = NIL

def getAncestor(t, n):
    for i in range(n):
            return i

def preOrderWolk(t, u, load=[]):
    load.append(u.key)
        load = preOrderWolk(t, u.left, load)
        load = preOrderWolk(t, u.right, load)
    return load

def preorder(u):
        return
    print(' ' + str(u.key), end='')
    preorder(u.left)
    preorder(u.right)

def inorder(u):
        return
    inorder(u.left)
    print(' ' + str(u.key), end='')
    inorder(u.right)

def inOrderTreeWalk(t, u, load=[]):
        load = inOrderTreeWalk(t, u.left, load)
    load.append(u.key)
        load = inOrderTreeWalk(t, u.right, load)
    return load

def find(x, k):
    """[finding Node which has key k]

    Args:
        x ([root Node]): [description]
        k ([int]): [description]
    """    
    while x != -1 and k != x.key:
            x = x.left
            x = x.right
    return x


def insert(T, z):
    """[insert z to tree T]

    Args:
        T ([list]): [description]
        z ([Node class]): [Node ]
        r ([int]): [root intger]
    """
    y = NIL # x no parent
    x = T[0]
    while x != NIL and x.key != None:
        y = x
            x = x.left
            x = x.right
    z.parent = y

    ## T が空の場合
        T[0] = z
        T.append(z)
        y.left = z
        T.append(z)
        y.right = z


import sys
T = [Node(None)]
n = int(input())
r = 0
for _ in range(n):
    in_ = sys.stdin.readline().split()
        z = Node(int(in_[1]))
        insert(T, z)
    [MASK]