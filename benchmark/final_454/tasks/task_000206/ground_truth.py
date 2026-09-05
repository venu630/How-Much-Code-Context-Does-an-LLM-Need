        for j in range(len(vec2)):
            w1, w2 = 0, W - 1
            if j > 0:
                w1 = vec2[j - 1] + 1
            if j < len(vec2) - 1:
                w2 = vec2[j]
            for h in range(v1, v2 + 1):
                for w in range(w1, w2 + 1):
                    ans[h][w] = K
            K -= 1
