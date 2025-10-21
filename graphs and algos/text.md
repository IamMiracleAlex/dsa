# Graphs

## Definition
Graph consists of a finite set of vertices (or nodes) and a set of edges which connet a pair of nodes.

## Terminologies
- Vertices (Vertex): These are the nodes of the graph
- Edge: The edge is the line that connets pairs of vertices
- Unweighted graph: A graph which does not have a weight associated with any edge
- Weighted graph: A graph which has a weight associated with any edge
- Undirected graph: Here, the edges of the graph do not have a direction associated with them
- Directed graph: If the edges in a graph have a direction associated with them
- Cyclic graph: A graph which has at least one loop
- Acyclic graph: A graph with no loop
- Tree: it is a special case of a directed acyclic graph

## Types of Graphs
1. Directed graphs
   1. Weighted graphs
      - Positive
      - Negative 
   2. Unweighted graphs
2. Undirected graphs
   1. Weighted graphs
      - Positive
      - Negative 
   2. Unweighted graphs

## Graph Traversal
1. Breadth first search - BFS is an algorithm for traversing graph data structure. It start at some arbitrary node of a graph and explores the neighbour nodes (which are at the current level) first, before moving to the next level neighbors

2. Depth First search - is an algorithm for traversing a graph data structure which starts selecting some arbitrary node and explores as far as possible along each edge before backtracking.


# Miscellanous Graph related ALgorithms

## Toplogical Sort
Topoligical sort: Sorts given actions in such a way that there is a dependency of one action on another, then the dependent action always comes later than its parent action.

## Single Source Shortest Path Problem
A single source problem is about finding a path between a given vertex (called source) to all other vertices in a graph such that the total distance between them (source ans destination) is minimum.
**The problem:**
- There are five offices in different cities
- Travel costs between these cities are known
- Find the cheapest way from head office to branches in different cities.

## Algorithms for solving single source shortest path problem
- ### Breadth first search.
This can help to find the shortest path in an unweighted graph.
Take not that BFS does not give the best solution for weighted graphs, whether directed or not directed.

- ### Dijkstra's Algorithm -
This can be used to find the shortest path in a weighteg graph.
Note: This algorithm does not work with negative cycles (i.e total negative weights)
This algorithm works for all shortest path problems except negative cycles

- ### Belman Ford Algorithm - 
Bellman Ford algorithm is used to find single source shortest path problem. If there is a negative cycle it catches it and report its existence.
This is another graph algorithm used to solve the shortest path problem. This algorithm works for all shortest path probelems including negative cycles, weighted and unweighted graphs, directed or non directed graphs.


## All Pairs Shortedt Path Problem
All pair shortest path problem is about finding a path between every vertex to all other vertices in a graph such that the total distance between them (source and destination) is minimum.
**The problem:**
- There are five offices in different cities
- Travel costs between these cities are known
- Find the cheapest way to reach each office from **every other office**.

## Algorithms for solving all pairs shortest path problem
- ### Floyd Warshall Algorithm.
This is algorithm is used to calculate the all pairs shortedt path problem.
It returns all the values as a matrix or n x n array

## Minimu SPanning Tree
A minimum spanning tree is a subset of the edges of connected, weighted and undirected graph which:
- Connects all vertices together
- No cycle
- Minimum total edge

**The problem:**
- There are five islands - we want to connect them with bridges
- The cost of bridges between islands varies based on different factors
- Which bridge should be constructed so that all islands are accessible and the cost is minimum


## Disjoint Set (Data structure)
Definiton:
It is a data structure that keeps track of set of elememts which are partitioned into a number of disjoint and non overlapping sets and each have representative which helps in identifying that set.

### Operations on a disjoint set
- Make set: Used to create an initial set
- Union: Used to merge two sets
- Find Set: returns the name of the set in which a value is located in


## Algorithms for solving minimum spanning tree problem
- ### Kruskal's Algorithm.
It is a greedy alogrithm.
It finds the minimum spanning tree for weighted graphs in two ways
 - It adds increasing cost edges
 - Avoid any cycle at each step

- ### Prims's Algorithm.
It is a greedy alogrithm.
It find the minimum spanning tree for weighted undirected graphs in following ways.
- Take any vertex as a source, set its weight to 0 and all other vertices' weight to infinity
- For every adjacent vertices if the current weight is more than current edge then we set it to current edge.
- Then we mark current vertex as visited
- Repeat these steps for all vertices in increasing order of weight.

### Kruskal vs Prim's (Differences)
#### Kruskal
- This concentrates on Edges
- Finalizes edge in each iteration
  
#### Prims
- Concentrates on Vertices
- Finalizes vertex in each iteration
  
### Kruskal Algorithm Application
- Landing cables
- TV networks
- Tour operations
- LAN Networks
- A network of pipes for drinking water or natural gas
- An electric grid
- Single Link cluster
  
### Prim Algorithm Applications
- Network for roads and rail tracks connecting all the cities
- Irrigatio channels and placing microwave towers
- Designing a fiber optic grid or ICs
- Traveling salesman problem
- Cluster analysis
- Pathfinding algorithms used in Artificial intelligence