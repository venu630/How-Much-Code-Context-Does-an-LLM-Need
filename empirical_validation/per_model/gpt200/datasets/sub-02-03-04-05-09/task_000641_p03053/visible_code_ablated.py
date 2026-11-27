
import sys


        print(text)


    global debug
    lines = []
    [MASK]

    a = []
        tmp = []
            tmp.append(c)
        a.append(tmp)

    return (h, w, a)

            hrizontal = ""
                    hrizontal = hrizontal + "#"
                    hrizontal = hrizontal + "."
            print(hrizontal)
        print()


    b = []
        tmp = []
            tmp.append(a[i][j] == "#")
        b.append(tmp)

    count = 0
    black_index_list = set()
    white_index_list = set()
        p(h, w, b)

                    black_index_list.add((i, j))
                    white_index_list.add((i, j))

            log("black_index_list=%s" % black_index_list)
            log("white_index_list=%s" % white_index_list)

            break

        updated = False

                    b[i][j-1] = True
                    updated = True
                    b[i][j+1] = True
                    updated = True
                    b[i-1][j] = True
                    updated = True
                    b[i+1][j] = True
                    updated = True
                p(h, w, b)
                    b[i][j] = True
                    updated = True
                    b[i][j] = True
                    updated = True
                    b[i][j] = True
                    updated = True
                    b[i][j] = True
                    updated = True
                p(h, w, b)


            count = count + 1
            break
        
        black_index_list.clear()
        white_index_list.clear()

    return count



    print("%s" % solve(*parse_input()))


    main()