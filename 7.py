import random
import matplotlib.pyplot as plt
import numpy as np
from collections import defaultdict

def simulate_dice_rolls(num_simulations):
    """
    Симулює кидки двох кубиків методом Монте-Карло
    
    Args:
        num_simulations (int): Кількість симуляцій
    
    Returns:
        dict: Словник з підрахунком кожної суми
    """
    sum_counts = defaultdict(int)
    
    for _ in range(num_simulations):
        # Кидаємо два кубики (кожен від 1 до 6)
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        total_sum = die1 + die2
        
        sum_counts[total_sum] += 1
    
    return dict(sum_counts)

def calculate_probabilities(sum_counts, total_simulations):
    """
    Обчислює ймовірності на основі результатів симуляції
    
    Args:
        sum_counts (dict): Підрахунок кожної суми
        total_simulations (int): Загальна кількість симуляцій
    
    Returns:
        dict: Словник з ймовірностями кожної суми
    """
    probabilities = {}
    for sum_value in range(2, 13):
        count = sum_counts.get(sum_value, 0)
        probabilities[sum_value] = count / total_simulations
    
    return probabilities

def get_theoretical_probabilities():
    """
    Повертає теоретичні ймовірності для сум двох кубиків
    
    Returns:
        dict: Словник з теоретичними ймовірностями
    """
    # Кількість способів отримати кожну суму
    ways_to_get_sum = {
        2: 1,   # (1,1)
        3: 2,   # (1,2), (2,1)
        4: 3,   # (1,3), (2,2), (3,1)
        5: 4,   # (1,4), (2,3), (3,2), (4,1)
        6: 5,   # (1,5), (2,4), (3,3), (4,2), (5,1)
        7: 6,   # (1,6), (2,5), (3,4), (4,3), (5,2), (6,1)
        8: 5,   # (2,6), (3,5), (4,4), (5,3), (6,2)
        9: 4,   # (3,6), (4,5), (5,4), (6,3)
        10: 3,  # (4,6), (5,5), (6,4)
        11: 2,  # (5,6), (6,5)
        12: 1   # (6,6)
    }
    
    total_outcomes = 36  # 6 × 6
    theoretical_probs = {}
    
    for sum_value, ways in ways_to_get_sum.items():
        theoretical_probs[sum_value] = ways / total_outcomes
    
    return theoretical_probs

def create_comparison_table(monte_carlo_probs, theoretical_probs, num_simulations):
    """
    Створює порівняльну таблицю результатів
    """
    print(f"ПОРІВНЯННЯ РЕЗУЛЬТАТІВ (кількість симуляцій: {num_simulations:,})")
    print("="*80)
    print("Сума | Монте-Карло | Теоретична | Різниця | Відхилення")
    print("-"*80)
    
    total_error = 0
    
    for sum_value in range(2, 13):
        mc_prob = monte_carlo_probs[sum_value]
        theo_prob = theoretical_probs[sum_value]
        difference = mc_prob - theo_prob
        deviation = abs(difference / theo_prob * 100)
        
        total_error += abs(difference)
        
        print(f"{sum_value:4d} | {mc_prob:10.4f} | {theo_prob:10.4f} | "
              f"{difference:+7.4f} | {deviation:7.2f}%")
    
    print("-"*80)
    print(f"Загальна абсолютна похибка: {total_error:.6f}")

def plot_comparison(monte_carlo_probs, theoretical_probs, num_simulations):
    """
    Створює графік порівняння результатів
    """
    sums = list(range(2, 13))
    mc_values = [monte_carlo_probs[s] for s in sums]
    theo_values = [theoretical_probs[s] for s in sums]
    
    plt.figure(figsize=(12, 8))
    
    x = np.arange(len(sums))
    width = 0.35
    
    bars1 = plt.bar(x - width/2, mc_values, width, label='Монте-Карло', 
                   alpha=0.8, color='skyblue')
    bars2 = plt.bar(x + width/2, theo_values, width, label='Теоретичні', 
                   alpha=0.8, color='lightcoral')
    
    plt.xlabel('Сума кубиків')
    plt.ylabel('Ймовірність')
    plt.title(f'Порівняння ймовірностей (симуляцій: {num_simulations:,})')
    plt.xticks(x, sums)
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # Додаємо значення на стовпчики
    for bar in bars1:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height + 0.005,
                f'{height:.3f}', ha='center', va='bottom', fontsize=9)
    
    for bar in bars2:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height + 0.005,
                f'{height:.3f}', ha='center', va='bottom', fontsize=9)
    
    plt.tight_layout()
    plt.show()

