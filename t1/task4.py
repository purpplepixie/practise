# Задание 4. Цикл for: сумма и количество чисел от 1 до 100, кратных 3

total = 0   # сумма чисел
count = 0   # количество чисел

for i in range(1, 101):
    if i % 3 == 0:
        total = total + i
        count = count + 1

print("Сумма чисел, кратных 3:", total)
print("Количество чисел:", count)