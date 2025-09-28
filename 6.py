def greedy_algorithm(items, budget):
    """
    Жадібний алгоритм для вибору страв з максимальним співвідношенням калорій/вартість
    
    Args:
        items (dict): Словник з стравами та їх характеристиками
        budget (int): Максимальний бюджет
    
    Returns:
        tuple: (вибрані страви, загальна вартість, загальні калорії)
    """
    # Обчислюємо співвідношення калорій до вартості для кожної страви
    efficiency = []
    for name, data in items.items():
        ratio = data['calories'] / data['cost']
        efficiency.append((name, ratio, data['cost'], data['calories']))
    
    # Сортуємо за спаданням співвідношення калорій/вартість
    efficiency.sort(key=lambda x: x[1], reverse=True)
    
    selected_items = []
    total_cost = 0
    total_calories = 0
    
    # Жадібно вибираємо страви
    for name, ratio, cost, calories in efficiency:
        if total_cost + cost <= budget:
            selected_items.append(name)
            total_cost += cost
            total_calories += calories
    
    return selected_items, total_cost, total_calories


def dynamic_programming(items, budget):
    """
    Алгоритм динамічного програмування для оптимального вибору страв
    
    Args:
        items (dict): Словник з стравами та їх характеристиками
        budget (int): Максимальний бюджет
    
    Returns:
        tuple: (вибрані страви, загальна вартість, загальні калорії)
    """
    # Перетворюємо словник у списки для зручності
    item_names = list(items.keys())
    costs = [items[name]['cost'] for name in item_names]
    calories = [items[name]['calories'] for name in item_names]
    n = len(item_names)
    
    # Створюємо DP таблицю
    # dp[i][w] = максимальні калорії для перших i предметів з бюджетом w
    dp = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]
    
    # Заповнюємо DP таблицю
    for i in range(1, n + 1):
        for w in range(budget + 1):
            # Не беремо поточний предмет
            dp[i][w] = dp[i-1][w]
            
            # Якщо можемо взяти поточний предмет, порівнюємо варіанти
            if costs[i-1] <= w:
                dp[i][w] = max(dp[i][w], dp[i-1][w-costs[i-1]] + calories[i-1])
    
    # Відновлюємо оптимальний набір предметів
    selected_items = []
    w = budget
    total_calories = dp[n][budget]
    total_cost = 0
    
    for i in range(n, 0, -1):
        # Якщо значення відрізняється від попереднього рядка, предмет взято
        if dp[i][w] != dp[i-1][w]:
            selected_items.append(item_names[i-1])
            total_cost += costs[i-1]
            w -= costs[i-1]
    
    selected_items.reverse()  # Відновлюємо правильний порядок
    
    return selected_items, total_cost, total_calories


def compare_algorithms(items, budget):
    """
    Порівнює результати жадібного алгоритму та динамічного програмування
    """
    print(f"Бюджет: {budget}")
    print("="*50)
    
    # Жадібний алгоритм
    greedy_items, greedy_cost, greedy_calories = greedy_algorithm(items, budget)
    print("ЖАДІБНИЙ АЛГОРИТМ:")
    print(f"Вибрані страви: {', '.join(greedy_items)}")
    print(f"Загальна вартість: {greedy_cost}")
    print(f"Загальні калорії: {greedy_calories}")
    
    # Співвідношення ефективності для жадібного алгоритму
    print("\nЕфективність страв (калорії/вартість):")
    efficiency_list = []
    for name, data in items.items():
        ratio = data['calories'] / data['cost']
        efficiency_list.append((name, ratio))
    
    efficiency_list.sort(key=lambda x: x[1], reverse=True)
    for name, ratio in efficiency_list:
        selected = "✓" if name in greedy_items else " "
        print(f"  {selected} {name}: {ratio:.2f}")
    
    print("\n" + "="*50)
    
    # Динамічне програмування
    dp_items, dp_cost, dp_calories = dynamic_programming(items, budget)
    print("ДИНАМІЧНЕ ПРОГРАМУВАННЯ:")
    print(f"Вибрані страви: {', '.join(dp_items)}")
    print(f"Загальна вартість: {dp_cost}")
    print(f"Загальні калорії: {dp_calories}")
    
    print("\n" + "="*50)
    
    # Порівняння результатів
    print("ПОРІВНЯННЯ:")
    print(f"Різниця в калоріях: {dp_calories - greedy_calories}")
    if dp_calories > greedy_calories:
        print("Динамічне програмування дало кращий результат!")
    elif dp_calories == greedy_calories:
        print("Обидва алгоритми дали однаковий результат!")
    else:
        print("Жадібний алгоритм дав кращий результат (що може статися в окремих випадках)!")


# Тестові дані
items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}

if __name__ == "__main__":
    # Тестування з різними бюджетами
    budgets = [60, 100, 150]
    
    for budget in budgets:
        compare_algorithms(items, budget)
        print("\n" + "="*70 + "\n")
    
    # Детальний аналіз страв
    print("АНАЛІЗ СТРАВ:")
    print("Страва".ljust(12) + "Вартість".ljust(10) + "Калорії".ljust(10) + "Ефективність")
    print("-" * 45)
    
    efficiency_data = []
    for name, data in items.items():
        ratio = data['calories'] / data['cost']
        efficiency_data.append((name, data['cost'], data['calories'], ratio))
        
    efficiency_data.sort(key=lambda x: x[3], reverse=True)
    
    for name, cost, calories, ratio in efficiency_data:
        print(f"{name.ljust(12)}{str(cost).ljust(10)}{str(calories).ljust(10)}{ratio:.2f}")