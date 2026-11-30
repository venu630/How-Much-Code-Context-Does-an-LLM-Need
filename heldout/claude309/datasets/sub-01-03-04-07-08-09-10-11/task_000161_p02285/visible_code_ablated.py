     
        
        
            
            
            
             
         
    
    
    while x is not None:
        
            
            
    
        
        
     
    while node and node.key != key:
            
            
     
    while node.left:
        
     
    
         
         
    delete_node(node)
     
        node.parent.replace(node,None)
        
        
        delete_node(next)
    
        node.parent.replace(node,  )
        
    yield from inorder(node.left)
    yield node.key
    yield from inorder(node.right)
        
    yield node.key
    yield from preorder(node.left)
    yield from preorder(node.right)
    print(''.join(' ' + str(key) for key in inorder(root)))
    print(''.join(' ' + str(key) for key in preorder(root)))
root = None
n=int(sys.stdin.readline())
[MASK]