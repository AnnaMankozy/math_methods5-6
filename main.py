def f(x, y):
    return x**3 + y**3 - 3*x*y

def exploratory_search(b, h, func):
    x, y = b
    f_current = func(x, y)
    best_point = [x, y]
    best_value = f_current
    improved = False
    
    print("ПЕРЕВІРКА:")
    
    print(f"\nЗміна по x:")
    for dx in [h, -h]:
        x_new = x + dx
        f_new = func(x_new, y)
        
        print(f"f({format_number(x_new)}, {format_number(y)}) = {format_number(f_new)}", end=" ")
        
        if f_new < best_value:
            print(f"< f({format_number(x)}, {format_number(y)})")
            best_point = [x_new, y]
            best_value = f_new
            improved = True
            x, y = best_point
        else:
            print(f"> f({format_number(x)}, {format_number(y)})")
    
    print(f"\nЗміна по y:")
    for dy in [h, -h]:
        y_new = y + dy
        f_new = func(x, y_new)
        
        print(f"f({format_number(x)}, {format_number(y_new)}) = {format_number(f_new)}", end=" ")
        
        if f_new < best_value:
            print(f"< f({format_number(x)}, {format_number(y)})")
            best_point = [x, y_new]
            best_value = f_new
            improved = True
            y = y_new
        else:
            print(f"> f({format_number(x)}, {format_number(y)})")
    
    return best_point, improved

def format_number(num):
    if num == int(num):
        return str(int(num))
    return str(num).rstrip('0').rstrip('.')

def hooke_jeeves(x0, y0, h=1.0, epsilon=0.1, max_iterations=100):
    b = [x0, y0]
    f_b = f(b[0], b[1])
    
    print(f"Початкова точка: ({format_number(b[0])}, {format_number(b[1])}), f = {format_number(f_b)}")
    print(f"Початковий крок: h = {format_number(h)}")
    
    iteration = 1
    pattern_success = True
    
    steps = [1.0, 0.5, 0.25, 0.1]
    current_step_index = 0
    
    while current_step_index < len(steps) and iteration <= max_iterations:
        h = steps[current_step_index]
        
        print(f"\nІТЕРАЦІЯ {iteration}")
        print(f"Поточна базова точка: b = ({format_number(b[0])}, {format_number(b[1])}), f(b) = {format_number(f_b)}")
        print(f"Крок: h = {format_number(h)}")
        
        print("\nДосліджуваний пошук:")
        b_new, improved = exploratory_search(b, h, f)
        f_new = f(b_new[0], b_new[1])
        
        if improved:
            print(f"\n Знайдено покращення: b_new = ({format_number(b_new[0])}, {format_number(b_new[1])}), f(b_new) = {format_number(f_new)}")
            
            if pattern_success:
                p_x = 2 * b_new[0] - b[0]
                p_y = 2 * b_new[1] - b[1]
                p = [p_x, p_y]
                f_p = f(p[0], p[1])
                
                print(f"\nПошук за зразком:")
                print(f"P = b + 2(b_new - b) = ({format_number(p[0])}, {format_number(p[1])})")
                print(f"f(P) = {format_number(f_p)}")
                
                print(f"ПЕРЕВІРКА:")
                print(f"f({format_number(p[0])}, {format_number(p[1])}) = {format_number(f_p)}")
                print(f"f({format_number(b_new[0])}, {format_number(b_new[1])}) = {format_number(f_new)}")
                
                if f_p < f_new:
                    print(f"f({format_number(p[0])}, {format_number(p[1])}) < f({format_number(b_new[0])}, {format_number(b_new[1])})")
                    print("Пошук за зразком дав покращення! Приймаємо точку P")
                    b = p
                    f_b = f_p
                    pattern_success = True
                else:
                    print(f"f({format_number(p[0])}, {format_number(p[1])}) > f({format_number(b_new[0])}, {format_number(b_new[1])})")
                    print("Пошук за зразком не дав покращення. Приймаємо точку b_new")
                    b = b_new
                    f_b = f_new
                    pattern_success = False
            else:
                print("Попередній пошук за зразком не вдався, приймаємо точку b_new")
                b = b_new
                f_b = f_new
                pattern_success = True
        else:
            print(f"\nПокращення не знайдено")
            if current_step_index + 1 < len(steps):
                next_step = steps[current_step_index + 1]
                print(f"Переходимо до наступного кроку: h = {format_number(h)} => h = {format_number(next_step)}")
            else:
                print(f"Досягнуто мінімальний крок: h = {format_number(h)}\n")
            current_step_index += 1
            pattern_success = False
        
        iteration += 1
    
    print("РЕЗУЛЬТАТ:")
    print(f"Мінімум знайдено в точці: ({format_number(b[0])}, {format_number(b[1])})")
    print(f"Значення функції: f = {format_number(f_b)}")
    final_step = steps[current_step_index - 1] if current_step_index > 0 else h
    print(f"Фінальний крок: h = {format_number(final_step)}")
    
    return b, f_b

def main():
    print("\nМетод Хука-Дживса для мінімізації f(x, y) = x^3 + y^3 - 3xy\n")
    
    try:
        x0_input = input("Введіть початкову x-координату: ")
        y0_input = input("Введіть початкову y-координату: ")
        
        x0 = float(x0_input) if x0_input else -3.0
        y0 = float(y0_input) if y0_input else 2.0
        
        result, f_min = hooke_jeeves(x0, y0)
        
    except ValueError as e:
        print(f"Помилка: некоректне числове значення - {e}")
    except Exception as e:
        print(f"Сталася помилка: {e}")

if __name__ == "__main__":
    main()