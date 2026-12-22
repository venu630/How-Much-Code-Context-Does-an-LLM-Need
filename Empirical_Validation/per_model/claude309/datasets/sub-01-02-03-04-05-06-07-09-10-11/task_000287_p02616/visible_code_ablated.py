sys.setrecursionlimit(10000)
       
     
       
         
     
    g=gcd(a,b)
     
    N,K=map(int,.split())
    A=list(map(int,.split()))
    MOD=10**9+7
    num_zero=0
    neg_list= []
    pos_list= []
            num_zero+=1
            neg_list.append(a)
            pos_list.append(a)
        
        min_num_neg=K-len(pos_list)
        max_num_neg=min(K,len(neg_list))
                
                
            ans=1
            neg_list.sort()
            pos_list.sort(reverse=True)
            [MASK]
            
            ans=1
            neg_list.sort(reverse=True)
            pos_list.sort()
                K-=1
                ans*=pos_list[-1]
                pos_list.pop()
                use_pos=False
                        use_pos=True
                        use_pos=False
                    use_pos=False
                    use_pos=True
                    ans*=pos_list[-1]*pos_list[-2]
                    pos_list.pop()
                    pos_list.pop()
                    ans*=neg_list[-1]*neg_list[-2]
                    neg_list.pop()
                    neg_list.pop()
                ans%=MOD
            
    solve()
    main()