# ... 




    def __init__(self, file):
        self._fd = file.fileno()
        self.buffer = BytesIO()
        self.writable = "x" in file.mode or "r" not in file.mode
        self.write = self.buffer.write if self.writable else None

# ... 









def prod(a):
    ans = 1
    for each in a:
        ans = (ans * each)
    return ans

# ... 




def binary(x, length=16):
    y = bin(x)[2:]
    return y if len(y) >= length else "0" * (length - len(y)) + y


for _ in range(int(input()) if not True else 1):
    n = int(input())
    #a, b = map(int, input().split())
    #c, d = map(int, input().split())
    d1 = [0]*n
    d2 = [0]*n
    d3 = [0]*n
    [MASK]

    print(max(d1[-1], d2[-1], d3[-1]))