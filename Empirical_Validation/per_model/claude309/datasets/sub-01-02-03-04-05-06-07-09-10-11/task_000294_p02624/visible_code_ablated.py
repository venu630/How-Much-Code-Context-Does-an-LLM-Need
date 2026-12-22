"""
NTC here
"""
 
 
    n=iin()
    a1= [1]*(n+1)
                a1[j]=i
    ans=1
    dp= {}
        x=i
        ch= {}
        [MASK]
        dp[i]=ch
        ch1=1
            ch1*= (j+1)
        ans+=ch1*i
    
    newlines=0
        self._fd=file.fileno()
        self.buffer=BytesIO()
        self.writable="x"in file.mode or"r"not in file.mode
        self.write=self.buffer.write if self.writable else None
            b=
                
            ptr=self.buffer.tell()
            self.buffer.seek(0,2),,self.buffer.seek(ptr)
        self.newlines=0
         
            b=
            self.newlines=b.count(b"\n")+ (not b)
            ptr=self.buffer.tell()
            self.buffer.seek(0,2),,self.buffer.seek(ptr)
        self.newlines-=1
         
            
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