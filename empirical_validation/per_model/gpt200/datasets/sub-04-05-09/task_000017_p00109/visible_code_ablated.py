from __future__ import division, print_function
from sys import stdin, exit
from operator import add, sub, mul, floordiv


OPERATOR = {'+': add, '-': sub, '*': mul, '/': floordiv}


class Parser(list):
    """
    <statement> ::= <expression> "="
    <expression> ::= <term> [ ("+"|"-") <term> ]
    <term> ::= <factor> [ ("*"|"/") <factor> ]
    <factor> ::= <number> | "(" <expression> ")"
    """

    def __init__(self, tokens):
        self._iter_tokens = iter(tokens)

        self._next_symbol()
            self._expression()

    def _expression(self):
            op_sign = self.symbol
            self._next_symbol()
            self._term()
            self.append(OPERATOR[op_sign])
            self._term()

            op_sign = self.symbol
            self._next_symbol()
            self._term()
            self.append(OPERATOR[op_sign])

    def _term(self):
        self._factor()
            op_sign = self.symbol
            self._next_symbol()
            self._factor()
            self.append(OPERATOR[op_sign])

    def _factor(self):
        [MASK]

    def _next_symbol(self):
        self.symbol = next(self._iter_tokens)


def tokenize(line):
    buf = []
    tokens = []

            buf.append(c)
                tokens.append(''.join(buf))
                del buf[:]
            tokens.append(c)
                return tokens


def run(commands):
    stack = []

            stack.append(cmd)
            buf = stack.pop()
            stack[-1] = cmd(stack[-1], buf)
    return stack[-1]


def main(readline=stdin.readline):
        print(run(Parser(tokenize(readline()))))
    exit()


    main()