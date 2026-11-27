    """
    <statement> ::= <expression> "="
    <expression> ::= <term> [ ("+"|"-") <term> ]
    <term> ::= <factor> [ ("*"|"/") <factor> ]
    <factor> ::= <number> | "(" <expression> ")"
    """
        
        self._next_symbol()
            self._expression()
            
            self._next_symbol()
            self._term()
            self.append(OPERATOR[op_sign])
            self._term()
            
            self._next_symbol()
            self._term()
            self.append(OPERATOR[op_sign])
        self._factor()
            
            self._next_symbol()
            self._factor()
            self.append(OPERATOR[op_sign])
        [MASK]
        
     
     
            buf.append(c)
                tokens.append(''.join(buf))
                del buf[:]
            tokens.append(c)
                 
     
            stack.append(cmd)
            
            
     
        
    exit()
    main()