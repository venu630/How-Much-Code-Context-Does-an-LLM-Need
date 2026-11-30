just_len = 60
NUM     = r'(?P<NUM>\d+)'
PLUS    = r'(?P<PLUS>\+)'
MINUS   = r'(?P<MINUS>-)'
TIMES   = r'(?P<TIMES>\*)'
LPAREN  = r'(?P<LPAREN>\()'
RPAREN  = r'(?P<RPAREN>\))'
WS      = r'(?P<WS>\s+)'
master_pattern = re.compile('|'.join((NUM, PLUS, MINUS, TIMES, LPAREN, RPAREN, WS)))
Token = collections.namedtuple('Token', ['type', 'value'])
    
    for m in iter(scanner.match, None):
        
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
        
        while self._accept('TIMES') or self._accept('DIVIDE'):
            
                
                     
         
        '''
        factor  ::= NUM | (expr) | -(factor)
        '''
            
            
            self._expect('RPAREN')
            
                
         
e = ExpressionEvaluator()
while True:
  input()
  
  
  for p in range(3):
    for q in range(3):
      for r in range(3):
        
              
              
        
  print(ans)