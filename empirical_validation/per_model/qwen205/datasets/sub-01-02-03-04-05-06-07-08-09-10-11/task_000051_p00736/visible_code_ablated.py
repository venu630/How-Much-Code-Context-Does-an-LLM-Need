    
        
            yield token
  
  
  
   
    
    
    
    
    
    
    
   
    
    
    
    
    
    
    
   
        
        
        
        self._advance()
         
        
            self._advance()
             
             
              
        '''
        expression ::= term { ( +|-) term } *
        '''
        
        [MASK]
         
        '''
        term    ::= factor { ('*') factor } *
        '''
        
            
                
                     
         
        '''
        factor  ::= NUM | (expr) | -(factor)
        '''
            
            
            self._expect('RPAREN')
            
                
         
  
  
  
        
              
              
        
  