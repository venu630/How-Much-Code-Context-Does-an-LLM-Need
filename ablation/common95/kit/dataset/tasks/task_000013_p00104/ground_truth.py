    while True:
        if M[y][x] == '>':
            x += 1
        elif M[y][x] == '<':
            x -= 1
        elif M[y][x] == 'v':
            y += 1
        elif M[y][x] == '^':
            y -= 1
        
        if M[y][x] == '.':
            print(x,y,sep=' ')
            break
        
        if (x,y) in root:
            print("LOOP")
            break
        
        root.append((x,y))
