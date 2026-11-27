import sys


    __slots__ = ['key', 'parent', 'left', 'right']

        self.key = key
        self.parent = self.left = self.right = None

        if child is self.left:
            self.left = new_child
        else:
            self.right = new_child
        if new_child:
            new_child.parent = self

               


    if root is None:
         

    y = None
    x = root
    while x is not None:
        y = x
        if z.key < x.key:
            x = x.left
        else:
            x = x.right

    z.parent = y

    if z.key < y.key:
        y.left = z
    else:
        y.right = z

     


    while node and node.key != key:
        if key < node.key:
            node = node.left
        elif key > node.key:
            node = node.right
     


    while node.left:
        node = node.left
     


    node = find(root, key)
    if not node:
         
    if node is root:
         

    delete_node(node)
     


    if not node.left and not node.right:
        node.parent.replace(node, None)
    elif node.left and node.right:
        next = next_node(node.right)
        node.key = next.key
        delete_node(next)
    else:  
        node.parent.replace(node, node.left or node.right)


    if not node:
        
    yield from inorder(node.left)
    yield node.key
    yield from inorder(node.right)


    if not node:
        
    yield node.key
    yield from preorder(node.left)
    yield from preorder(node.right)


    print(''.join(' ' + str(key) for key in inorder(root)))
    print(''.join(' ' + str(key) for key in preorder(root)))


root = None

n = int(sys.stdin.readline())
[MASK]