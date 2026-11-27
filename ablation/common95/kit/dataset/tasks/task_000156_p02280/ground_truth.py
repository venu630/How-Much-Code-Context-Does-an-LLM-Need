    for id in range(num):
        n = nodes[id]
#        print("print n:{} {}".format(id,n))
        type = "leaf"
        children = ""
        cnum = 0

        if n[L] > -1:
            type = "internal node"
            cnum += 1

        if n[R] > -1:
            type = "internal node"
            cnum += 1

        if n[P] == -1:
            type = "root"

        print("node {}: parent = {}, sibling = {}, degree = {}, depth = {}, height = {}, {}".format(n[I], n[P], n[B], cnum, n[D], n[H], type))
