import math
import sys

print("ЗАДАНИЕ 1: Перевод метров")
command = int(input("Введите номер команды (1 - см, 2 - мм, 3 - км): "))
length = float(input("Введите длину в метрах: "))

if command == 1:
    print(f"Результат: {length} м = {length * 100} см")
elif command == 2:
    print(f"Результат: {length} м = {length * 1000} мм")
elif command == 3:
    print(f"Результат: {length} м = {length / 1000} км")
else:
    print("Ошибка выбора: неверный номер команды.")

print("\nЗАДАНИЕ 2: Проверка интервала (0, 1)")
num1 = float(input("Введите первое число: "))
num2 = float(input("Введите второе число: "))
num3 = float(input("Введите третье число: "))

valid_numbers = []

if 0 < num1 < 1:
    valid_numbers.append(num1)
if 0 < num2 < 1:
    valid_numbers.append(num2)
if 0 < num3 < 1:
    valid_numbers.append(num3)

print(f"Числа, принадлежащие интервалу (0, 1): {valid_numbers}")

print("\nЗАДАНИЕ 3: Английские слова")
n = int(input("Введите количество дней n (от 1 до 100): "))

total_words = 0
current_day_words = 5

for day in range(n):
    total_words += current_day_words  # Накопление суммы
    last_day_words = current_day_words
    current_day_words += 2            # В следующий день на 2 слова больше

print(f"Всего слов за {n} дней: {total_words}")
print(f"Слов в последний день: {last_day_words}")

def calculate_series(x, eps):
    term = x
    total_sum = term
    k = 1
    terms_count = 1
    
    while abs(term) >= eps:
        term = term * (k / (k + 1)) * x
        total_sum += term
        k += 1
        terms_count += 1
        
    return total_sum, terms_count

if __name__ == "__main__":
    print("\n--- ЗАДАНИЕ 4: Ряд Тейлора ---")
    x = float(input("Введите x (допустимый диапазон -0.5 <= x <= 0.5): "))
    
    if not (-0.5 <= x <= 0.5):
        print("Ошибка: x вне допустимого диапазона.", file=sys.stderr)
        sys.exit(1)
        
    eps = float(input("Введите точность (например, 0.0001): "))
    
    sum_result, count = calculate_series(x, eps)
    
    exact_result = -math.log(1 - x)
    
    print(f"Вычисленная сумма ряда: {sum_result:.6f}")
    print(f"Точное значение функции: {exact_result:.6f}")
    print(f"Количество учтенных членов ряда: {count}")