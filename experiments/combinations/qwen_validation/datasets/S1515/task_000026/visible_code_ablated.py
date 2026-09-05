




def generate_tokens(pattern, text):
    
    for m in iter(scanner.match, None):
        

            yield token


def minus(x):
  
  
  
   

def mult(x,y):
    
    
    
    
    
    
    
   

def add(x,y):
    
    
    
    
    
    
    
   

class ExpressionEvaluator:
    def parse(self, text):
        
        
        
        self._advance()

         

    def _advance(self):
        

    def _accept(self, token_type):
            self._advance()
             
             

    def _expect(self, token_type):
              

    def expr(self):
        '''
        expression ::= term { ( +|-) term } *
        '''
        
        [MASK]

         

    def term(self):
        '''
        term    ::= factor { ('*') factor } *
        '''
        
        while self._accept('TIMES') or self._accept('DIVIDE'):
            

                
                     

         

    def factor(self):
        '''
        factor  ::= NUM | (expr) | -(factor)

        '''

            
            
            self._expect('RPAREN')
            
                
         


while True:
  
  

  
  for p in range(3):
    for q in range(3):
      for r in range(3):
        
              
              
        
  