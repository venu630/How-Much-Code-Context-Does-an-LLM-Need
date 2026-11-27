    """
    <statement> ::= <expression> "="
    <expression> ::= <term> [ ("+"|"-") <term> ]
    <term> ::= <factor> [ ("*"|"/") <factor> ]
    <factor> ::= <number> | "(" <expression> ")"
    """
        self._iter_tokens=iter(tokens)
        self._next_symbol()
            self._expression()
        if self.symbol in ('+', '-'):
            op_sign=self.symbol
            self._next_symbol()
            self._term()
            self.append(OPERATOR[op_sign])
        else:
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
        if c.isdigit():
            buf.append(c)
        else:
            if buf:
                tokens.append(''.join(buf))
                del buf[:]
            tokens.append(c)
            if c == '=':
                 
    stack= []
        if isinstance(cmd, int):
            stack.append(cmd)
        else:
            buf=stack.pop()
            stack[-1]=cmd(stack[-1],buf)
     
        print(run(Parser(tokenize(readline()))))
    exit()
if __name__ == '__main__':
    main()