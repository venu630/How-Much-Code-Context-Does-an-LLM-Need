        elif left <= L <= right < R:
            res += get_l(L, le + 1)
        elif L <= left <= R <= right:
            res += get_r(R - left)
        elif L < R:
            # left <= L <= R <= right:
            # find mid
            mid = left
            for le2 in range(le - 1, -1, -1):
                if L < mid + 2 ** le2 <= R:
                    res += get_l(L - mid, le2)
                    res += get_r(R - mid)
                elif mid + 2 ** le2 <= L:
                    mid += 2 ** le2
                else:
                    pass
        else:
            res += 1
