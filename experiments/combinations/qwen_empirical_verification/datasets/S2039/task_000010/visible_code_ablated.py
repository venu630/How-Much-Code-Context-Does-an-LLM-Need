if PYDEV=="True":
    
    """An DirectedGraph g contains a dictionary (g.neighbor_dict) which
    maps node identifiers (keys) to lists of neighboring nodes (values).
    g.neighbor_dict[node] returns a list [node2, node3, node4] of neighbors.
    Node identifiers can be any non-mutable Python type (e.g., integers,
    tuples, strings, but not lists)."""
        """ UndirectedGraph() creates an empty graph g.
        g.neighbor_dict starts as an empty dictionary.  When nodes are
        added, the corresponding values need to be inserted into lists."""
         
         
        """Does not use the dict.keys() method, which would generate a 
        new list of all nodes each time this is called."""
           
        """ Uses HasNode(node) to determine if node has already been added.
            Optional argument position is for later drawing. Positions are
            in range [0.0, 1.0] and represent fractions of drawing window size.
            Color is also for drawing.
        """
        if( self.HasNode(node) ):
            
         
        
        """
    Add node1 and node2 to network first if necessary.
    Adds new edge node1 -> node2 with length 'length'
    """
        if( not self.HasNode(node1) ):
            self.AddNode(node1)
        if( not self.HasNode(node2) ):
            self.AddNode(node2)
        
        neighbors.append((node2,length))
        
        """ Get explorationn status of node """
         
        """ Get a neighbor node which is still unexplored. If none exists,
            return -1 """
            if( not self.GetExplored(neighbor) ):
                 
        
        """ Mark node as explored """
        
        """g.GetNodes() returns all nodes (keys) in neighbor_dict"""
         
        """g.GetNeighbors(node) returns a copy of the list of neighbors of
        the specified node.  A copy is returned (using the [:] operator) so
        that the user does not inadvertently change the neighbor list."""
         
            result.append(neighbor[0])
         
        """ Get length of edge from node1 to node2 """
        
        
            if( neighbor[0] == node2 ):
                 
         
        """ Return number of explored nodes """
        
            if( value ): 
         
        """ Returns degree of node, i.e. number of edges connected to it
        """
         
        """ Returns list of nodes, ordered by degree
        """
         
        
            result.append((node,self.GetDegree(node)))
          
        """ Returns list of all edges
        """
         
        
            
                result.append((node,neighbor))
         
    """ Implement 'naive' Dijktstra's algorithm (no heaps) for graph 'graph'
        and start vertex s """
    
     
     
    
    [MASK]
        if( node not in A.keys() ):
            
     

    G.AddNode(city)

        
    G.AddEdge(city1,city2,cost1)
    G.AddEdge(city2,city1,cost2)
    
