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


def generate_tokens(pattern, text):
      
    for m in iter(scanner.match, None):
           

        if token.type != 'WS':
            yield token


def minus(x):
  if x==0: 
  if x==1: 
  if x==2: 
  return ans

def mult(x,y):
  if x==0:
    
  if x==1:
    if y==0: 
    if y==1: 
    if y==2: 
  if x==2:
    if y==0: 
    if y==1: 
    if y==2: 
  return a

def add(x,y):
  if x==0:
    if y==0: 
    if y==1: 
    if y==2: 
  if x==1:
    if y==0: 
    if y==1: 
    if y==2: 
  if x==2:
    
  return a

class ExpressionEvaluator:
    def parse(self, text):
           
          
          
        self._advance()

        # expr is the top level grammar. So we invoke that first.
        # it will invoke other function to consume tokens according to grammar rule.
        return self.expr()

    def _advance(self):
             

    def _accept(self, token_type):
        # if there is next token and token type matches
        if self.next_token and self.next_token.type == token_type:
            self._advance()
            return True
        else:
            return False

    def _expect(self, token_type):
        if not self._accept(token_type):
            raise SyntaxError('Expected ' + token_type)

    def expr(self):
        '''
        expression ::= term { ( +|-) term } *
        '''
          
        [MASK]

        return expr_value

    def term(self):
        '''
        term    ::= factor { ('*') factor } *
        '''
          
        while self._accept('TIMES') or self._accept('DIVIDE'):
              

            if op == 'TIMES':
                #term_value *= self.factor()
                   
            else:
                raise SyntaxError('Should not arrive here ' + op)

        return term_value

    def factor(self):
        '''
        factor  ::= NUM | (expr) | -(factor)

        '''

        # it can be a number
        if self._accept('NUM'):
              
        # or (expr)
        elif self._accept('LPAREN'):
              
            self._expect('RPAREN')
        elif self._accept('MINUS'):
              
        else:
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
  input()
  if rS=='.': break

  
  for p in range(3):
    for q in range(3):
      for r in range(3):
          
              
              
        if e.parse(S)==2: 
  print(ans)