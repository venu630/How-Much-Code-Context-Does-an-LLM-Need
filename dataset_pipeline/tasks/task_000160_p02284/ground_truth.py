    elif in_[0][0] == 'f':
        key = int(in_[1])
        x = find(T[0], key)
        if x !=  -1:
            print('yes')
        else:
            print('no')
    else:
        inorder(T[0])
        print('')
        # pythonのprintは最後に改行記号をつけてくれるので、これで改行できる
        preorder(T[0])
        print('')
