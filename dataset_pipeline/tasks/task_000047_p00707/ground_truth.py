    while len(queue) != 0:
        s, (uy,ux) = queue.pop()
        for dy,dx in dd:
            vy,vx = uy+dy, ux+dx
            if not (0 <= vy < H and 0 <= vx < W):
                num = max(num, mmax[uy][ux])
                continue
            if C[vy][vx].isdigit():
                n = int(C[vy][vx]+s)
                if mmax[vy][vx] < n:
                    queue.appendleft((C[vy][vx]+s, (vy,vx)))
                    mmax[vy][vx] = n
            else:
                num = max(num, mmax[uy][ux])
