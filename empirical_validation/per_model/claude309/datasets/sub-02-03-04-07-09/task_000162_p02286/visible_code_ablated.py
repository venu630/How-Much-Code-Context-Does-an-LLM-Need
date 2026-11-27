import sys
from collections import namedtuple




    MAX_KEY = 2000000000
    MAX_PRIORITY = 2000000000

        self.root = None

                    
                node = node._replace(left=_insert(node.left))
                    node = self._rotate_right(node)
                node = node._replace(right=_insert(node.right))
                    node = self._rotate_left(node)
            
                pass
            assert(self._bst_invariant(node))
            assert(self._heap_invariant(node))
             

        self.root = _insert(self.root)

                 
            [MASK]
            assert(self._bst_invariant(node))
            assert(self._heap_invariant(node))
             

        self.root = _delete(self.root)

                 
                 
                 
                 

         

                yield from _inorder(node.left)
                yield node
                yield from _inorder(node.right)
         

                yield node
                yield from _preorder(node.left)
                yield from _preorder(node.right)
         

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
         

             
        key, priority, left, right = node
               
                       

             
        key, priority, left, right = node
               
                       

                 
                k, p, l, r = node
                    
         


    input()
    tree = Treap()

    for line in sys.stdin:
            key, priority = [int(i) for i in line[7:].split()]
            tree.insert(key, priority)
                print("yes")
                print("no")
            tree.delete(int(line[7:]))
            print(' {}'.format(' '.join([str(n.key) for n
                                         in tree.inorder()])))
            print(' {}'.format(' '.join([str(n.key) for n
                                         in tree.preorder()])))
              


    run()