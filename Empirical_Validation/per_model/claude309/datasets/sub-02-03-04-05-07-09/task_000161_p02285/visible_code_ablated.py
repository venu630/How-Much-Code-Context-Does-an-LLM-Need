import sys


    __slots__ = ['key', 'parent', 'left', 'right']

        self.key = key
        self.parent = self.left = self.right = None

            self.left = new_child
            self.right = new_child
            new_child.parent = self

               


         

    y = None
    x = root
        y = x
            x = x.left
            x = x.right

    z.parent = y

        y.left = z
        y.right = z

     


            node = node.left
            node = node.right
     


        node = node.left
     


    node = find(root, key)
         
         

    delete_node(node)
     


        node.parent.replace(node, None)
        next = next_node(node.right)
        node.key = next.key
        delete_node(next)
    
        node.parent.replace(node, node.left or node.right)


        
    yield from inorder(node.left)
    yield node.key
    yield from inorder(node.right)


        
    yield node.key
    yield from preorder(node.left)
    yield from preorder(node.right)


    print(''.join(' ' + str(key) for key in inorder(root)))
    print(''.join(' ' + str(key) for key in preorder(root)))



  sys.stdin.readline()
[MASK]