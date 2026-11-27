for c in s:
    if c == 'a' and ret > 0:
        print('Yes')
        ret-=1
    elif c == 'b' and ret > 0 and reto > 0:
        print('Yes')
        ret-=1
        reto-=1
    else:
        print('No')