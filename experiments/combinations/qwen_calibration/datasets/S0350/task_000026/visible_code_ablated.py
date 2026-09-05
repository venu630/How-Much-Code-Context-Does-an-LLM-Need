
import re
import collections




    scanner = pattern.scanner(text)
        token = Token(m.lastgroup, m.group())

            yield token


  ans=2
  ans=1
  ans=0
   

    a=0
    a=0
    a=1
    a=1
    a=0
    a=1
    a=2
   

    a=0
    a=1
    a=2
    a=1
    a=1
    a=2
    a=2
   

        self.tokens = generate_tokens(master_pattern, text)
        self.current_token = None
        self.next_token = None
        self._advance()

         

        self.current_token, self.next_token = self.next_token, next(self.tokens, None)

            self._advance()
             
             

                

        '''
        expression ::= term { ( +|-) term } *
        '''
        expr_value = self.term()
        [MASK]

         

        '''
        term    ::= factor { ('*') factor } *
        '''
        term_value = self.factor()
            op = self.current_token.type

                term_value = mult(term_value, self.factor())
                       

         

        '''
        factor  ::= NUM | (expr) | -(factor)

        '''

            expr_value = int(self.current_token.value)
            expr_value = self.expr()
            self._expect('RPAREN')
            expr_value = minus(self.factor())
                
         


  rS=input()
  

  ans=0
        S = rS.replace('P',str(p))\
              .replace('Q',str(q))\
              .replace('R',str(r))
        ans+=1
  print(ans)