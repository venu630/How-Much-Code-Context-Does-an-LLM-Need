for i in range(h):
    for j in range(w):
        if i == h - 1 and j == w - 1:
            continue
        elif i == h - 1:
            if s[i][j] != s[i][j+1]:
                uf.unite(i*w + j,i*w + j+1)
        elif j == w - 1:
            if s[i][j] != s[i+1][j]:
                uf.unite(i*w + j,(i+1)*w + j)
        else:
            if s[i][j] != s[i+1][j]:
                uf.unite(i*w + j,(i+1)*w + j)
            if s[i][j] != s[i][j+1]:
                uf.unite(i*w + j,i*w + j+1)
