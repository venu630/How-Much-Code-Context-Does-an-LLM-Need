
        self.key = key
        self.right = NIL
        self.left = NIL
        self.parent = NIL

    for i in range(n):
             

    load.append(u.key)
        load = preOrderWolk(t, u.left, load)
        load = preOrderWolk(t, u.right, load)
     

        
    print(' ' + str(u.key), end='')
    preorder(u.left)
    preorder(u.right)

        
    inorder(u.left)
    print(' ' + str(u.key), end='')
    inorder(u.right)

        load = inOrderTreeWalk(t, u.left, load)
    load.append(u.key)
        load = inOrderTreeWalk(t, u.right, load)
     

    """[finding Node which has key k]

    Args:
        x ([root Node]): [description]
        k ([int]): [description]
    """    
    while x != -1 and k != x.key:
            x = x.left
            x = x.right
     


    """[insert z to tree T]

    Args:
        T ([list]): [description]
        z ([Node class]): [Node ]
        r ([int]): [root intger]
    """
    y = NIL 
    x = T[0]
    while x != NIL and x.key != None:
        y = x
            x = x.left
            x = x.right
    z.parent = y

    
        T[0] = z
        T.append(z)
        y.left = z
        T.append(z)
        y.right = z


import sys
  input()
for _ in range(n):
    in_ = sys.stdin.readline().split()
        z = Node(int(in_[1]))
        insert(T, z)
    [MASK]