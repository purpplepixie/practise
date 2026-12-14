# Задание 6. Клиент с максимальной выручкой и медиана сумм
from orders import orders
import statistics

# Выручка по клиентам
revenue_by_client = {}
for order in orders:
    client = order[1]
    amount = order[3]
    if client in revenue_by_client:
        revenue_by_client[client] += amount
    else:
        revenue_by_client[client] = amount

# Клиент с максимальной выручкой
best_client = max(revenue_by_client, key=revenue_by_client.get)
print("Клиент с максимальной выручкой:", best_client, "-", revenue_by_client[best_client], "Т")

# Медиана сумм заказов
amounts = [order[3] for order in orders]
median = statistics.median(amounts)
print("Медиана сумм заказов:", median, "Т")