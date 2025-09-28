import heapq
import math
from collections import defaultdict
import matplotlib.pyplot as plt
import networkx as nx

class Graph:
    """Клас для представлення зваженого графа"""
    
    def __init__(self, directed=False):
        self.graph = defaultdict(list)  # Список суміжності
        self.vertices = set()
        self.directed = directed
        
    def add_vertex(self, vertex):
        """Додавання вершини"""
        self.vertices.add(vertex)
        
    def add_edge(self, u, v, weight):
        """Додавання ребра з вагою"""
        self.vertices.add(u)
        self.vertices.add(v)
        self.graph[u].append((v, weight))
        
        if not self.directed:
            self.graph[v].append((u, weight))
            
    def get_neighbors(self, vertex):
        """Отримання сусідів вершини"""
        return self.graph[vertex]
        
    def get_vertices(self):
        """Отримання всіх вершин"""
        return list(self.vertices)
        
    def display_graph(self):
        """Виведення графа"""
        print("Структура графа:")
        for vertex in sorted(self.vertices):
            neighbors = self.graph[vertex]
            if neighbors:
                print(f"{vertex}: {neighbors}")
            else:
                print(f"{vertex}: []")

class BinaryHeap:
    """Бінарна купа (мін-купа) для оптимізації алгоритму Дейкстри"""
    
    def __init__(self):
        self.heap = []
        self.positions = {}  # Позиції елементів у купі
        
    def is_empty(self):
        """Перевірка чи купа порожня"""
        return len(self.heap) == 0
        
    def push(self, distance, vertex):
        """Додавання елемента до купи"""
        heapq.heappush(self.heap, (distance, vertex))
        
    def pop(self):
        """Видалення та повернення мінімального елемента"""
        if self.heap:
            return heapq.heappop(self.heap)
        return None
        
    def size(self):
        """Розмір купи"""
        return len(self.heap)

class DijkstraAlgorithm:
    """Реалізація алгоритму Дейкстри з бінарною купою"""
    
    def __init__(self, graph):
        self.graph = graph
        
    def dijkstra(self, start_vertex):
        """
        Алгоритм Дейкстри для знаходження найкоротших шляхів
        Повертає: (distances, previous) - відстані та попередні вершини
        """
        # Ініціалізація
        distances = {vertex: math.inf for vertex in self.graph.get_vertices()}
        previous = {vertex: None for vertex in self.graph.get_vertices()}
        visited = set()
        
        # Відстань до початкової вершини = 0
        distances[start_vertex] = 0
        
        # Бінарна купа для оптимізації вибору вершини з мінімальною відстанню
        min_heap = BinaryHeap()
        min_heap.push(0, start_vertex)
        
        print(f"Початок алгоритму Дейкстри з вершини {start_vertex}")
        print("-" * 50)
        
        step = 1
        
        while not min_heap.is_empty():
            # Вибираємо вершину з мінімальною відстанню
            current_distance, current_vertex = min_heap.pop()
            
            # Якщо вершина вже оброблена, пропускаємо
            if current_vertex in visited:
                continue
                
            # Позначаємо як відвідану
            visited.add(current_vertex)
            
            print(f"Крок {step}: Обробляємо вершину {current_vertex} (відстань: {current_distance})")
            
            # Перевіряємо всіх сусідів
            for neighbor, weight in self.graph.get_neighbors(current_vertex):
                if neighbor not in visited:
                    # Обчислюємо нову відстань
                    new_distance = distances[current_vertex] + weight
                    
                    # Якщо знайшли коротший шлях
                    if new_distance < distances[neighbor]:
                        distances[neighbor] = new_distance
                        previous[neighbor] = current_vertex
                        min_heap.push(new_distance, neighbor)
                        
                        print(f"  Оновлено відстань до {neighbor}: {new_distance} (через {current_vertex})")
            
            step += 1
            
        return distances, previous
    
    def get_shortest_path(self, start, end, previous):
        """Відновлення найкоротшого шляху"""
        path = []
        current = end
        
        while current is not None:
            path.append(current)
            current = previous[current]
            
        path.reverse()
        
        # Перевіряємо чи існує шлях
        if path[0] != start:
            return []
            
        return path
    
    def print_results(self, start_vertex, distances, previous):
        """Виведення результатів"""
        print(f"\nРезультати алгоритму Дейкстри від вершини {start_vertex}:")
        print("=" * 60)
        
        print("Найкоротші відстані:")
        for vertex in sorted(distances.keys()):
            dist = distances[vertex]
            if dist == math.inf:
                print(f"До {vertex}: недосяжна")
            else:
                print(f"До {vertex}: {dist}")
                
        print("\nНайкоротші шляхи:")
        for vertex in sorted(distances.keys()):
            if vertex != start_vertex and distances[vertex] != math.inf:
                path = self.get_shortest_path(start_vertex, vertex, previous)
                path_str = " → ".join(map(str, path))
                print(f"До {vertex}: {path_str} (відстань: {distances[vertex]})")

