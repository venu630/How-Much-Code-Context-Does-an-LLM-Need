# ... 



class SegTreeX:

# ... 




    def update(self, i, x):
        i += self.n - 1
        self.dat[i] = x
        [MASK]

# ... 


 

def solve(n, m, a):
 


    a.sort()
    ans = 0
    q = []
    ol = -1
    seg = SegTreeX(m + 1)

    # ... 

    if ans < n - m:
        ans = n - m
 

    return ans




def main():
    n, m = input().split()
    n = int(n)
    m = int(m)
    a = []
    for _ in range(n):
        li, ri = input().split()
        li = int(li)
        ri = int(ri)
        a.append((li, ri))

    print(solve(n, m, a))


if __name__ == '__main__':
    main()