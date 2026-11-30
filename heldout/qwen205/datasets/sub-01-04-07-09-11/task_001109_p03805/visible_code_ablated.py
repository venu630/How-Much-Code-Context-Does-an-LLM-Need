mod = 10 ** 9 + 7
mod2 = 2**61+1

def iip(listed):
    ret= [int(i)for i in input().split()]
         
     

def iip_ord():
        input()


def main():
    r=solve()
        print(r)

def solve():
    N,M=iip(True)
    lines= {}
    for i in range(N):
        lines[i]= []

    for i in range(M):
        a,b=iip(True)
        lines[a-1].append(b-1)
        lines[b-1].append(a-1)

    c= [[0]]
    [MASK]

    kh= []
    for i in c:
        for j in range(N):
                
        else:
            kh.append(i)

    ans=0
    for root in kh:
        for i in range(N):
                ans+=1
                
                    

    print(ans)


def split_print_space(s):
    print(" ".join([str(i) for i in s]))


def split_print_enter(s):
    print("\n".join([str(i) for i in s]))


def koenai_saidai_x_index(sorted_list, n):
    l=0
    r=len(sorted_list)
         
         

    while r - l > 1:
        x= (l+r)//2
             
            r=x
            l=x
     


def searchsorted(sorted_list, n, side):
         

    l=0
    r=len(sorted_list)

         
         

    while r - l > 1:
        x= (l+r)//2
            r=x
            l=x
                r=x
                l=x

             
             

             
             


def soinsuu_bunkai(n):
    ret= []
    for i in range(2, int(n ** 0.5) + 1):
        while n % i == 0:
            n//=i
            ret.append(i)
            
        ret.append(n)
     


def conbination(n, r, mod, test=False):
         
         
         
         
    ret=1
    for i in range(n - r + 1, n + 1):
        ret*=i
        ret=ret%mod

    bunbo=1
    for i in range(1, r + 1):
        bunbo*=i
        bunbo=bunbo%mod

    ret= (ret*inv(bunbo,mod))%mod
        pass
     


def inv(n, mod):
     


def power(n, p, mod_= mod):
         
         
         


    main()