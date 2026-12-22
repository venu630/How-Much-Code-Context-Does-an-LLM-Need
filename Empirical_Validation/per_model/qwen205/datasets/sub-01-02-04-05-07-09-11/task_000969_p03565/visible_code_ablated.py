


setrecursionlimit(1000000)


def main():
	s=input()[:-1]
	t=input()[:-1]
		flag=True
				flag=False
				
		[MASK]
	print('UNRESTORABLE')


def factorization(n):
	arr= []
	temp=n
			cnt=0
				cnt+=1
				temp//=i
			arr.append([i,cnt])

		arr.append([temp,1])

		arr.append([n,1])

	 

def zip(a):
	mae=a[0]
	ziparray= [mae]
			ziparray.append(a[i])
			mae=a[i]
	 

def is_prime(n):
	 

			 

	 

def list_replace(n,f,t):
	         

def base_10_to_n(X, n):
	X_dumy=X
	out=''
		out=str(X_dumy%n)+out
		X_dumy=int(X_dumy/n)
	
	 

def lcm(numbers):
     

def lcm_base(x, y):
     

class Queue():
	def __init__(self):
		self.q=deque([])
	def push(self,i):
		self.q.append(i)
	def pop(self):
		 
	def size(self):
		 
	def debug(self):
		 

class Stack():
	def __init__(self):
		self.q= []
	def push(self,i):
		self.q.append(i)
	def pop(self):
		 
	def size(self):
		 
	def debug(self):
		 

class graph():
	def __init__(self):
		self.graph=defaultdict(list)
	def addnode(self,l):
		f,t=l[0],l[1]
		self.graph[f].append(t)
		self.graph[t].append(f)
	def rmnode(self,l):
		f,t=l[0],l[1]
		self.graph[f].remove(t)
		self.graph[t].remove(f)
	def linked(self,f):
		 

class dgraph():
	def __init__(self):
		self.graph=defaultdict(set)
	def addnode(self,l):
		f,t=l[0],l[1]
		self.graph[f].append(t)
	def rmnode(self,l):
		f,t=l[0],l[1]
		self.graph[f].remove(t)
	def linked(self,f):
		 

class PriorityQueue():
	def __init__(self):
		self.queue= []
	def push(self,i):
		heapq.heappush(self.queue,-i)
	def pop(self):
		
	def sum(self):
		

main()