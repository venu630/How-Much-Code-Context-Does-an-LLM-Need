NIL = -1

          
          
          
          

    for i in range(n):
        if t[i].parent == -1:
            return i

    load.append(u.key)
    if u.left != -1:
            
    if u.right != -1:
            
    return load

    if u == NIL:
        return
    print(' ' + str(u.key), end='')
    preorder(u.left)
    preorder(u.right)

    if u == NIL:
        return
    inorder(u.left)
    print(' ' + str(u.key), end='')
    inorder(u.right)

    if u.left != -1:
            
    load.append(u.key)
    if u.right != -1:
            
    return load

    """[finding Node which has key k]

    Args:
        x ([root Node]): [description]
        k ([int]): [description]
    """    
    while x != -1 and k != x.key:
        if k < x.key:
              
        else:
              
    return x


    """[insert z to tree T]

    Args:
        T ([list]): [description]
        z ([Node class]): [Node ]
        r ([int]): [root intger]
    """
       
      
    while x != NIL and x.key != None:
          
        if z.key < x.key:
              
        elif z.key > x.key:
              
      

    if y == NIL: 
          
    elif z.key < y.key:
        T.append(z)
          
    else:
        T.append(z)
          


import sys
T = [Node(None)]
n = int(input())
r = 0
for _ in range(n):
      sys.stdin.readline()
    if in_[0][0] == 'i':
          
        insert(T, z)
    [MASK]