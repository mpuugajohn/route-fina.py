""". Delivery Route Management System 
Scenario 
A delivery company operates across several towns. Its backend system needs to understand how 
different locations are connected so that delivery agents can navigate between them.
Your task 
Create a Location class and a DeliveryNetwork class. 
Your system must: 
● Represent towns as vertices in a graph. 
● Represent roads connecting towns as edges. 
● Implement an adjacency list to store the connections. 
● Allow new locations to be added. 
● Allow roads between locations to be added. 
● Implement Breadth-First Search (BFS) to explore connected locations. 
● Implement Depth-First Search (DFS) to explore the network. 
● Display the traversal results from a selected starting location. 
● Use at least six locations in your demonstration."""

class Location:

#Represents a town/location in the delivery network.

    def __init__(self, name: str, region: str = "Central"):
        self.name = name
        self.region = region

    def __repr__(self):
        return f"Location('{self.name}', Region: '{self.region}')"

class DeliveryNetwork:

#Manages towns (vertices) and roads (edges) using an adjacency list graph representation.

    def __init__(self):
        # Dictionary mapping town names to a list of connected neighbor town names
        self.adjacency_list = {}

def add_location(self, location: Location):

#Adds a new location vertex to the network.
        if location.name not in self.adjacency_list:
            self.adjacency_list[location.name] = []
            print(f"[Added Vertex] {location.name}")
        else:
            print(f"[Notice] Location '{location.name}' already exists.")

def add_road(self, loc1: str, loc2: str):

#Adds a bidirectional road edge between two locations.
        if loc1 in self.adjacency_list and loc2 in self.adjacency_list:
            if loc2 not in self.adjacency_list[loc1]:
                self.adjacency_list[loc1].append(loc2)
            if loc1 not in self.adjacency_list[loc2]:
                self.adjacency_list[loc2].append(loc1)
            print(f"[Added Edge] Road connected between {loc1} and {loc2}")
        else:
            print(f"[Error] One or both locations ({loc1}, {loc2}) do not exist in the network.")

def bfs(self,start_name: str):
       
#Explores the delivery network using Breadth-First Search (Queue-based)Ideal for finding the shortest path (fewest road segments) from a hub.
         
    if start_name not in self.adjacency_list:
            print(f"Start location '{start_name}' not found.")
            return []

    visited = set()
    queue = deque([start_name])
    traversal_order = []

    visited.add(start_name)

    while queue:
            current = queue.popleft()
            traversal_order.append(current)

 # Explore neighbors

            for neighbor in self.adjacency_list[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

    return traversal_order

def dfs(self, start_name: str):

#Explores the delivery network using Depth-First Search (Stack-based) Useful for exhaustive route path exploration or checking network connectivity.
        
        if start_name not in self.adjacency_list:
            print(f"Start location '{start_name}' not found.")
            return []

        visited = set()
        stack = [start_name]
        traversal_order = []

        while stack:
            current = stack.pop()
            if current not in visited:
                visited.add(current)
                traversal_order.append(current)


# Push neighbors in reverse order to maintain left-to-right exploration order
                for neighbor in reversed(self.adjacency_list[current]):
                    if neighbor not in visited:
                        stack.append(neighbor)

        return traversal_order

def display_network(self):

#Displays the adjacency list representation of the network.
        print("\n--- Delivery Network Adjacency List ---")
        for town, roads in self.adjacency_list.items():
            print(f"  {town} -> {roads}")
        print("---------------------------------------\n")