def analyze_convergence():
    """
    Аналізує збіжність методу Монте-Карло при збільшенні кількості симуляцій
    """
    theoretical_probs = get_theoretical_probabilities()
    simulation_counts = [1000, 10000, 100000, 1000000]
    
    print("\nАНАЛІЗ ЗБІЖНОСТІ:")
    print("="*60)
    
    errors_by_simulation = []
    
    for num_sims in simulation_counts:
        sum_counts = simulate_dice_rolls(num_sims)
        mc_probs = calculate_probabilities(sum_counts, num_sims)
        
        # Обчислюємо середню квадратичну похибку
        mse = 0
        for sum_value in range(2, 13):
            diff = mc_probs[sum_value] - theoretical_probs[sum_value]
            mse += diff ** 2
        mse = mse / 11  # 11 можливих сум
        rmse = mse ** 0.5
        
        errors_by_simulation.append(rmse)
        
        print(f"Симуляцій: {num_sims:8,} | RMSE: {rmse:.6f}")
    
    # Графік збіжності
    plt.figure(figsize=(10, 6))
    plt.semilogx(simulation_counts, errors_by_simulation, 'o-', linewidth=2, markersize=8)
    plt.xlabel('Кількість симуляцій')
    plt.ylabel('RMSE (середньоквадратична похибка)')
    plt.title('Збіжність методу Монте-Карло')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()

def demonstrate_dice_combinations():
    """
    Демонструє всі можливі комбінації кубиків для кожної суми
    """
    print("\nВСІ МОЖЛИВІ КОМБІНАЦІЇ:")
    print("="*40)
    
    combinations = defaultdict(list)
    
    for die1 in range(1, 7):
        for die2 in range(1, 7):
            total = die1 + die2
            combinations[total].append((die1, die2))
    
    for sum_value in range(2, 13):
        combs = combinations[sum_value]
        ways = len(combs)
        prob = ways / 36
        
        print(f"Сума {sum_value:2d}: {ways} способів ({prob:.4f}) - {combs}")

def main():
    """
    Основна функція програми
    """
    # Параметри симуляції
    num_simulations = 1000000
    
    print("СИМУЛЯЦІЯ КИДКІВ ДВОХ КУБИКІВ МЕТОДОМ МОНТЕ-КАРЛО")
    print("="*60)
    
    # Демонструємо теоретичні комбінації
    demonstrate_dice_combinations()
    
    # Проводимо симуляцію
    print(f"\nПроводимо {num_simulations:,} симуляцій...")
    sum_counts = simulate_dice_rolls(num_simulations)
    
    # Обчислюємо ймовірності
    monte_carlo_probs = calculate_probabilities(sum_counts, num_simulations)
    theoretical_probs = get_theoretical_probabilities()
    
    # Виводимо результати
    print("\nРЕЗУЛЬТАТИ СИМУЛЯЦІЇ:")
    print("-"*30)
    for sum_value in range(2, 13):
        count = sum_counts.get(sum_value, 0)
        prob = monte_carlo_probs[sum_value]
        print(f"Сума {sum_value:2d}: {count:7,} разів ({prob:.4f})")
    
    # Створюємо порівняльну таблицю
    print("\n")
    create_comparison_table(monte_carlo_probs, theoretical_probs, num_simulations)
    
    # Створюємо графіки
    plot_comparison(monte_carlo_probs, theoretical_probs, num_simulations)
    
    # Аналізуємо збіжність
    analyze_convergence()

if __name__ == "__main__":
    # Встановлюємо seed для відтворюваності результатів
    random.seed(42)
    np.random.seed(42)
    
    main()