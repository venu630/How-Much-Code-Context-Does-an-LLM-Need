            elif w // 2 == b:
                for y in range(w):
                    for x in range(h):
                        if y & 1:
                            print(1, end="")
                        else:
                            print(0, end="")
                    print()
            else:
                print("No")
