# Задание 5. Выручка по категориям и по клиентам
from orders import orders

revenue_by_category = {}
revenue_by_client = {}
count_by_client = {}

for order in orders:
    client = order[1]
    category = order[2]
    amount = order[3]

    # Выручка по категориям
    if category in revenue_by_category:
        revenue_by_category[category] += amount
    else:
        revenue_by_category[category] = amount

    # Выручка и число заказов по клиентам
    if client in revenue_by_client:
        revenue_by_client[client] += amount
        count_by_client[client] += 1
    else:
        revenue_by_client[client] = amount
        count_by_client[client] = 1

print("Выручка по категориям:")
for cat, rev in revenue_by_category.items():
    print(cat, ":", rev, "Т")

print("\nВыручка по клиентам:")
for client in revenue_by_client:
    print(client, ":", revenue_by_client[client], "Т, заказов:", count_by_client[client])