# Задание 4. Множества клиентов и категорий
from orders import orders

clients = set(order[1] for order in orders)
categories = set(order[2] for order in orders)

print("Клиенты:", clients)
print("Категории:", categories)
print("Число клиентов:", len(clients))
print("Число категорий:", len(categories))

# Клиенты, купившие и Мониторы, и Мыши
monitor_buyers = set(order[1] for order in orders if order[2] == "Мониторы")
mouse_buyers = set(order[1] for order in orders if order[2] == "Мыши")

both = monitor_buyers & mouse_buyers
print("Купили и Мониторы, и Мыши:", both)