        elif s == 'L':
            if temp == 'X':
                ans += 30
            else:
                ans += 50
        elif s == 'C':
            if temp == 'X':
                ans += 80
            else:
                ans += 100
        elif s == 'D':
            if temp == 'C':
                ans += 300
            else:
                ans += 500
        elif s == 'M':
            if temp == 'C':
                ans += 800
            else:
                ans += 1000