def create_sample_graph():
    """Створення прикладу графа"""
    g = Graph()
    
    # Додаємо ребра з вагами
    edges = [
        ('A', 'B', 4), ('A', 'C', 2),
        ('B', 'C', 1), ('B', 'D', 5),
        ('C', 'D', 8), ('C', 'E', 10),
        ('D', 'E', 2), ('D', 'F', 6),
        ('E', 'F', 3)
    ]
    
    for u, v, w in edges:
        g.add_edge(u, v, w)
    
    return g

def create_complex_graph():
    """Створення більш складного графа"""
    g = Graph()
    
    # Складніший граф з більшою кількістю вершин
    edges = [
        ('S', 'A', 7), ('S', 'B', 2), ('S', 'C', 3),
        ('A', 'B', 3), ('A', 'D', 4),
        ('B', 'D', 4), ('B', 'H', 1),
        ('C', 'L', 2),
        ('D', 'F', 5),
        ('F', 'H', 3),
        ('G', 'H', 2),
        ('I', 'L', 4), ('I', 'J', 6), ('I', 'K', 4),
        ('J', 'L', 4), ('J', 'K', 4),
        ('K', 'L', 5)
    ]
    
    for u, v, w in edges:
        g.add_edge(u, v, w)
    
    return g

def visualize_graph_with_paths(graph, start_vertex, distances, previous):
    """Візуалізація графа з найкоротшими шляхами"""
    try:
        # Створюємо NetworkX граф
        G = nx.Graph()
        
        # Додаємо ребра
        for vertex in graph.get_vertices():
            for neighbor, weight in graph.get_neighbors(vertex):
                G.add_edge(vertex, neighbor, weight=weight)
        
        # Налаштування візуалізації
        plt.figure(figsize=(12, 8))
        pos = nx.spring_layout(G, seed=42)
        
        # Малюємо всі ребра
        nx.draw_networkx_edges(G, pos, alpha=0.6, width=1, edge_color='gray')
        
        # Малюємо найкоротші шляхи
        dijkstra = DijkstraAlgorithm(graph)
        for end_vertex in graph.get_vertices():
            if end_vertex != start_vertex and distances[end_vertex] != math.inf:
                path = dijkstra.get_shortest_path(start_vertex, end_vertex, previous)
                path_edges = [(path[i], path[i+1]) for i in range(len(path)-1)]
                nx.draw_networkx_edges(G, pos, edgelist=path_edges, 
                                     edge_color='red', width=3, alpha=0.8)
        
        # Малюємо вершини
        node_colors = ['red' if v == start_vertex else 'lightblue' for v in G.nodes()]
        nx.draw_networkx_nodes(G, pos, node_color=node_colors, 
                             node_size=1000, alpha=0.9)
        
        # Додаємо підписи вершин
        nx.draw_networkx_labels(G, pos, font_size=12, font_weight='bold')
        
        # Додаємо ваги ребер
        edge_labels = nx.get_edge_attributes(G, 'weight')
        nx.draw_networkx_edge_labels(G, pos, edge_labels, font_size=10)
        
        plt.title(f'Найкоротші шляхи від вершини {start_vertex}', fontsize=16)
        plt.axis('off')
        plt.tight_layout()
        plt.show()
        
    except ImportError:
        print("Для візуалізації потрібні бібліотеки matplotlib та networkx")
        print("Встановіть їх: pip install matplotlib networkx")

