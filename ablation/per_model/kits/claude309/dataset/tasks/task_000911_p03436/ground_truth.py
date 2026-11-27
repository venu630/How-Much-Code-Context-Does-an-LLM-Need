            if j == 0:
                if s[i][j] == s[i][j+1] == 0:
                    route_add(i, j, i, j+1)
                if s[i][j] == s[i+1][j] == 0:
                    route_add(i, j, i+1, j)
            elif j == W-1:
                if s[i][j] == s[i][j-1] == 0:
                    route_add(i, j, i, j - 1)
                if s[i][j] == s[i+1][j] == 0:
                    route_add(i, j, i+1, j)
            else:
                if s[i][j] == s[i][j-1] == 0:
                    route_add(i, j, i, j + 1)
                if s[i][j] == s[i+1][j] == 0:
                    route_add(i, j, i+1, j)
                if s[i][j] == s[i][j+1] == 0:
                    route_add(i, j, i, j+1)
