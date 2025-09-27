import heapq

import networkx as nx
import matplotlib.pyplot as plt

# ваговий граф
G = nx.Graph()
edges = [
    ("A", "B", 4), ("A", "C", 2), ("B", "C", 1), ("B", "D", 5),
    ("C", "D", 8), ("C", "E", 10), ("D", "E", 2), ("D", "F", 6),
    ("E", "F", 2), ("F", "G", 1), ("E", "G", 3)
]

for u, v, w in edges:
    G.add_edge(u, v, weight=w)

# Реалізація алгоритму Дейкстри
def dijkstra(graph, start):

    # словник з найкоротшими відстанями, спершу всі inf крім старту
    shortest_paths = {vertex: float('infinity') for vertex in graph}
    shortest_paths[start] = 0

    # словник для відновлення шляху
    previous_nodes = {vertex: None for vertex in graph}
    # купа
    priority_queue = [(0, start)]
    while priority_queue:
        # взяти вузол з найменшою відстанню
        current_distance, current_vertex = heapq.heappop(priority_queue)

        # якщо вже знайшли коротший шлях, пропускаємо
        if current_distance > shortest_paths[current_vertex]:
            continue

        for neighbor in graph.neighbors(current_vertex):
            weight = graph[current_vertex][neighbor]['weight']
            # порахувати відстань
            distance = current_distance + weight

            # оновити якщо менша
            if distance < shortest_paths[neighbor]:
                shortest_paths[neighbor] = distance
                previous_nodes[neighbor] = current_vertex
                # додати сусіда в чергу пріоритетів
                heapq.heappush(priority_queue, (distance, neighbor))

        # відновлення шляху
        paths = {}
        for vertex in graph:
            path = []
            current = vertex
            while current is not None:
                path.insert(0, current)
                current = previous_nodes[current]
            paths[vertex] = path

    return shortest_paths, paths


# Використання алгоритму Дейкстри
shortest_paths, paths = dijkstra(G, "A")
print("Найкоротші відстані:", shortest_paths)
print("Шляхи до кожної вершини:")
for vertex, path in paths.items():
    print(f"{vertex}: {' -> '.join(path)}")

# Візуалізація графа
pos = nx.spring_layout(G)  # Positions for all nodes
nx.draw_networkx_nodes(G, pos, node_size=700)
nx.draw_networkx_edges(G, pos, width=2)
edge_labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)
nx.draw_networkx_labels(G, pos, font_size=20, font_family="sans-serif")

plt.axis("off")
plt.show()
