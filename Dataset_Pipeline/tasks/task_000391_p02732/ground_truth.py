    for k in range(N):
        to_remove = a_list[k]
        retval = d.get(to_remove, 0)
        if retval != 0:
            print(retval)
            continue
        for a, c in counts.items():
            if a == to_remove:
                c -= 1

            retval += cmb(c, 2, mod)
        print(retval)
