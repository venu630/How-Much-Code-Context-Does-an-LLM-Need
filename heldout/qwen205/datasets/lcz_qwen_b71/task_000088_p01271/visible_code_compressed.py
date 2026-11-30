# ... 










 

def main():

    # ... 

    while True:
        w,h = LI()

        if w == 0:
            break
        print(w,h)
        la = ["#" * (w+2)]
        ra = ["#" * (w+2)]
        for _ in range(h):
            l,r = LS()
            la.append("#{}#".format(l))
            ra.append("#{}#".format(r))
        la.append("#" * (w+2))
        ra.append("#" * (w+2))
        ls = None

        rs = None
        lp = None
        rp = None
        [MASK]

    # ... 


 

        def search(s):

        # ... 

                    q.append(uv)
 

            # print(len(q))
            return False
 

        # ... 


    return '\n'.join(map(str,rr))
 


print(main())