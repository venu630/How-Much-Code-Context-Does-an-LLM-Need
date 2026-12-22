import sys


         

          
              

        if child is self.left:
              
        else:
              
        if new_child:
              

        return f'({str(self.left or "_")} {self.key} {str(self.right or "_")})'


    if root is None:
        return z

      
      
    while x is not None:
          
        if z.key < x.key:
              
        else:
              

      

    if z.key < y.key:
          
    else:
          

    return root


    while node and node.key != key:
        if key < node.key:
              
        elif key > node.key:
              
    return node


    while node.left:
          
    return node


       
    if not node:
        return root
    if node is root:
        return None

    delete_node(node)
    return root


    if not node.left and not node.right:
        node.parent.replace(node, None)
    elif node.left and node.right:
          
          
        delete_node(next)
    else:  
        node.parent.replace(node,   )


    if not node:
        return
    yield from inorder(node.left)
    yield node.key
    yield from inorder(node.right)


    if not node:
        return
    yield node.key
    yield from preorder(node.left)
    yield from preorder(node.right)


    print(''.join(' ' + str(key) for key in inorder(root)))
    print(''.join(' ' + str(key) for key in preorder(root)))


root = None

n = int(sys.stdin.readline())
[MASK]