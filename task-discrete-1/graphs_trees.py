import networkx as nx
import matplotlib.pyplot as plt


G = nx.Graph()
edges = [
    ('A', 'B'), ('A', 'C'), ('B', 'C'), ('B', 'D'),
    ('C', 'E'), ('D', 'E'), ('D', 'F'), ('E', 'F')
]
G.add_edges_from(edges)

print("=== 1. Степени вершин и лемма о рукопожатиях ===")
degrees = dict(G.degree())
for v, d in degrees.items():
    print(f"deg({v}) = {d}")

sum_deg = sum(degrees.values())
print(f"Сумма степеней = {sum_deg}, удвоенное число рёбер (2 * {G.number_of_edges()}) = {2 * G.number_of_edges()}")

print("\n=== 2. Проверка на эйлеровость ===")
odd_vertices = [v for v, d in degrees.items() if d % 2 != 0]
print(f"Вершины с нечётной степенью ({len(odd_vertices)} шт.): {odd_vertices}")
print(f"Есть эйлеров цикл? -> {nx.is_eulerian(G)}")
print(f"Есть эйлеров путь? -> {nx.has_eulerian_path(G)}")

print("\n 3. Кратчайший путь от A до F ")
shortest_path = nx.shortest_path(G, source='A', target='F')
path_length = nx.shortest_path_length(G, source='A', target='F')
print(f"Кратчайший путь: {' -> '.join(shortest_path)} (длина: {path_length})")

print("\n 4. Построение остовного дерева")
spanning_tree = nx.minimum_spanning_tree(G)
tree_edges = list(spanning_tree.edges())
print(f"Рёбра остовного дерева ({len(tree_edges)} шт.): {tree_edges}")


pos = nx.spring_layout(G, seed=15)
plt.figure(figsize=(8, 5))
plt.title("Граф G и его остовное дерево (выделено красным)", fontsize=12, fontweight='bold')

nx.draw_networkx_edges(G, pos, style='dashed', width=1.8, edge_color='#adb5bd', label='Удалённые рёбра')

nx.draw_networkx_edges(G, pos, edgelist=tree_edges, width=3.5, edge_color='#e63946', label='Остовное дерево')

nx.draw_networkx_nodes(G, pos, node_size=1600, node_color='#a8dadc', edgecolors='#1d3557', linewidths=2)
nx.draw_networkx_labels(G, pos, font_size=11, font_weight='bold')

plt.axis('off')
plt.tight_layout()
plt.show()
