    for n, h in enumerate(H):
        if n == 0:
            continue
        else:
            if h-1 < now:
                return print("No")
            elif h == now:
                continue
            else:
                now = h-1
