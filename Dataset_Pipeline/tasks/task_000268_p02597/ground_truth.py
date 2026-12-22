    while top<bot:
        while top < bot:
            if c[top] == "R":
                top+=1
            else:
                temp += 1
                break
        while top<bot:
            if c[bot]=="W":
                bot-=1
            else:
                temp += 1
                break

        top+=1
        bot-=1
