import heapq
def find_shortest_path(graph, start):
    distances_from_source = {node: float('inf') for node in graph}
    distances_from_source[start] = 0
    previous_nodes = {node: None for node in graph}
    visited = set()
    to_visit = [(0, start)]

    while to_visit:
        current_distance, current_node = heapq.heappop(to_visit)

        if current_node in visited :
            continue

        for neighbor , weight in graph[current_node].items():
            if neighbor in visited:
                continue

            distance = current_distance + weight

            if distance < distances_from_source[neighbor]:
                distances_from_source[neighbor] = distance
                previous_nodes[neighbor] = current_node
                heapq.heappush(to_visit, (distance, neighbor))

            visited.add(current_node)

    return distances_from_source, previous_nodes

def get_shortest_path(previous_nodes, destination):
    path=[]
    current_node = destination

    while current_node is not None:
        path.append(current_node)
        current_node = previous_nodes[current_node]

    path.reverse()
    return path

