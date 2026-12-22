    if x > 0 and y > 0:
        if x > y:
            ans = x - y + 2
        else:
            ans = y - x
    elif x > 0:
        if x > abs(y):
            ans = x + y + 1
        else:
            ans = -y - x + 1
    elif y > 0:
        if abs(x) > y:
            ans = -x - y + 1
        else:
            ans = y + x + 1
    else:
        if x > y:
            ans = -y + x + 2
        else:
            ans = -x + y
