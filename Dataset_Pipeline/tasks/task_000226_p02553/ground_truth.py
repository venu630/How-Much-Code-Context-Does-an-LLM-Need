if __name__ == '__main__':
    a, b, c, d= mulinputs()

    t = -1*((10**18)+1)
    for x in (a,b):
        for y in (c, d):
            t = max(t, x*y)
    if t == -1*((10**18)+1):
        print(max(a,b)*max(c,d))
    print(t)
