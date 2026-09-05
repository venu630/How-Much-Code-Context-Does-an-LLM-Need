

 input()


 input()


 input()


 input()


    input()


    input()


    input()


 


 sys.stdin.readline()


    if show_flg:
        print(*inp, end=end)


    for i in range(len(mat)):
        print(*mat[i])






    N,P=MI()
    A=LI()
    total=sum(A)
    dp= [0]* (total+1)
    dp[0]=1



    [MASK]

    ans=0
    for i in range(total+1):
        if i % 2 == P:
            ans+=dp[i]
    print(ans)


if __name__ == '__main__':
    main()