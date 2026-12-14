# Задание 6. Вложенные циклы: вывод простых чисел до 50

primes = []   # список для простых чисел

for num in range(2, 51):
    is_prime = True
    for d in range(2, num):
        if num % d == 0:
            is_prime = False
            break
    if is_prime:
        primes.append(num)

print("Простые числа до 50:", primes)
print("Количество:", len(primes))