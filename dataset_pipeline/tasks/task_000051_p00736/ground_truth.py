        while self._accept('PLUS') or self._accept('MINUS'):
            op = self.current_token.type

            right = self.term()
            if op == 'PLUS':
                #expr_value += right
                expr_value = add(expr_value, right)
            elif op == 'MINUS':
                #expr_value -= right
                expr_value = add(expr_value, minus(right))
            else:
                raise SyntaxError('Should not arrive here ' + op)
