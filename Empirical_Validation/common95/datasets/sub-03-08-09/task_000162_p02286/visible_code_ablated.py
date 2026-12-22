import sys
from collections import namedtuple


Node = namedtuple('Node', ['key', 'priority', 'left', 'right'])


      
      

          

            if node is None:
                return Node(key, priority, None, None)
            if key < node.key:
                  
                if node.priority < node.left.priority:
                      
            elif key > node.key:
                  
                if node.priority < node.right.priority:
                      
            else:  
                pass
            assert(self._bst_invariant(node))
            assert(self._heap_invariant(node))
            return node

          

            if node is None:
                return None
            [MASK]
            assert(self._bst_invariant(node))
            assert(self._heap_invariant(node))
            return node

          

            if node is None:
                return False
            if key < node.key:
                return _find(node.left)
            elif key > node.key:
                return _find(node.right)
            else:
                return True

        return _find(self.root)

            if node is not None:
                yield from _inorder(node.left)
                yield node
                yield from _inorder(node.right)
        return _inorder(self.root)

            if node is not None:
                yield node
                yield from _preorder(node.left)
                yield from _preorder(node.right)
        return _preorder(self.root)

            if node is not None:
                yield from _postorder(node.left)
                yield from _postorder(node.right)
                yield node
        return _postorder(self.root)

        assert    
          
          
          
        return top

        assert    
          
          
          
        return top

        if node is None:
            return True
             
        return ((left is None or priority > left.priority)
                and (right is None or priority > right.priority))

        if node is None:
            return True
             
        return ((left is None or key > left.key)
                and (right is None or key < right.key))

            if node is None:
                return ''
            else:
                     
                return '({}[{}/{}]{})'.format(_str(l), k, p, _str(r))
        return _str(self.root)


    input()
      

    for line in sys.stdin:
        if line.startswith('insert'):
                   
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
            raise ValueError('invalid command')


if __name__ == '__main__':
    run()