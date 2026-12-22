    
    
        
                 
                
                    
                
                    
            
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
        
        
        
         
             
        
             
                     
             
        
             
                     
                
                
                
         
    
    
                
            tree.insert(key,priority)
                
                
            tree.delete(int(line[7:]))
            
            
              
    run()