# Задание 1. Статистика по суммам заказов
from orders import orders

# Извлекаем только суммы (4-й элемент каждого кортежа)
amounts = [order[3] for order in orders]

total = sum(amounts)
minimum = min(amounts)
maximum = max(amounts)
average = total / len(amounts)

print("Количество заказов:", len(orders))
print("Сумма заказов:", total, "Т")
print("Минимум:", minimum, "Т")
print("Максимум:", maximum, "Т")
print("Среднее:", average, "Т")