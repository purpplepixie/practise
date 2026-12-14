# Задание 5. Цикл while: сумма цифр и количество цифр натурального числа

n = 48275          # исходное число
digit_sum = 0      # сумма цифр
digit_count = 0    # количество цифр

while n > 0:
    digit = n % 10          # берём последнюю цифру
    digit_sum = digit_sum + digit
    digit_count = digit_count + 1
    n = n // 10             # убираем последнюю цифру

print("Сумма цифр:", digit_sum)
print("Количество цифр:", digit_count)