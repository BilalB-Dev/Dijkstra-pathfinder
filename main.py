from data import graph
from dijkstra import find_shortest_path , get_shortest_path

start = "Tanger"
destination = "Kasr el-Kabir"

distances, previous_nodes = find_shortest_path(graph, start)
path = get_shortest_path(previous_nodes, destination)

print("Shortest path :" , path)
print("Total distance:", distances[destination])