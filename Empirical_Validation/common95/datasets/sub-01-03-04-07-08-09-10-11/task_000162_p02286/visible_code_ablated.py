Node = namedtuple('Node', ['key', 'priority', 'left', 'right'])
    
    
        
                 
                
                    
                
                    
            
                pass
            assert(self._bst_invariant(node))
            assert(self._heap_invariant(node))
             
        
                 
            [MASK]
            assert(self._bst_invariant(node))
            assert(self._heap_invariant(node))
             
        
                 
                 
                 
                 
         
                yield from _inorder(node.left)
                yield node
                yield from _inorder(node.right)
         
                yield node
                yield from _preorder(node.left)
                yield from _preorder(node.right)
         
                yield from _postorder(node.left)
                yield from _postorder(node.right)
                yield node
         
        assert    
        
        
        
         
        assert    
        
        
        
         
             
        
             
                     
             
        
             
                     
                
                
                
         
    input()
    
    for line in sys.stdin:
                
            tree.insert(key,priority)
                print("yes")
                print("no")
            tree.delete(int(line[7:]))
            print(' {}'.format(' '.join([str(n.key) for n
                                         in tree.inorder()])))
            print(' {}'.format(' '.join([str(n.key) for n
                                         in tree.preorder()])))
              
    run()