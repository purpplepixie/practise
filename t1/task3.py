# Задание 3. Ветвление: расчёт суммы к оплате со скидкой
# Шкала скидок: до 10000 - 0%, от 10000 до 49999.99 - 5%, от 50000 - 10%

amount = float(input("Введите сумму покупки: "))

# Определяем процент скидки
if amount < 10000:
    discount = 0
elif amount < 50000:
    discount = 5
else:
    discount = 10

# Считаем сумму к оплате
to_pay = amount - amount * discount / 100

print("Скидка:", discount, "%")
print("Сумма к оплате:", round(to_pay, 2), "тенге")