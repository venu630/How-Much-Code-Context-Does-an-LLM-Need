    if 4 in L:
        ans = "four card"
    elif 3 in L:
        if 2 in L:
            ans = "full house"
        else:
            ans = "three card"
    elif 2 in L:
        if L.count(2)==2:
            ans = "two pair"
        else:
            ans = "one pair"
    else:
        d.sort()
        d = [x-min(d) for x in d]
        if d == [0,1,2,3,4]:
            ans = "straight"
        elif d == [0,9,10,11,12]:
            ans = "straight"
