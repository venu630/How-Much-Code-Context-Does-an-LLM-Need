NIL = -1
        self.key=key
        self.right=NIL
        self.left=NIL
        self.parent=NIL
    for i in range(n):
            return i
    load.append(u.key)
        load=preOrderWolk(t,u.left,load)
        load=preOrderWolk(t,u.right,load)
    return load
        return
    print(' ' + str(u.key), end='')
    preorder(u.left)
    preorder(u.right)
        return
    inorder(u.left)
    print(' ' + str(u.key), end='')
    inorder(u.right)
        load=inOrderTreeWalk(t,u.left,load)
    load.append(u.key)
        load=inOrderTreeWalk(t,u.right,load)
    return load
    """[finding Node which has key k]
    Args:
        x ([root Node]): [description]
        k ([int]): [description]
    """    
    while x != -1 and k != x.key:
            x=x.left
            x=x.right
    return x
    """[insert z to tree T]
    Args:
        T ([list]): [description]
        z ([Node class]): [Node ]
        r ([int]): [root intger]
    """
    y=NIL
    x=T[0]
    while x != NIL and x.key != None:
        y=x
            x=x.left
            x=x.right
    z.parent=y
    
        T[0]=z
        T.append(z)
        y.left=z
        T.append(z)
        y.right=z
T = [Node(None)]
n=int(input())
r = 0
for _ in range(n):
    in_=sys.stdin.readline().split()
        z=Node(int(in_[1]))
        insert(T,z)
    [MASK]