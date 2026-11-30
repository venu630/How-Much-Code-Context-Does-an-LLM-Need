# ... 


 

def main():

    # ... 

    dp = [[float("inf") for _ in range(k + 1)] for _ in range(n)]
    for i in range(0, k + 1):
        dp[0][i] = 0
    [MASK]

            # if i == 0 and j == 1:
            #     print("here")
            #     print(dp[i][j], abs(heights[i] - heights[i + j]))
    # result = float("inf")
    # for i in range(1, k + 1):
    #     result = min(result, dp[-1][i])
    # print(result)
    # print(dp)
    print(dp[-1][0])
 


# region fastio
 

    # ... 




    def __init__(self, file):
        self._fd = file.fileno()
        self.buffer = BytesIO()
        self.writable = "x" in file.mode or "r" not in file.mode
        self.write = self.buffer.write if self.writable else None



    def read(self):
        while True:
            b = os.read(self._fd, max(os.fstat(self._fd).st_size, BUFSIZE))
            if not b:
                break
            ptr = self.buffer.tell()
            self.buffer.seek(0, 2), self.buffer.write(b), self.buffer.seek(ptr)
        self.newlines = 0
        return self.buffer.read()



    def readline(self):
        while self.newlines == 0:
            b = os.read(self._fd, max(os.fstat(self._fd).st_size, BUFSIZE))
            self.newlines = b.count(b"\n") + (not b)
            ptr = self.buffer.tell()
            self.buffer.seek(0, 2), self.buffer.write(b), self.buffer.seek(ptr)
        self.newlines -= 1
        return self.buffer.readline()

# ... 


