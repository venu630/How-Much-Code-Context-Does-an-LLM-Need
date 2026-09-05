"""
NTC here
"""
 
 

 
 
return int()


return list(map(int,.split()))


    n=iin()
    a1= [1]*(n+1)
    for i in range(2, n+1):
            for j in range(i, n+1, i):
                a1[j]=i
    ans=1
    dp= {}
    for i in range(2, n+1):
        x=i
        ch= {}
        [MASK]
        dp[i]=ch
        ch1=1
        for j in ch.values():
            ch1*= (j+1)
        
        ans+=ch1*i
    
        










    




                

        

 
 
 
 
 
 
 
 
 
    newlines=0
 
        self._fd=file.fileno()
        self.buffer=BytesIO()
        self.writable="x"in file.mode or"r"not in file.mode
        self.write=self.buffer.write if self.writable else None
 
        while True:
            b=
                break
            ptr=self.buffer.tell()
            self.buffer.seek(0,2),,self.buffer.seek(ptr)
        self.newlines=0
        return 
 
        while self.newlines == 0:
            b=
            self.newlines=b.count(b"\n")+ (not b)
            ptr=self.buffer.tell()
            self.buffer.seek(0,2),,self.buffer.seek(ptr)
        self.newlines-=1
        return 
 
            
            self.buffer.truncate(0),self.buffer.seek(0)
 
 
        self.buffer=FastIO(file)
        self.flush=self.buffer.flush
        self.writable=self.buffer.writable
        self.write=lambda s:
        self.read=lambda:.decode("ascii")
        self.readline=lambda:.decode("ascii")
 
    sys.stdin,sys.stdout=IOWrapper(sys.stdin),IOWrapper(sys.stdout)
    input=lambda:.rstrip("\r\n")
 
 
        cProfile.run('main()')
        main()