import sys


    __slots__= ['key','parent','left','right']

        self.key=key
        self.parent=self.left=self.right=None

            self.left=new_child
            self.right=new_child
            new_child.parent=self

        return f'({str(self.left or"_")} {self.key} {str(self.right or"_")})'


        return z

    y=None
    x=root
    while x is not None:
        y=x
            x=x.left
            x=x.right

    z.parent=y

        y.left=z
        y.right=z

    return root


    while node and node.key != key:
            node=node.left
            node=node.right
    return node


    while node.left:
        node=node.left
    return node


    node=find(root,key)
        return root
        return None

    delete_node(node)
    return root


        node.parent.replace(node,None)
        next=next_node(node.right)
        node.key=next.key
        delete_node(next)
    
        node.parent.replace(node,node.left or node.right)


        return
    yield from inorder(node.left)
    yield node.key
    yield from inorder(node.right)


        return
    yield node.key
    yield from preorder(node.left)
    yield from preorder(node.right)


    print(''.join(' ' + str(key) for key in inorder(root)))
    print(''.join(' ' + str(key) for key in preorder(root)))


root = None

n=int(sys.stdin.readline())
[MASK]