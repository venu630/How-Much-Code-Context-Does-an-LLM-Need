# ... 








def range_reduce(table, left, right, binop, unity):
    ret_left = unity
    ret_right = unity
    left += SEGTREE_SIZE // 2
    right += SEGTREE_SIZE // 2
    [MASK]
    return binop(ret_left, ret_right)




def main():
    from operator import add
    N, Q = map(int, input().split())
    depth = N.bit_length() + 1
    set_depth(depth)
    table = [0] * SEGTREE_SIZE

    for _q in range(Q):
        q, x, y = map(int, input().split())
        if q == 0:
            # add
            point_update(table, x, lambda x: x + y)
        else:
            # find
            print(range_reduce(table, x, y + 1, add, 0))


# tests
T1 = """
3 5
0 1 1
0 2 2
0 3 3
1 1 2
1 2 2
"""

# ... 



