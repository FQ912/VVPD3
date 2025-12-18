"""
Основная программа.
"""

from hex import is_gray

def main():
    print("Программа проверки серых цветов")
    print("=" * 40)
    
    examples = [
        "#F0F0F0", 
        "#123456",  
        "#000000",  
    ]
    
    print("Примеры из задания:")
    for color in examples:
        result = is_gray(color)
        status = "серый" if result else "не серый"
        print(f"  {color} -> {status}")
    
    print("\n" + "=" * 40)
    print("Пользовательский ввод:")
    
    while True:
        user_input = input("\nВведите цвет (#HHHHHH) или 'выход': ").strip()
        
        if user_input.lower() in ['выход', 'exit']:
            print("Завершение работы.")
            break
        
        try:
            result = is_gray(user_input)
            
            if result:
                print(f"  ✓ {user_input} - серый цвет")
            else:
                print(f"  ✗ {user_input} - не серый")
                
        except ValueError as e:
            print(f"  Ошибка: {e}")

if __name__ == "__main__":
    main()