import uuid
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque
import time
import colorsys

class Node:
    """Клас для представлення вузла бінарного дерева"""
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())
        self.visit_order = None  # Порядок відвідування

class BinaryTree:
    """Клас для створення та управління бінарним деревом"""
    def __init__(self):
        self.root = None
        self.nodes = []
    
    def insert(self, key):
        """Вставка нового вузла"""
        if self.root is None:
            self.root = Node(key)
            self.nodes.append(self.root)
        else:
            self._insert_iterative(self.root, key)
    
    def _insert_iterative(self, root, key):
        """Ітеративна вставка"""
        queue = deque([root])
        
        while queue:
            node = queue.popleft()
            
            if not node.left:
                node.left = Node(key)
                self.nodes.append(node.left)
                return
            elif not node.right:
                node.right = Node(key)
                self.nodes.append(node.right)
                return
            else:
                queue.append(node.left)
                queue.append(node.right)
    
    def reset_colors(self):
        """Скидання кольорів всіх вузлів"""
        for node in self.nodes:
            node.color = "#E6E6FA"  # Світло-сірий за замовчуванням
            node.visit_order = None

def generate_color_gradient(n):
    """Генерація градієнта кольорів від темних до світлих відтінків"""
    colors = []
    for i in range(n):
        # Використовуємо HSV для створення красивого градієнта
        hue = 0.6 + (0.3 * i / n)  # Від синього до зеленого
        saturation = 0.8
        value = 0.3 + (0.7 * i / n)  # Від темного до світлого
        
        rgb = colorsys.hsv_to_rgb(hue, saturation, value)
        hex_color = "#{:02x}{:02x}{:02x}".format(
            int(rgb[0] * 255), int(rgb[1] * 255), int(rgb[2] * 255)
        )
        colors.append(hex_color)
    
    return colors

def depth_first_traversal_preorder(root):
    """Обхід у глибину (Pre-order) з використанням стеку"""
    if not root:
        return []
    
    visited_nodes = []
    stack = [root]
    
    print("=== Pre-order DFS (стек) ===")
    print("Стек: [корінь] -> обробляємо -> додаємо праву, потім ліву дитину")
    
    while stack:
        node = stack.pop()
        visited_nodes.append(node)
        
        print(f"Відвідуємо: {node.val}, Стек: {[n.val for n in stack]}")
        
        # Додаємо спочатку праву, потім ліву (щоб ліва оброблялась першою)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    
    return visited_nodes

def depth_first_traversal_inorder(root):
    """Обхід у глибину (In-order) з використанням стеку"""
    if not root:
        return []
    
    visited_nodes = []
    stack = []
    current = root
    
    print("=== In-order DFS (стек) ===")
    print("Йдемо ліворуч до кінця -> обробляємо -> йдемо праворуч")
    
    while stack or current:
        # Йдемо ліворуч до кінця
        while current:
            stack.append(current)
            current = current.left
        
        # Обробляємо поточний вузол
        current = stack.pop()
        visited_nodes.append(current)
        print(f"Відвідуємо: {current.val}, Стек: {[n.val for n in stack]}")
        
        # Переходимо до правого піддерева
        current = current.right
    
    return visited_nodes

def depth_first_traversal_postorder(root):
    """Обхід у глибину (Post-order) з використанням стеку"""
    if not root:
        return []
    
    visited_nodes = []
    stack = [root]
    last_visited = None
    
    print("=== Post-order DFS (стек) ===")
    print("Обробляємо вузол тільки після всіх нащадків")
    
    while stack:
        current = stack[-1]  # Дивимось на верхній елемент без видалення
        
        # Якщо немає дітей або всі діти вже відвідані
        if (not current.left and not current.right) or \
           (last_visited and (last_visited == current.left or last_visited == current.right)):
            visited_nodes.append(current)
            stack.pop()
            last_visited = current
            print(f"Відвідуємо: {current.val}, Стек: {[n.val for n in stack]}")
        else:
            # Додаємо дітей у стек
            if current.right:
                stack.append(current.right)
            if current.left:
                stack.append(current.left)
    
    return visited_nodes

