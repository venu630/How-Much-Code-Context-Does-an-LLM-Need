    if reduction:
        d = {}
        A_sort = sorted(list(set(A)))
        for i,a in enumerate(A_sort):
            d[a] = i+start
        return [d[a] for a in A]
    else:
        A_sort = sorted(enumerate(A),key=itemgetter(1,0))
        A_compress = [0]*len(A)
        for i,(j,_) in enumerate(A_sort):
            A_compress[j] = i+start
        return A_compress
