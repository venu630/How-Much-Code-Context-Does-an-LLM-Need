                if 'A' <= c <= 'Z':
                    k = ord(c) - ord('A')
                elif 'a' <= c <= 'z':
                    k = ord(c) - ord('a') + 26
                elif '0' <= c <= '9':
                    k = ord(c) - ord('0') + 52
                elif c == '+':
                    k = 62
                else:
                    k = 63
