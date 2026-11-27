
from enum import IntEnum


      
      
      


      
      

    @staticmethod
        return [Color.RED, Color.BLACK][c.value]


          

          
          
          
          
          

          

        return self.color == Color.RED

        return ('(' + str(self.left) + ', '
                + str(self.value) + ', ' + str(self.right) + ')')


          
          
          
          
          

        pass

        return False

        return 'Leaf'


Leaf = LeafNode()


          

            if node is Leaf:
                  
            if node.value > value:
                  
            elif node.value < value:
                  
            else:
                if not node.valid:
                      

              
            return node

          
          

        if node.right.is_red() and not node.left.is_red():
              
        if node.left.is_red() and node.left.left.is_red():
              
        if node.left.is_red() and node.right.is_red():
              
        return node

          
          
          
          
          
        return x

          
          
          
          
          
        return x

        node.flip_color()
        node.left.flip_color()
        node.right.flip_color()
        return node

            if node is Leaf:
                return
            if node.value > value:
                _remove(node.left)
            elif node.value < value:
                _remove(node.right)
            else:
                  

        _remove(self.root)

            if node is Leaf:
                return 0

            if node.value > max_:
                return _range(node.left)
            elif node.value < min_:
                return _range(node.right)
            else:
                    
                if node.valid:
                      
                return count

        return _range(self.root)

        return str(self.root)


    segments.sort()
      
      
    for seg in segments:
            
        if action == Action.SEARCH:
              
        elif action == Action.ADD:
            tree.add(y)
        elif action == Action.REMOVE:
            tree.remove(y)

    return count


      input()
      

    [MASK]

    print(count_intersections(segs))


if __name__ == '__main__':
    run()