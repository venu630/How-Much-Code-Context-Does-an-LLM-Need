import sys
from io import StringIO
import unittest


graphs = []


def dfs(now, visited, matches):

    for next in graphs[now]:

        if str(next) in visited:
            continue

        visited.append(str(next))

        dfs(next, visited, matches)

        if matches[now] == next:
               
            for next2 in graphs[next]:
                if matches[next2] == -1:
                      
                    break
            for before in graphs[now]:
                if matches[before] == -1:
                      
                    break

            [MASK]

        if matches[now] == matches[next] == -1:
              
              
            return

    return False


def resolve():
    global graphs
      input()

          input()    
          input()    

            
    for i, red in enumerate(reds):
        for j, blue in enumerate(blues):
            if red[0] < blue[0] and red[1] < blue[1]:
                graphs[i].append(  )  
                graphs[  ].append(i)  

          
      

    for now in range(n*2):
        dfs(now, visited, matches)

               
    print(int(ans))


class TestClass(unittest.TestCase):
    def assertIO(self, input, output):
            
            
        resolve()
        sys.stdout.seek(0)
          sys.stdout.read()
            
        self.assertEqual(out, output)

    def test_入力例_1(self):
          
 
 
 
 
 
 
          
        self.assertIO(input, output)

    def test_入力例_2(self):
          
 
 
 
 
 
 
          
        self.assertIO(input, output)

    def test_入力例_3(self):
          
 
 
 
 
          
        self.assertIO(input, output)

    def test_入力例_4(self):
          
 
 
 
 
 
 
 
 
 
 
          
        self.assertIO(input, output)

    def test_入力例_5(self):
          
 
 
 
 
 
 
 
 
 
 
          
        self.assertIO(input, output)


if __name__ == "__main__":
    resolve()