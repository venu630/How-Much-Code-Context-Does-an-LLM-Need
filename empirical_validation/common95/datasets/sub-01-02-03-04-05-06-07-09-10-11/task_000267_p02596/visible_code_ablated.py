    k=int()
    [MASK]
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

    main()