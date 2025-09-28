import uuid
import networkx as nx
import matplotlib.pyplot as plt
import heapq
from typing import List, Optional

class Node:
    """Клас для представлення вузла бінарного дерева"""
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())

class BinaryHeap:
    """Клас для представлення бінарної купи"""
    def __init__(self, heap_type='min'):
        self.heap = []
        self.heap_type = heap_type  # 'min' або 'max'
        
    def insert(self, value):
        """Вставка елемента в купу"""
        if self.heap_type == 'min':
            heapq.heappush(self.heap, value)
        else:
            heapq.heappush(self.heap, -value)  # Для max-heap використовуємо негативні значення
    
    def insert_multiple(self, values):
        """Вставка кількох елементів"""
        for value in values:
            self.insert(value)
    
    def get_heap_array(self):
        """Повертає масив купи"""
        if self.heap_type == 'max':
            return [-x for x in self.heap]  # Повертаємо позитивні значення для max-heap
        return self.heap.copy()
    
    def extract_root(self):
        """Видалення кореня купи"""
        if not self.heap:
            return None
        
        if self.heap_type == 'min':
            return heapq.heappop(self.heap)
        else:
            return -heapq.heappop(self.heap)

def array_to_binary_tree(arr: List[int], heap_type='min') -> Optional[Node]:
    """
    Перетворення масиву купи на бінарне дерево
    
    Для індексу i:
    - лівий нащадок: 2*i + 1
    - правий нащадок: 2*i + 2
    - батько: (i-1) // 2
    """
    if not arr:
        return None
    
    def get_node_color(value, is_root=False, is_leaf=False):
        """Визначення кольору вузла"""
        if is_root:
            return "lightcoral"
        elif is_leaf:
            return "lightgreen"
        else:
            return "lightyellow"
    
    # Створюємо всі вузли
    nodes = []
    for i, value in enumerate(arr):
        is_root = (i == 0)
        is_leaf = (2*i + 1 >= len(arr))  # Немає лівого нащадка
        color = get_node_color(value, is_root, is_leaf)
        nodes.append(Node(value, color))
    
    # Встановлюємо зв'язки між вузлами
    for i in range(len(arr)):
        left_idx = 2 * i + 1
        right_idx = 2 * i + 2
        
        if left_idx < len(arr):
            nodes[i].left = nodes[left_idx]
        if right_idx < len(arr):
            nodes[i].right = nodes[right_idx]
    
    return nodes[0] if nodes else None

def add_edges(graph, node, pos, x=0, y=0, layer=1):
    """Додавання ребер до графа (з оригінального коду)"""
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph

def draw_tree(tree_root, title="Binary Tree"):
    """Візуалізація бінарного дерева (з оригінального коду)"""
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=(10, 6))
    nx.draw(tree, pos=pos, labels=labels, arrows=False, 
            node_size=2500, node_color=colors, font_size=12, font_weight='bold')
    plt.title(title, fontsize=16, fontweight='bold')
    plt.show()

def visualize_binary_heap(heap_array: List[int], heap_type='min', title=None):
    """
    Основна функція для візуалізації бінарної купи
    
    Args:
        heap_array: Масив, що представляє купу
        heap_type: Тип купи ('min' або 'max')
        title: Заголовок для візуалізації
    """
    if not heap_array:
        print("Купа порожня!")
        return
    
    # Створюємо бінарне дерево з масиву
    root = array_to_binary_tree(heap_array, heap_type)
    
    # Формуємо заголовок
    if title is None:
        title = f"Binary {heap_type.upper()}-Heap: {heap_array}"
    
    # Візуалізуємо дерево
    draw_tree(root, title)

def demonstrate_heap_operations():
    """Демонстрація операцій з купою та їх візуалізації"""
    print("=== Демонстрація бінарної купи ===\n")
    
    # 1. MIN-HEAP
    print("1. Створення MIN-HEAP:")
    min_heap = BinaryHeap('min')
    values = [4, 7, 2, 9, 1, 5, 3, 8, 6]
    
    print(f"Вставляємо значення: {values}")
    min_heap.insert_multiple(values)
    
    heap_array = min_heap.get_heap_array()
    print(f"Результуючий масив купи: {heap_array}")
    
    visualize_binary_heap(heap_array, 'min', 
                         f"MIN-Heap після вставки {values}")
    
    # 2. MAX-HEAP
    print("\n2. Створення MAX-HEAP:")
    max_heap = BinaryHeap('max')
    max_heap.insert_multiple(values)
    
    heap_array = max_heap.get_heap_array()
    print(f"Результуючий масив купи: {heap_array}")
    
    visualize_binary_heap(heap_array, 'max', 
                         f"MAX-Heap після вставки {values}")
    
    # 3. Видалення кореня
    print("\n3. Видалення кореня з MIN-HEAP:")
    extracted = min_heap.extract_root()
    print(f"Видалений елемент: {extracted}")
    
    heap_array = min_heap.get_heap_array()
    print(f"Купа після видалення: {heap_array}")
    
    visualize_binary_heap(heap_array, 'min', 
                         f"MIN-Heap після видалення кореня ({extracted})")

