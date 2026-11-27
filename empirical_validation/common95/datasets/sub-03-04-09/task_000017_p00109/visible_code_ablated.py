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

        self._iter_tokens = iter(tokens)

        self._next_symbol()
        while self.symbol != '=':
            self._expression()

            op_sign = self.symbol
            self._next_symbol()
            self._term()
            self.append(OPERATOR[op_sign])
            self._term()

        while self.symbol in ('+', '-'):
            op_sign = self.symbol
            self._next_symbol()
            self._term()
            self.append(OPERATOR[op_sign])

        self._factor()
        while self.symbol in ('*', '/'):
            op_sign = self.symbol
            self._next_symbol()
            self._factor()
            self.append(OPERATOR[op_sign])

        [MASK]

        self.symbol = next(self._iter_tokens)


    buf = []
    tokens = []

    for c in line:
            buf.append(c)
                tokens.append(''.join(buf))
                del buf[:]
            tokens.append(c)
                return tokens


    stack = []

    for cmd in commands:
            stack.append(cmd)
            buf = stack.pop()
            stack[-1] = cmd(stack[-1], buf)
    return stack[-1]


    for _ in range(int(readline())):
        print(run(Parser(tokenize(readline()))))
    exit()


    main()