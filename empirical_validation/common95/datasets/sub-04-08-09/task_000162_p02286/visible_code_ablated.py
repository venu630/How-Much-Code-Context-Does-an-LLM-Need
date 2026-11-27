import sys
from collections import namedtuple


Node = namedtuple('Node', ['key', 'priority', 'left', 'right'])


class Treap:
      
      

    def __init__(self):
          

    def insert(self, key, priority):
        def _insert(node):
                return Node(key, priority, None, None)
                  
                      
                  
                      
            
                pass
            assert(self._bst_invariant(node))
            assert(self._heap_invariant(node))
            return node

          

    def delete(self, key):
        def _delete(node):
                return None
            [MASK]
            assert(self._bst_invariant(node))
            assert(self._heap_invariant(node))
            return node

          

    def find(self, key):
        def _find(node):
                return False
                return _find(node.left)
                return _find(node.right)
                return True

        return _find(self.root)

    def inorder(self):
        def _inorder(node):
                yield from _inorder(node.left)
                yield node
                yield from _inorder(node.right)
        return _inorder(self.root)

    def preorder(self):
        def _preorder(node):
                yield node
                yield from _preorder(node.left)
                yield from _preorder(node.right)
        return _preorder(self.root)

    def postorder(self):
        def _postorder(node):
                yield from _postorder(node.left)
                yield from _postorder(node.right)
                yield node
        return _postorder(self.root)

    def _rotate_left(self, node):
        assert    
          
          
          
        return top

    def _rotate_right(self, node):
        assert    
          
          
          
        return top

    def _heap_invariant(self, node):
            return True
             
        return ((left is None or priority > left.priority)
                and (right is None or priority > right.priority))

    def _bst_invariant(self, node):
            return True
             
        return ((left is None or key > left.key)
                and (right is None or key < right.key))

    def __str__(self):
        def _str(node):
                return ''
                     
                return '({}[{}/{}]{})'.format(_str(l), k, p, _str(r))
        return _str(self.root)


def run():
    input()
      

    for line in sys.stdin:
                   
            tree.insert(key, priority)
                print("yes")
                print("no")
            tree.delete(int(line[7:]))
            print(' {}'.format(' '.join([str(n.key) for n
                                         in tree.inorder()])))
            print(' {}'.format(' '.join([str(n.key) for n
                                         in tree.preorder()])))
            raise ValueError('invalid command')


    run()