def breadth_first_traversal(root):
    """Обхід у ширину з використанням черги"""
    if not root:
        return []
    
    visited_nodes = []
    queue = deque([root])
    
    print("=== BFS (черга) ===")
    print("Обробляємо рівень за рівнем зліва направо")
    
    while queue:
        node = queue.popleft()
        visited_nodes.append(node)
        
        print(f"Відвідуємо: {node.val}, Черга: {[n.val for n in queue]}")
        
        # Додаємо дітей у чергу
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    
    return visited_nodes

def add_edges(graph, node, pos, x=0, y=0, layer=1):
    """Додавання ребер до графа"""
    if node is not None:
        graph.add_node(node.id, color=node.color, label=f"{node.val}")
        if hasattr(node, 'visit_order') and node.visit_order is not None:
            graph.nodes[node.id]['label'] = f"{node.val}\n({node.visit_order})"
            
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

def visualize_tree(tree_root, title="Binary Tree", figsize=(12, 8)):
    """Візуалізація бінарного дерева"""
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)}

    plt.figure(figsize=figsize)
    nx.draw(tree, pos=pos, labels=labels, arrows=False, 
            node_size=3000, node_color=colors, font_size=10, font_weight='bold',
            edge_color='gray', width=2)
    plt.title(title, fontsize=16, fontweight='bold', pad=20)
    plt.axis('off')
    plt.tight_layout()
    plt.show()

def animate_traversal(tree, traversal_function, traversal_name):
    """Анімована візуалізація обходу"""
    tree.reset_colors()
    
    # Виконуємо обхід
    print(f"\n{traversal_name}")
    print("=" * 50)
    visited_nodes = traversal_function(tree.root)
    
    if not visited_nodes:
        print("Дерево порожнє!")
        return
    
    # Генеруємо кольори для градієнта
    colors = generate_color_gradient(len(visited_nodes))
    
    # Призначаємо кольори та порядок відвідування
    for i, node in enumerate(visited_nodes):
        node.color = colors[i]
        node.visit_order = i + 1
    
    # Показуємо результат
    print(f"\nПорядок відвідування: {[node.val for node in visited_nodes]}")
    visualize_tree(tree.root, f"{traversal_name} - Порядок відвідування")

def compare_traversals(tree):
    """Порівняння всіх типів обходів"""
    traversals = [
        (depth_first_traversal_preorder, "DFS Pre-order"),
        (depth_first_traversal_inorder, "DFS In-order"), 
        (depth_first_traversal_postorder, "DFS Post-order"),
        (breadth_first_traversal, "BFS")
    ]
    
    results = {}
    
    for traversal_func, name in traversals:
        tree.reset_colors()
        visited_nodes = traversal_func(tree.root)
        results[name] = [node.val for node in visited_nodes]
    
    # Візуалізація порівняння
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle('Порівняння обходів бінарного дерева', fontsize=16, fontweight='bold')
    
    axes_flat = axes.flatten()
    
    for idx, (traversal_func, name) in enumerate(traversals):
        tree.reset_colors()
        visited_nodes = traversal_func(tree.root)
        colors = generate_color_gradient(len(visited_nodes))
        
        # Призначаємо кольори
        for i, node in enumerate(visited_nodes):
            node.color = colors[i]
            node.visit_order = i + 1
        
        # Створюємо граф для цього обходу
        graph = nx.DiGraph()
        pos = {tree.root.id: (0, 0)}
        graph = add_edges(graph, tree.root, pos)
        
        node_colors = [node[1]['color'] for node in graph.nodes(data=True)]
        labels = {node[0]: node[1]['label'] for node in graph.nodes(data=True)}
        
        # Малюємо на відповідній підділянці
        plt.sca(axes_flat[idx])
        nx.draw(graph, pos=pos, labels=labels, arrows=False,
                node_size=2000, node_color=node_colors, font_size=9,
                edge_color='gray', width=1.5)
        axes_flat[idx].set_title(f"{name}\n{results[name]}", fontsize=12, fontweight='bold')
        axes_flat[idx].set_aspect('equal')
    
    plt.tight_layout()
    plt.show()

