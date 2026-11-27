from __future__ import division, print_function
from sys import stdin, exit
from operator import add, sub, mul, floordiv


OPERATOR = {'+': add, '-': sub, '*': mul, '/': floordiv}


    """
    <statement> ::= <expression> "="
    <expression> ::= <term> [ ("+"|"-") <term> ]
    <term> ::= <factor> [ ("*"|"/") <factor> ]
    <factor> ::= <number> | "(" <expression> ")"
    """

        self._iter_tokens=iter(tokens)

        self._next_symbol()
            self._expression()

            op_sign=self.symbol
            self._next_symbol()
            self._term()
            self.append(OPERATOR[op_sign])
            self._term()

            op_sign=self.symbol
            self._next_symbol()
            self._term()
            self.append(OPERATOR[op_sign])

        self._factor()
            op_sign=self.symbol
            self._next_symbol()
            self._factor()
            self.append(OPERATOR[op_sign])

        [MASK]

        self.symbol=next(self._iter_tokens)


    buf= []
    tokens= []

            buf.append(c)
                tokens.append(''.join(buf))
                del buf[:]
            tokens.append(c)
                 


    stack= []

            stack.append(cmd)
            buf=stack.pop()
            stack[-1]=cmd(stack[-1],buf)
     


        print(run(Parser(tokenize(readline()))))
    exit()


    main()