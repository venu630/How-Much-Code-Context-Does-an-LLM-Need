import sys
from collections import namedtuple


Node = namedtuple('Node', ['key', 'priority', 'left', 'right'])


    MAX_KEY = 2000000000
    MAX_PRIORITY = 2000000000

        self.root = None

            if node is None:
                    
            if key < node.key:
                node = node._replace(left=_insert(node.left))
                if node.priority < node.left.priority:
                    node = self._rotate_right(node)
            elif key > node.key:
                node = node._replace(right=_insert(node.right))
                if node.priority < node.right.priority:
                    node = self._rotate_left(node)
            else:  
                pass
            assert(self._bst_invariant(node))
            assert(self._heap_invariant(node))
             

        self.root = _insert(self.root)

            if node is None:
                 
            [MASK]
            assert(self._bst_invariant(node))
            assert(self._heap_invariant(node))
             

        self.root = _delete(self.root)

            if node is None:
                 
            if key < node.key:
                 
            elif key > node.key:
                 
            else:
                 

         

            if node is not None:
                yield from _inorder(node.left)
                yield node
                yield from _inorder(node.right)
         

            if node is not None:
                yield node
                yield from _preorder(node.left)
                yield from _preorder(node.right)
         

            if node is not None:
                yield from _postorder(node.left)
                yield from _postorder(node.right)
                yield node
         

        assert node.right is not None
        top = node.right
        node = node._replace(right=top.left)
        top = top._replace(left=node)
         

        assert node.left is not None
        top = node.left
        node = node._replace(left=top.right)
        top = top._replace(right=node)
         

        if node is None:
             
        key, priority, left, right = node
               
                       

        if node is None:
             
        key, priority, left, right = node
               
                       

            if node is None:
                 
            else:
                k, p, l, r = node
                    
         


    input()
    tree = Treap()

    for line in sys.stdin:
        if line.startswith('insert'):
            key, priority = [int(i) for i in line[7:].split()]
            tree.insert(key, priority)
        elif line.startswith('find'):
            if tree.find(int(line[5:])):
                print("yes")
            else:
                print("no")
        elif line.startswith('delete'):
            tree.delete(int(line[7:]))
        elif line.startswith('print'):
            print(' {}'.format(' '.join([str(n.key) for n
                                         in tree.inorder()])))
            print(' {}'.format(' '.join([str(n.key) for n
                                         in tree.preorder()])))
        else:
              


if __name__ == '__main__':
    run()