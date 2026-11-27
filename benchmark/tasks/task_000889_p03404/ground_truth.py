            if i < 50:
                if j % 2 == 1 or i % 2 == 1 or  a <= 1:
                    tmp.append("#")
                else:
                    tmp.append(".")
                    a -= 1
            else:
                if j % 2 == 1 or i % 2 == 0 or b <= 1:
                    tmp.append(".")
                else:
                    tmp.append("#")
                    b -= 1
