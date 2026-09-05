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
  
  
  
  return ans
    
    
    
    
    
    
    
  return a
    
    
    
    
    
    
    
  return a
        
        
        
        self._advance()
        # expr is the top level grammar. So we invoke that first.
        # it will invoke other function to consume tokens according to grammar rule.
        return self.expr()
        
        # if there is next token and token type matches
            self._advance()
            return True
            return False
            raise SyntaxError('Expected '+token_type)
        '''
        expression ::= term { ( +|-) term } *
        '''
        
        [MASK]
        return expr_value
        '''
        term    ::= factor { ('*') factor } *
        '''
        
        while self._accept('TIMES') or self._accept('DIVIDE'):
            
                #term_value *= self.factor()
                
                raise SyntaxError('Should not arrive here '+op)
        return term_value
        '''
        factor  ::= NUM | (expr) | -(factor)
        '''
        # it can be a number
            
        # or (expr)
            
            self._expect('RPAREN')
            
            raise SyntaxError('Expect NUMBER or LPAREN')
        return expr_value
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
while True:
  
  break
  
  for p in range(3):
    for q in range(3):
      for r in range(3):
        
              
              
        
  