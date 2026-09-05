    
    for m in iter(scanner.match, None):
        
        if token.type != 'WS':
            yield token
  if x==0: 
  if x==1: 
  if x==2: 
   
  if x==0:
    
  if x==1:
    if y==0: 
    if y==1: 
    if y==2: 
  if x==2:
    if y==0: 
    if y==1: 
    if y==2: 
   
  if x==0:
    if y==0: 
    if y==1: 
    if y==2: 
  if x==1:
    if y==0: 
    if y==1: 
    if y==2: 
  if x==2:
    
   
        
        
        
        self._advance()
         
        
        if self.next_token and self.next_token.type == token_type:
            self._advance()
             
        else:
             
        if not self._accept(token_type):
              
        '''
        expression ::= term { ( +|-) term } *
        '''
        
        [MASK]
         
        '''
        term    ::= factor { ('*') factor } *
        '''
        
        while self._accept('TIMES') or self._accept('DIVIDE'):
            
            if op == 'TIMES':
                
            else:
                     
         
        '''
        factor  ::= NUM | (expr) | -(factor)
        '''
        if self._accept('NUM'):
            
        elif self._accept('LPAREN'):
            
            self._expect('RPAREN')
        elif self._accept('MINUS'):
            
        else:
                
         
while True:
  input()
  if rS=='.': 
  
  for p in range(3):
    for q in range(3):
      for r in range(3):
        
              
              
        if e.parse(S)==2: 
  print(ans)