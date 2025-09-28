import turtle
import math
import random

def setup_screen():
    """Налаштування екрану"""
    screen = turtle.Screen()
    screen.bgcolor("white")
    screen.title("Фрактальне Дерево")
    screen.setup(1000, 800)
    screen.tracer(0)  # Вимикаємо анімацію
    
    pen = turtle.Turtle()
    pen.speed(0)
    pen.hideturtle()
    pen.color("#8B4513")  # Коричневий колір
    pen.pensize(2)
    
    return screen, pen

def draw_tree_branch(pen, length, level, angle=20, branch_ratio=0.75):
    """
    Рекурсивна функція для малювання гілок дерева
    length: довжина гілки
    level: рівень рекурсії
    angle: кут розгалуження
    branch_ratio: коефіцієнт зменшення довжини гілок
    """
    if level == 0:
        return
    
    # Малюємо основну гілку
    pen.forward(length)
    
    # Зберігаємо позицію кінця гілки
    pos = pen.position()
    heading = pen.heading()
    
    # Ліва гілка
    pen.left(angle)
    new_length = length * branch_ratio
    draw_tree_branch(pen, new_length, level - 1, angle, branch_ratio)
    
    # Повертаємося до кінця основної гілки
    pen.goto(pos)
    pen.setheading(heading)
    
    # Права гілка
    pen.right(angle)
    draw_tree_branch(pen, new_length, level - 1, angle, branch_ratio)
    
    # Повертаємося до кінця основної гілки
    pen.goto(pos)
    pen.setheading(heading)
    
    # Повертаємося до початку гілки
    pen.backward(length)

def draw_pythagoras_tree(pen, size, level):
    """
    Класичне дерево Піфагора з квадратами
    """
    if level == 0:
        return
    
    # Малюємо квадрат
    pen.begin_fill()
    for _ in range(4):
        pen.forward(size)
        pen.left(90)
    pen.end_fill()
    
    # Зберігаємо позицію
    start_pos = pen.position()
    start_heading = pen.heading()
    
    # Переходимо до верхньої сторони квадрата
    pen.forward(size)
    pen.left(90)
    
    # Лівий квадрат
    pen.left(45)
    new_size = size * 0.7071  # size / sqrt(2)
    draw_pythagoras_tree(pen, new_size, level - 1)
    
    # Переходимо до правого верхнього кута
    pen.goto(start_pos[0] + size, start_pos[1] + size)
    pen.setheading(start_heading + 90)
    
    # Правий квадрат
    pen.right(45)
    draw_pythagoras_tree(pen, new_size, level - 1)
    
    # Повертаємося до початкової позиції
    pen.goto(start_pos)
    pen.setheading(start_heading)

def draw_organic_tree(pen, length, level, min_angle=15, max_angle=45):
    """
    Органічне дерево з випадковими розгалуженнями
    """
    if level == 0:
        return
    
    # Випадкова довжина гілки
    actual_length = length * random.uniform(0.8, 1.2)
    
    # Змінюємо товщину залежно від рівня
    pen.pensize(max(1, level))
    
    # Змінюємо колір залежно від рівня
    if level > 5:
        pen.color("#8B4513")  # Коричневий для товстих гілок
    elif level > 3:
        pen.color("#A0522D")  # Світліший коричневий
    else:
        pen.color("#228B22")  # Зелений для тонких гілок
    
    pen.forward(actual_length)
    
    # Кількість гілок (2-4)
    num_branches = random.randint(2, min(4, level))
    
    pos = pen.position()
    heading = pen.heading()
    
    for i in range(num_branches):
        # Випадковий кут розгалуження
        branch_angle = random.randint(min_angle, max_angle)
        if i % 2 == 0:
            branch_angle = -branch_angle
        
        pen.goto(pos)
        pen.setheading(heading)
        pen.left(branch_angle)
        
        new_length = actual_length * random.uniform(0.6, 0.8)
        draw_organic_tree(pen, new_length, level - 1, min_angle, max_angle)
    
    pen.goto(pos)
    pen.setheading(heading)
    pen.backward(actual_length)

def draw_symmetric_tree(pen, length, level, branches=3):
    """
    Симетричне дерево з рівномірним розгалуженням
    """
    if level == 0:
        return
    
    pen.forward(length)
    
    if level > 1:
        pos = pen.position()
        heading = pen.heading()
        
        # Розподіляємо гілки рівномірно
        angle_step = 60 / (branches - 1) if branches > 1 else 0
        start_angle = -30
        
        for i in range(branches):
            angle = start_angle + i * angle_step
            pen.goto(pos)
            pen.setheading(heading)
            pen.left(angle)
            
            new_length = length * 0.7
            draw_symmetric_tree(pen, new_length, level - 1, branches)
        
        pen.goto(pos)
        pen.setheading(heading)
    
    pen.backward(length)

def main():
    """Головна функція"""
    print("=== Фрактальне Дерево ===")
    print("1. Дерево з розгалуженнями")
    print("2. Класичне дерево Піфагора")
    print("3. Органічне дерево")
    print("4. Симетричне дерево")
    
    choice = input("Оберіть тип дерева (1-4): ")
    level = int(input("Введіть рівень рекурсії (1-12): "))
    level = max(1, min(level, 12))
    
    screen, pen = setup_screen()
    
    # Початкова позиція
    pen.penup()
    pen.goto(0, -350)
    pen.pendown()
    pen.left(90)  # Направляємо вгору
    
    if choice == "1":
        # Дерево з розгалуженнями
        angle = int(input("Кут розгалуження (10-45): ") or "25")
        angle = max(10, min(angle, 45))
        print(f"Малювання дерева з розгалуженнями (рівень {level})...")
        draw_tree_branch(pen, 100, level, angle)
        
    elif choice == "2":
        # Класичне дерево Піфагора
        pen.right(90)  # Для квадратів
        pen.goto(-40, -300)
        print(f"Малювання дерева Піфагора (рівень {level})...")
        draw_pythagoras_tree(pen, 80, level)
        
    elif choice == "3":
        # Органічне дерево
        print(f"Малювання органічного дерева (рівень {level})...")
        random.seed()  # Випадковість
        draw_organic_tree(pen, 120, level)
        
    elif choice == "4":
        # Симетричне дерево
        branches = int(input("Кількість гілок на вузол (2-5): ") or "3")
        branches = max(2, min(branches, 5))
        print(f"Малювання симетричного дерева (рівень {level})...")
        draw_symmetric_tree(pen, 100, level, branches)
    
    else:
        # За замовчуванням - дерево з розгалуженнями
        print(f"Малювання дерева з розгалуженнями (рівень {level})...")
        draw_tree_branch(pen, 100, level)
    
    screen.update()
    print("Готово! Натисніть на вікно щоб закрити.")
    screen.exitonclick()

if __name__ == "__main__":
    main()