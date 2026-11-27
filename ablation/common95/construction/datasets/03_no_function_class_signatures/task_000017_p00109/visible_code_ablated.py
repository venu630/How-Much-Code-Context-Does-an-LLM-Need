#!/usr/bin/env python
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

        if self.symbol in ('+', '-'):
            op_sign = self.symbol
            self._next_symbol()
            self._term()
            self.append(OPERATOR[op_sign])
        else:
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
        if c.isdigit():
            buf.append(c)
        else:
            if buf:
                tokens.append(''.join(buf))
                del buf[:]
            tokens.append(c)
            if c == '=':
                return tokens


    stack = []

    for cmd in commands:
        if isinstance(cmd, int):
            stack.append(cmd)
        else:
            buf = stack.pop()
            stack[-1] = cmd(stack[-1], buf)
    return stack[-1]


    for _ in range(int(readline())):
        print(run(Parser(tokenize(readline()))))
    exit()


if __name__ == '__main__':
    main()