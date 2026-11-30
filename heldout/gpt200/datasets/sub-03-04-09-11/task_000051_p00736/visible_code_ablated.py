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


    scanner=pattern.scanner(text)
    for m in iter(scanner.match, None):
        token=Token(m.lastgroup,m.group())

            yield token


  ans=2
  ans=1
  ans=0
  return ans

    a=0
    a=0
    a=1
    a=1
    a=0
    a=1
    a=2
  return a

    a=0
    a=1
    a=2
    a=1
    a=1
    a=2
    a=2
  return a

        self.tokens=generate_tokens(master_pattern,text)
        self.current_token=None
        self.next_token=None
        self._advance()

        return self.expr()

        self.current_token,self.next_token=self.next_token,next(self.tokens,None)

            self._advance()
            return True
            return False

            raise SyntaxError('Expected '+token_type)

        '''
        expression ::= term { ( +|-) term } *
        '''
        expr_value=self.term()
        [MASK]

        return expr_value

        '''
        term    ::= factor { ('*') factor } *
        '''
        term_value=self.factor()
        while self._accept('TIMES') or self._accept('DIVIDE'):
            op=self.current_token.type

                term_value=mult(term_value,self.factor())
                raise SyntaxError('Should not arrive here '+op)

        return term_value

        '''
        factor  ::= NUM | (expr) | -(factor)

        '''

            expr_value=int(self.current_token.value)
            expr_value=self.expr()
            self._expect('RPAREN')
            expr_value=minus(self.factor())
            raise SyntaxError('Expect NUMBER or LPAREN')
        return expr_value


e = ExpressionEvaluator()
while True:
  rS=input()
  break

  ans=0
  for p in range(3):
    for q in range(3):
      for r in range(3):
        S=rS.replace('P',str(p))\
              .replace('Q',str(q))\
              .replace('R',str(r))
        ans+=1
  print(ans)