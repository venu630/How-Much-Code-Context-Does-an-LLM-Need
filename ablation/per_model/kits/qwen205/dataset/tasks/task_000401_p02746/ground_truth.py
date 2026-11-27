    elif(cor2>=0):
        base = 3**cor2
        y1 = ac[1]%base
        y2 = ac[3]%base
        xdist = min(base+1-y1 + base+1-y2, y1+1 + y2+1)
        ydist = abs(ac[0]-ac[2])
        #print(xdist,ydist)
        print(int(0.01+xdist+ydist))
    else:
        xdist=abs(ac[0]-ac[2])
        ydist=abs(ac[1]-ac[3])
        print(int(0.01+xdist+ydist))
