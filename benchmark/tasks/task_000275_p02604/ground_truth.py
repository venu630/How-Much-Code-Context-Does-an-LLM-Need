				for ii in range(n):
					d=10**6
					if dx[ii][x]!=-1:
						d=min(d,dx[ii][x])
					else:
						dxx=10**6
						for xx in x:
							dxx=min(dxx,abs(X[ii]-xx))
						dx[ii][x]=dxx
						d=min(d,dxx)
					if dy[ii][y]!=-1:
						d=min(d,dy[ii][y])
					else:
						dyy=10**6
						for yy in y:
							dyy=min(dyy,abs(Y[ii]-yy))
						dy[ii][y]=dyy
						d=min(d,dyy)
					ans+=P[ii]*d
