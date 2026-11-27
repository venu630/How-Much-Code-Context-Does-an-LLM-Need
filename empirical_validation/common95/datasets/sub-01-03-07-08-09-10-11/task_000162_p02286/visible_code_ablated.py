Node = namedtuple('Node', ['key', 'priority', 'left', 'right'])
    
    
        
            if node is None:
                 
            if key < node.key:
                
                if node.priority < node.left.priority:
                    
            elif key > node.key:
                
                if node.priority < node.right.priority:
                    
            else:  
                pass
            assert(self._bst_invariant(node))
            assert(self._heap_invariant(node))
             
        
            if node is None:
                 
            [MASK]
            assert(self._bst_invariant(node))
            assert(self._heap_invariant(node))
             
        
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
         
        assert    
        
        
        
         
        assert    
        
        
        
         
        if node is None:
             
        
             
                     
        if node is None:
             
        
             
                     
            if node is None:
                
            else:
                
                
         
    input()
    
    for line in sys.stdin:
        if line.startswith('insert'):
                
            tree.insert(key,priority)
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