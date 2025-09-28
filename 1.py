class ListNode:
    """Клас для вузла однозв'язного списку"""
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class LinkedList:
    """Клас для роботи з однозв'язним списком"""
    
    def __init__(self):
        self.head = None
    
    def append(self, val):
        """Додавання елемента в кінець списку"""
        new_node = ListNode(val)
        if not self.head:
            self.head = new_node
            return
        
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
    
    def prepend(self, val):
        """Додавання елемента на початок списку"""
        new_node = ListNode(val)
        new_node.next = self.head
        self.head = new_node
    
    def display(self):
        """Виведення списку у вигляді масиву"""
        result = []
        current = self.head
        while current:
            result.append(current.val)
            current = current.next
        return result
    
    def reverse(self):
        """Реверсування однозв'язного списку зміною посилань між вузлами"""
        prev = None
        current = self.head
        
        while current:
            next_temp = current.next  # Зберігаємо наступний вузол
            current.next = prev       # Змінюємо напрямок посилання
            prev = current           # Переміщуємо prev
            current = next_temp      # Переміщуємо current
        
        self.head = prev  # Новий head - це колишній останній елемент
    
    def insertion_sort(self):
        """Сортування вставками для однозв'язного списку"""
        if not self.head or not self.head.next:
            return
        
        sorted_head = None
        current = self.head
        
        while current:
            next_temp = current.next
            sorted_head = self._sorted_insert(sorted_head, current)
            current = next_temp
        
        self.head = sorted_head
    
    def _sorted_insert(self, sorted_head, new_node):
        """Допоміжна функція для вставки вузла в відсортований список"""
        new_node.next = None
        
        # Якщо список порожній або новий елемент менший за голову
        if not sorted_head or new_node.val <= sorted_head.val:
            new_node.next = sorted_head
            return new_node
        
        # Знаходимо правильне місце для вставки
        current = sorted_head
        while current.next and current.next.val < new_node.val:
            current = current.next
        
        new_node.next = current.next
        current.next = new_node
        
        return sorted_head
    
    def merge_sort(self):
        """Сортування злиттям для однозв'язного списку"""
        self.head = self._merge_sort_recursive(self.head)
    
    def _merge_sort_recursive(self, head):
        """Рекурсивна частина сортування злиттям"""
        if not head or not head.next:
            return head
        
        # Ділимо список навпіл
        middle = self._get_middle(head)
        next_to_middle = middle.next
        middle.next = None
        
        # Рекурсивно сортуємо обидві частини
        left = self._merge_sort_recursive(head)
        right = self._merge_sort_recursive(next_to_middle)
        
        # Об'єднуємо відсортовані частини
        return self._merge_two_sorted_lists(left, right)
    
    def _get_middle(self, head):
        """Знаходження середнього елемента списку (техніка двох покажчиків)"""
        if not head:
            return head
        
        slow = head
        fast = head
        prev = None
        
        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next
        
        return prev
    
    def _merge_two_sorted_lists(self, list1, list2):
        """Об'єднання двох відсортованих списків"""
        dummy = ListNode(0)
        current = dummy
        
        while list1 and list2:
            if list1.val <= list2.val:
                current.next = list1
                list1 = list1.next
            else:
                current.next = list2
                list2 = list2.next
            current = current.next
        
        # Додаємо залишки
        current.next = list1 if list1 else list2
        
        return dummy.next

def merge_sorted_lists(list1_head, list2_head):
    """Функція для об'єднання двох відсортованих однозв'язних списків"""
    dummy = ListNode(0)
    current = dummy
    
    while list1_head and list2_head:
        if list1_head.val <= list2_head.val:
            current.next = list1_head
            list1_head = list1_head.next
        else:
            current.next = list2_head
            list2_head = list2_head.next
        current = current.next
    
    # Додаємо залишки одного зі списків
    current.next = list1_head if list1_head else list2_head
    
    return dummy.next

# Демонстрація роботи
def demonstrate_linked_list():
    """Демонстрація всіх операцій"""
    print("=== Демонстрація роботи з однозв'язним списком ===\n")
    
    # Створення та заповнення списку
    ll = LinkedList()
    values = [64, 34, 25, 12, 22, 11, 90]
    
    for val in values:
        ll.append(val)
    
    print(f"Початковий список: {ll.display()}")
    
    # Реверсування
    ll.reverse()
    print(f"Після реверсування: {ll.display()}")
    
    # Повертаємо до початкового стану
    ll.reverse()
    print(f"Повернення до початкового стану: {ll.display()}")
    
    # Сортування вставками
    ll_insertion = LinkedList()
    for val in values:
        ll_insertion.append(val)
    
    ll_insertion.insertion_sort()
    print(f"Після сортування вставками: {ll_insertion.display()}")
    
    # Сортування злиттям
    ll_merge = LinkedList()
    for val in values:
        ll_merge.append(val)
    
    ll_merge.merge_sort()
    print(f"Після сортування злиттям: {ll_merge.display()}")
    
    # Об'єднання двох відсортованих списків
    print("\n=== Об'єднання двох відсортованих списків ===")
    
    # Перший відсортований список
    list1 = LinkedList()
    for val in [1, 3, 5, 7, 9]:
        list1.append(val)
    print(f"Перший відсортований список: {list1.display()}")
    
    # Другий відсортований список
    list2 = LinkedList()
    for val in [2, 4, 6, 8, 10, 12]:
        list2.append(val)
    print(f"Другий відсортований список: {list2.display()}")
    
    # Об'єднання
    merged_head = merge_sorted_lists(list1.head, list2.head)
    
    # Створюємо новий список для відображення результату
    merged_list = LinkedList()
    merged_list.head = merged_head
    print(f"Об'єднаний відсортований список: {merged_list.display()}")
    
    # Додаткова демонстрація з порожніми списками
    print("\n=== Тестування крайніх випадків ===")
    
    # Порожній список
    empty_list = LinkedList()
    print(f"Порожній список: {empty_list.display()}")
    empty_list.reverse()
    print(f"Реверсування порожнього списку: {empty_list.display()}")
    
    # Список з одним елементом
    single_list = LinkedList()
    single_list.append(42)
    print(f"Список з одним елементом: {single_list.display()}")
    single_list.reverse()
    print(f"Після реверсування: {single_list.display()}")
    single_list.insertion_sort()
    print(f"Після сортування: {single_list.display()}")

# Запуск демонстрації
if __name__ == "__main__":
    demonstrate_linked_list()