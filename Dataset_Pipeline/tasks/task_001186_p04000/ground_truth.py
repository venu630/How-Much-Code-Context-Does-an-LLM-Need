    for l in range(9):
        nx = x + dx[l]
        ny = y + dy[l]
        if nx <= 0 or W - 1 <= nx or ny <= 0 or H - 1 <= ny:
            continue
        if (nx, ny) in star_list:
            continue
        opt = counter(nx, ny)
        if opt:
            lista[opt] += 1
            star_list.add((nx, ny))