def create_sample_trees():
    """Створення зразкових дерев"""
    trees = {}
    
    # Дерево 1: Повне бінарне дерево
    tree1 = BinaryTree()
    for val in [1, 2, 3, 4, 5, 6, 7]:
        tree1.insert(val)
    trees["Повне дерево"] = tree1
    
    # Дерево 2: Несиметричне дерево
    tree2 = BinaryTree()
    tree2.root = Node(1)
    tree2.root.left = Node(2)
    tree2.root.right = Node(3)
    tree2.root.left.left = Node(4)
    tree2.root.left.right = Node(5)
    tree2.root.right.right = Node(6)
    tree2.nodes = [tree2.root, tree2.root.left, tree2.root.right,
                   tree2.root.left.left, tree2.root.left.right, tree2.root.right.right]
    trees["Несиметричне дерево"] = tree2
    
    # Дерево 3: Лінійне дерево (вироджене)
    tree3 = BinaryTree()
    tree3.root = Node(1)
    current = tree3.root
    tree3.nodes = [current]
    for val in [2, 3, 4, 5]:
        current.right = Node(val)
        tree3.nodes.append(current.right)
        current = current.right
    trees["Лінійне дерево"] = tree3
    
    return trees

def interactive_demo():
    """Інтерактивна демонстрація"""
    print("=== Візуалізація обходів бінарного дерева ===")
    
    # Створюємо зразкові дерева
    trees = create_sample_trees()
    
    print("\nДоступні дерева:")
    tree_names = list(trees.keys())
    for i, name in enumerate(tree_names, 1):
        print(f"{i}. {name}")
    
    try:
        tree_choice = int(input("Оберіть дерево (1-3): ")) - 1
        if tree_choice < 0 or tree_choice >= len(tree_names):
            tree_choice = 0
        
        selected_tree = trees[tree_names[tree_choice]]
        
        print("\nОберіть тип візуалізації:")
        print("1. DFS Pre-order")
        print("2. DFS In-order") 
        print("3. DFS Post-order")
        print("4. BFS")
        print("5. Порівняння всіх обходів")
        print("6. Показати початкове дерево")
        
        choice = input("Ваш вибір (1-6): ")
        
        if choice == "1":
            animate_traversal(selected_tree, depth_first_traversal_preorder, "DFS Pre-order (стек)")
        elif choice == "2":
            animate_traversal(selected_tree, depth_first_traversal_inorder, "DFS In-order (стек)")
        elif choice == "3":
            animate_traversal(selected_tree, depth_first_traversal_postorder, "DFS Post-order (стек)")
        elif choice == "4":
            animate_traversal(selected_tree, breadth_first_traversal, "BFS (черга)")
        elif choice == "5":
            compare_traversals(selected_tree)
        elif choice == "6":
            selected_tree.reset_colors()
            visualize_tree(selected_tree.root, f"Початкове дерево: {tree_names[tree_choice]}")
        else:
            print("Показується порівняння всіх обходів за замовчуванням")
            compare_traversals(selected_tree)
            
    except ValueError:
        print("Некоректний ввід. Використовується перше дерево.")
        selected_tree = trees[tree_names[0]]
        compare_traversals(selected_tree)

def custom_tree_builder():
    """Конструктор користувацького дерева"""
    print("=== Конструктор користувацького дерева ===")
    
    tree = BinaryTree()
    
    print("Введіть значення вузлів (через пробіл):")
    try:
        values = list(map(int, input().split()))
        
        if not values:
            print("Не введено значень!")
            return
        
        for val in values:
            tree.insert(val)
        
        print(f"Створено дерево з значеннями: {values}")
        
        # Показуємо початкове дерево
        tree.reset_colors()
        visualize_tree(tree.root, "Користувацьке дерево")
        
        # Демонструємо обходи
        compare_traversals(tree)
        
    except ValueError:
        print("Помилка! Використовуйте тільки цілі числа.")

def main():
    """Головна функція"""
    while True:
        print("\n" + "="*50)
        print("ВІЗУАЛІЗАЦІЯ ОБХОДІВ БІНАРНОГО ДЕРЕВА")
        print("="*50)
        print("1. Демонстрація на готових деревах")
        print("2. Створити власне дерево")
        print("3. Вихід")
        
        choice = input("\nВаш вибір: ").strip()
        
        if choice == "1":
            interactive_demo()
        elif choice == "2":
            custom_tree_builder()
        elif choice == "3":
            print("До побачення!")
            break
        else:
            print("Некоректний вибір!")

if __name__ == "__main__":
    main()