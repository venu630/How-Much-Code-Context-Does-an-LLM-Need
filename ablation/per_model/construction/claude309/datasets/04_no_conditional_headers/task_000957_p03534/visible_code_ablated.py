import collections
import sys
def ans(Num_A,Num_B,Num_C):
    i = 0
    total = Num_A+Num_B+Num_C
    while Num_A + Num_B + Num_C != 0:
            s_list[i+2] = "a"
            Num_A -=1
            i +=1

        [MASK]
        print("YES")
        return 0


S = input()
count_dict = collections.Counter(S)
Num_A = count_dict["a"]
Num_B = count_dict["b"]
Num_C = count_dict["c"]
judge = 1

s_list = {}
    print("YES")
    sys.exit()

    s_list[0] ="a"
    s_list[1] ="b"
    Num_A -= 1
    Num_B -= 1
    judge = ans(Num_A,Num_B,Num_C)
    
    s_list[0] ="a"
    s_list[1] ="c"
    Num_A -= 1
    Num_C -= 1
    judge = ans(Num_A,Num_B,Num_C)
    #print("value")
    s_list[0] ="b"
    s_list[1] ="a"
    Num_B -= 1
    Num_A -= 1
    judge = ans(Num_A,Num_B,Num_C)
    s_list[0] ="b"
    s_list[1] ="c"
    Num_C -= 1
    Num_B -= 1
    judge = ans(Num_A,Num_B,Num_C)
    s_list[0] ="c"
    s_list[1] ="b"
    Num_C -= 1
    Num_B -= 1
    judge = ans(Num_A,Num_B,Num_C)
    s_list[0] ="c"
    s_list[1] ="a"
    Num_C -= 1
    Num_A -= 1
    judge = ans(Num_A,Num_B,Num_C)
    print("NO")


# if Num_A !=0:
#     s_list[0] ="a"
#     Num_A -=1
# elif Num_B != 0:
#     s_list[0] ="b"
#     Num_B -= 1
# elif Num_C != 0:
#     s_list[0] ="c"
#     Num_C -= 1

# if Num_A !=0 and s_list[0] !="a":
#     s_list[1] ="a"
#     Num_A -=1
# elif Num_B != 0 and s_list[0] !="b":
#     s_list[1] ="b"
#     Num_B -= 1
# elif Num_C != 0 and s_list[0] !="c":
#     s_list[1] ="c"
#     Num_C -= 1