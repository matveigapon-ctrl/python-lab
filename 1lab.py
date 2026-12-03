print("Задание 1: Температура")
c = float(input("Введите температуру в градусах Цельсия: "))

f = c * 9 / 5 + 32
k = c + 273.15

print(f"Результат: {c} -> {f:.2f}; {k:.2f}")

print("\n")

print("Задание 2: Копейки")
kopeks = int(input("Введите сумму в копейках (от 0 до 1000000): "))

coin_10 = kopeks // 10
remainder = kopeks % 10

coin_5 = remainder // 5
remainder = remainder % 5

coin_2 = remainder // 2
remainder = remainder % 2

coin_1 = remainder

print(f"Результат: {kopeks} -> {coin_10}; {coin_5}; {coin_2}; {coin_1}")
input("\nНажмите Enter, чтобы закрыть это окно...")