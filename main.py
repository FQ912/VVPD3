"""
Основная программа.
"""

from hex import is_gray, to_gray

def main():
    print("Программа работы с цветами")
    print("=" * 50)
    
    examples = [
        "#F0F0F0",  
        "#123456",  
        "#000000",  
    ]
    
    print("Примеры из задания:")
    for color in examples:
        print(f"\nЦвет: {color}")
        
        # Проверяем, серый ли
        gray_check = is_gray(color)
        print(f"  Серый: {'да' if gray_check else 'нет'}")
        
        # Если не серый, показываем что добавить
        if not gray_check:
            dr, dg, db = to_gray(color)
            print(f"  Чтобы сделать серым, добавьте:")
            print(f"    R (красный): {dr:+d}")
            print(f"    G (зеленый): {dg:+d}")
            print(f"    B (синий): {db:+d}")
    
    print("\n" + "=" * 50)
    print("Пользовательский ввод:")
    
    while True:
        user_input = input("\nВведите цвет (#HHHHHH) или 'выход': ").strip()
        
        if user_input.lower() in ['выход', 'exit']:
            print("Завершение работы.")
            break
        
        try:
            print(f"\nАнализ цвета: {user_input}")
            
            # Проверка на серый
            is_gray_result = is_gray(user_input)
            print(f"  Серый цвет: {'да' if is_gray_result else 'нет'}")
            
            # Если не серый - показываем что добавить
            if not is_gray_result:
                dr, dg, db = to_gray(user_input)
                print(f"  Для получения серого цвета добавьте:")
                print(f"    К красному (R): {dr:+d}")
                print(f"    К зеленому (G): {dg:+d}")
                print(f"    К синему (B): {db:+d}")
                
                # Показываем новый цвет
                r = int(user_input[1:3], 16) + dr
                g = int(user_input[3:5], 16) + dg
                b = int(user_input[5:7], 16) + db
                
                # Формируем новый HEX
                new_hex = f"#{r:02X}{g:02X}{b:02X}"
                print(f"  Получившийся серый цвет: {new_hex}")
                
        except ValueError as e:
            print(f"  Ошибка: {e}")
        except Exception as e:
            print(f"  Неожиданная ошибка: {e}")

if __name__ == "__main__":
    main()