def interactive_heap_builder():
    """Інтерактивний конструктор купи"""
    print("=== Інтерактивний конструктор купи ===")
    
    heap_type = input("Оберіть тип купи (min/max): ").lower()
    if heap_type not in ['min', 'max']:
        heap_type = 'min'
    
    print("Введіть числа для додавання в купу (через пробіл):")
    try:
        numbers = list(map(int, input().split()))
        if not numbers:
            print("Не введено жодного числа!")
            return
            
        heap = BinaryHeap(heap_type)
        heap.insert_multiple(numbers)
        
        heap_array = heap.get_heap_array()
        print(f"Створена купа: {heap_array}")
        
        visualize_binary_heap(heap_array, heap_type, 
                             f"User {heap_type.upper()}-Heap: {numbers}")
        
        # Додаткові операції
        while True:
            print("\nДоступні операції:")
            print("1. Додати елемент")
            print("2. Видалити корінь")
            print("3. Показати поточну купу")
            print("4. Вийти")
            
            choice = input("Ваш вибір: ")
            
            if choice == '1':
                try:
                    new_val = int(input("Введіть значення для додавання: "))
                    heap.insert(new_val)
                    heap_array = heap.get_heap_array()
                    print(f"Оновлена купа: {heap_array}")
                    visualize_binary_heap(heap_array, heap_type, 
                                         f"Після додавання {new_val}")
                except ValueError:
                    print("Некоректне значення!")
                    
            elif choice == '2':
                extracted = heap.extract_root()
                if extracted is not None:
                    heap_array = heap.get_heap_array()
                    print(f"Видалено: {extracted}")
                    print(f"Оновлена купа: {heap_array}")
                    if heap_array:
                        visualize_binary_heap(heap_array, heap_type, 
                                             f"Після видалення {extracted}")
                else:
                    print("Купа порожня!")
                    
            elif choice == '3':
                heap_array = heap.get_heap_array()
                print(f"Поточна купа: {heap_array}")
                if heap_array:
                    visualize_binary_heap(heap_array, heap_type)
                    
            elif choice == '4':
                break
            else:
                print("Некоректний вибір!")
                
    except ValueError:
        print("Помилка введення! Використайте тільки цілі числа.")

def analyze_heap_properties():
    """Аналіз властивостей купи"""
    print("=== Аналіз властивостей бінарної купи ===")
    
    # Створюємо приклади куп
    examples = [
        ([1, 3, 6, 5, 2, 8], "min"),
        ([10, 8, 9, 4, 7, 5], "max"),
        ([1], "min"),
        ([5, 4, 3, 2, 1], "max")
    ]
    
    for i, (heap_arr, heap_type) in enumerate(examples, 1):
        print(f"\nПриклад {i}: {heap_type.upper()}-Heap = {heap_arr}")
        
        # Перевіряємо властивості купи
        is_valid = check_heap_property(heap_arr, heap_type)
        print(f"Властивість купи виконується: {'✓' if is_valid else '✗'}")
        
        # Показуємо структуру
        print("Структура:")
        for j, val in enumerate(heap_arr):
            left_child = 2*j + 1
            right_child = 2*j + 2
            
            children = []
            if left_child < len(heap_arr):
                children.append(f"L:{heap_arr[left_child]}")
            if right_child < len(heap_arr):
                children.append(f"R:{heap_arr[right_child]}")
                
            children_str = ", ".join(children) if children else "листок"
            print(f"  {val} -> {children_str}")
        
        visualize_binary_heap(heap_arr, heap_type, 
                             f"Приклад {i}: {heap_type.upper()}-Heap")

def check_heap_property(heap_arr, heap_type):
    """Перевірка властивості купи"""
    for i in range(len(heap_arr)):
        left_child = 2*i + 1
        right_child = 2*i + 2
        
        if left_child < len(heap_arr):
            if heap_type == 'min' and heap_arr[i] > heap_arr[left_child]:
                return False
            if heap_type == 'max' and heap_arr[i] < heap_arr[left_child]:
                return False
                
        if right_child < len(heap_arr):
            if heap_type == 'min' and heap_arr[i] > heap_arr[right_child]:
                return False
            if heap_type == 'max' and heap_arr[i] < heap_arr[right_child]:
                return False
    
    return True

def main():
    """Головна функція"""
    print("Візуалізація бінарної купи")
    print("=" * 30)
    
    while True:
        print("\nОберіть режим:")
        print("1. Демонстрація операцій з купою")
        print("2. Інтерактивний конструктор купи")
        print("3. Аналіз властивостей купи")
        print("4. Приклад з оригінального коду")
        print("5. Вихід")
        
        choice = input("Ваш вибір: ").strip()
        
        if choice == '1':
            demonstrate_heap_operations()
        elif choice == '2':
            interactive_heap_builder()
        elif choice == '3':
            analyze_heap_properties()
        elif choice == '4':
            # Оригінальний приклад
            root = Node(0)
            root.left = Node(4)
            root.left.left = Node(5)
            root.left.right = Node(10)
            root.right = Node(1)
            root.right.left = Node(3)
            draw_tree(root, "Оригінальний приклад")
        elif choice == '5':
            break
        else:
            print("Некоректний вибір!")

if __name__ == "__main__":
    main()