def performance_analysis():
    """Аналіз продуктивності алгоритму"""
    import time
    import random
    
    print("Аналіз продуктивності алгоритму Дейкстри")
    print("=" * 50)
    
    sizes = [10, 50, 100, 200]
    
    for size in sizes:
        # Створюємо випадковий граф
        g = Graph()
        vertices = [f"V{i}" for i in range(size)]
        
        # Додаємо випадкові ребра
        for i in range(size):
            for j in range(i+1, min(i+5, size)):  # Обмежуємо кількість з'єднань
                if random.random() < 0.7:  # 70% ймовірність ребра
                    weight = random.randint(1, 20)
                    g.add_edge(vertices[i], vertices[j], weight)
        
        # Вимірюємо час виконання
        dijkstra = DijkstraAlgorithm(g)
        start_time = time.time()
        distances, previous = dijkstra.dijkstra(vertices[0])
        end_time = time.time()
        
        execution_time = (end_time - start_time) * 1000  # в мілісекундах
        print(f"Розмір графа: {size} вершин, Час виконання: {execution_time:.2f} мс")

def interactive_demo():
    """Інтерактивна демонстрація"""
    print("=== Інтерактивна демонстрація алгоритму Дейкстри ===")
    print("1. Простий граф")
    print("2. Складний граф")
    print("3. Створити власний граф")
    print("4. Аналіз продуктивності")
    
    choice = input("Оберіть варіант (1-4): ").strip()
    
    if choice == "1":
        graph = create_sample_graph()
        start_vertex = 'A'
        
    elif choice == "2":
        graph = create_complex_graph()
        start_vertex = 'S'
        
    elif choice == "3":
        graph = Graph()
        print("Створення власного графа:")
        print("Введіть ребра у форматі: вершина1 вершина2 вага")
        print("Для завершення введіть 'done'")
        
        while True:
            edge_input = input("Ребро: ").strip()
            if edge_input.lower() == 'done':
                break
            try:
                parts = edge_input.split()
                if len(parts) == 3:
                    u, v, weight = parts[0], parts[1], int(parts[2])
                    graph.add_edge(u, v, weight)
                    print(f"Додано ребро {u} - {v} з вагою {weight}")
            except ValueError:
                print("Невірний формат! Використайте: вершина1 вершина2 вага")
        
        if graph.get_vertices():
            start_vertex = input(f"Початкова вершина {graph.get_vertices()}: ").strip()
        else:
            print("Граф порожній!")
            return
            
    elif choice == "4":
        performance_analysis()
        return
    else:
        print("Використовується простий граф за замовчуванням")
        graph = create_sample_graph()
        start_vertex = 'A'
    
    # Виконання алгоритму
    print(f"\nГраф містить {len(graph.get_vertices())} вершин")
    graph.display_graph()
    
    dijkstra = DijkstraAlgorithm(graph)
    distances, previous = dijkstra.dijkstra(start_vertex)
    dijkstra.print_results(start_vertex, distances, previous)
    
    # Пропонуємо візуалізацію
    viz_choice = input("\nПоказати візуалізацію графа? (y/n): ").lower()
    if viz_choice == 'y':
        visualize_graph_with_paths(graph, start_vertex, distances, previous)

def main():
    """Головна функція"""
    print("Алгоритм Дейкстри з бінарною купою")
    print("=" * 40)
    
    interactive_demo()

if __name__ == "__main__":
    main()