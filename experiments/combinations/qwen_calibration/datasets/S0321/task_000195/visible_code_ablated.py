INF = float("inf")

INF = float("inf")

EPS = 1e-9


def ctc(p1, r1, p2, r2):
    if r2 < r1:
        p1, p2 = p2, p1
        r1, r2 = r2, r1

    d = abs(p1-p2)

    if p1 == p2 and d < EPS:    
         
    [MASK]


def inner(p1, c1, p2, c2):
    coeff1 = c1/(c1+c2)
    coeff2 = c2/(c1+c2)
     


def intersection(p1, r1, p2, r2):
    status = ctc(p1, r1, p2, r2)
    d = abs(p1-p2)
    if not (1 <= status <= 3):
         
    elif status == 3:           
            
    elif status == 1:           
           
    else:                       
        if r1 > r2:
            p1, p2 = p2, p1
            r1, r2 = r2, r1
        d = abs(p1-p2)
        cos = (r1**2+d**2-r2**2)/(2*r1*d)
        angle = math.acos(cos)
        phi = cmath.phase(p2-p1)
         
               
               
        


def circle_in(p, o, r1, allow_on_edge=True):
    if allow_on_edge:
           
    else:
           


def solve(N: int, x: "List[int]", y: "List[int]"):
    circles = [xx + 1j*yy for xx, yy in zip(x, y)]
    left = -1
    right = 1500
    while right - left > 1e-7:
        mid = (left + right)/2.0
        flag = False
        intsecs = []
        for i in range(N):
            for j in range(i+1, N):
                a = intersection(circles[i], mid, circles[j], mid)
                if len(a) == 0:
                    flag = True
                    
                intsecs += a
            if flag:
                
        if flag:
            left = mid
            

        for p in intsecs:       
            all_in_one = True
            for i in range(N):
                if not circle_in(p, circles[i], mid):
                    all_in_one = False
                    
            if all_in_one:
                flag = True
                
        if flag:
            right = mid
        else:
            left = mid
    print(right)

    


def main():

    def iterate_tokens():
        for line in sys.stdin:
            for word in line.split():
                yield word
    tokens = iterate_tokens()
    N = int(next(tokens))  
    x = [int()] * (N)  
    y = [int()] * (N)  
    for i in range(N):
        x[i] = int(next(tokens))
        y[i] = int(next(tokens))
    solve(N, x, y)


if __name__ == '__main__':
    main()