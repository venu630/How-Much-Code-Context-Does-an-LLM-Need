    while peek(S) in O:
        ope = peek(S)
        next(S)
        next_i = S.pos
        right = factor(S)
        j = S.pos
        for m in O[ope](left, right):
            res |= expr(Source(S.S[:i] + str(m) + S.S[j:]))
        left = right
        i = next_i
