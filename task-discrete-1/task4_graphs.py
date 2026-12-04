import networkx as nx

G = nx.Graph()
edges = [
    ('A', 'B'), ('A', 'C'), ('B', 'C'), ('B', 'D'),
    ('C', 'E'), ('D', 'E'), ('D', 'F'), ('E', 'F')
]
G.add_edges_from(edges)

print("=== Результаты расчёта (Задача 4: Теория графов) ===")
degrees = dict(G.degree())
print("1. Степени вершин:", degrees)
print(f"   Сумма степеней = {sum(degrees.values())}, 2 * |E| = {2 * G.number_of_edges()}")

print(f"2. Есть эйлеров цикл? -> {nx.is_eulerian(G)}")
print(f"   Есть эйлеров путь? -> {nx.has_eulerian_path(G)}")

path = nx.shortest_path(G, source='A', target='F')
length = nx.shortest_path_length(G, source='A', target='F')
print(f"3. Кратчайший путь от A до F: {' -> '.join(path)} (длина: {length})")

tree = nx.minimum_spanning_tree(G)
print(f"4. Рёбра остовного дерева ({tree.number_of_edges()} шт.): {list(tree.edges())}")
