while True:
    A=np.random.randint(0,2,N).astype(np.int64)
    B=np.random.randint(0,2,N).astype(np.int64)
    C=np.random.randint(0,2,M).astype(np.int64)
    D=np.random.randint(0,2,M).astype(np.int64)
    x=F(N,M,A,B,C,D)
    y=F(M,N,C,D,A,B)
    z=F(N,M,B,A,C,D)
    if x != z:
        break
