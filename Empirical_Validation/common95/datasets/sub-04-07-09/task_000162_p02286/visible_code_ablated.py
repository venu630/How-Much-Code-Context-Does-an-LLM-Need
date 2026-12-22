import sys
from collections import namedtuple


Node = namedtuple('Node', ['key', 'priority', 'left', 'right'])


class Treap:
    MAX_KEY = 2000000000
    MAX_PRIORITY = 2000000000

    def __init__(self):
        self.root = None

    def insert(self, key, priority):
        def _insert(node):
                    
                node = node._replace(left=_insert(node.left))
                    node = self._rotate_right(node)
                node = node._replace(right=_insert(node.right))
                    node = self._rotate_left(node)
            
                pass
            assert(self._bst_invariant(node))
            assert(self._heap_invariant(node))
             

        self.root = _insert(self.root)

    def delete(self, key):
        def _delete(node):
                 
            [MASK]
            assert(self._bst_invariant(node))
            assert(self._heap_invariant(node))
             

        self.root = _delete(self.root)

    def find(self, key):
        def _find(node):
                 
                 
                 
                 

         

    def inorder(self):
        def _inorder(node):
                yield from _inorder(node.left)
                yield node
                yield from _inorder(node.right)
         

    def preorder(self):
        def _preorder(node):
                yield node
                yield from _preorder(node.left)
                yield from _preorder(node.right)
         

    def postorder(self):
        def _postorder(node):
                yield from _postorder(node.left)
                yield from _postorder(node.right)
                yield node
         

    def _rotate_left(self, node):
        assert node.right is not None
        top = node.right
        node = node._replace(right=top.left)
        top = top._replace(left=node)
         

    def _rotate_right(self, node):
        assert node.left is not None
        top = node.left
        node = node._replace(left=top.right)
        top = top._replace(right=node)
         

    def _heap_invariant(self, node):
             
        key, priority, left, right = node
               
                       

    def _bst_invariant(self, node):
             
        key, priority, left, right = node
               
                       

    def __str__(self):
        def _str(node):
                 
                k, p, l, r = node
                    
         


def run():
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