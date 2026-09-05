just_len = 60

import re
import collections

NUM     = r'(?P<NUM>\d+)'
PLUS    = r'(?P<PLUS>\+)'
MINUS   = r'(?P<MINUS>-)'
TIMES   = r'(?P<TIMES>\*)'
LPAREN  = r'(?P<LPAREN>\()'
RPAREN  = r'(?P<RPAREN>\))'
WS      = r'(?P<WS>\s+)'

master_pattern = re.compile('|'.join((NUM, PLUS, MINUS, TIMES, LPAREN, RPAREN, WS)))
Token = collections.namedtuple('Token', ['type', 'value'])


      
           

            yield token


  
  
  
   

    
    
    
    
    
    
    
   

    
    
    
    
    
    
    
   

           
          
          
        self._advance()

        # expr is the top level grammar. So we invoke that first.
        # it will invoke other function to consume tokens according to grammar rule.
         

             

        # if there is next token and token type matches
            self._advance()
             
             

                

        '''
        expression ::= term { ( +|-) term } *
        '''
          
        [MASK]

         

        '''
        term    ::= factor { ('*') factor } *
        '''
          
              

                #term_value *= self.factor()
                   
                       

         

        '''
        factor  ::= NUM | (expr) | -(factor)

        '''

        # it can be a number
              
        # or (expr)
              
            self._expect('RPAREN')
              
                
         


e = ExpressionEvaluator()
# print('parse 2'.ljust(just_len),
#       e.parse('2'))
#
# print('parse 2 + 3'.ljust(just_len),
#       e.parse('2 + 3'))
# print('parse 2 + 3 * 4'.ljust(just_len),
#       e.parse('2 + 3 * 4'))
#
# print('parse (2 + 3) * 4'.ljust(just_len),
#       e.parse('(2 + 3) * 4'))
  input()
  

  
          
              
              
        
  print(ans)