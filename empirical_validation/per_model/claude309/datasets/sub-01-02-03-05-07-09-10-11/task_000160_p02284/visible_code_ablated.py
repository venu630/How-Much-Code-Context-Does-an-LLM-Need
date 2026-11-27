        self.key=key
        self.right=NIL
        self.left=NIL
        self.parent=NIL
        if t[i].parent == -1:
             
    load.append(u.key)
    if u.left != -1:
        load=preOrderWolk(t,u.left,load)
    if u.right != -1:
        load=preOrderWolk(t,u.right,load)
     
    if u == NIL:
        
    print(' ' + str(u.key), end='')
    preorder(u.left)
    preorder(u.right)
    if u == NIL:
        
    inorder(u.left)
    print(' ' + str(u.key), end='')
    inorder(u.right)
    if u.left != -1:
        load=inOrderTreeWalk(t,u.left,load)
    load.append(u.key)
    if u.right != -1:
        load=inOrderTreeWalk(t,u.right,load)
     
    """[finding Node which has key k]
    Args:
        x ([root Node]): [description]
        k ([int]): [description]
    """    
        if k < x.key:
            x=x.left
        else:
            x=x.right
     
    """[insert z to tree T]
    Args:
        T ([list]): [description]
        z ([Node class]): [Node ]
        r ([int]): [root intger]
    """
    y=NIL
    x=T[0]
        y=x
        if z.key < x.key:
            x=x.left
        elif z.key > x.key:
            x=x.right
    z.parent=y
    if y == NIL: 
        T[0]=z
    elif z.key < y.key:
        T.append(z)
        y.left=z
    else:
        T.append(z)
        y.right=z
input()
    in_=sys.stdin.readline().split()
    if in_[0][0] == 'i':
        z=Node(int(in_[1]))
        insert(T,z)
    [MASK]