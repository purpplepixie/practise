# Задание 2. Сортировка заказов по сумме и вывод трёх крупнейших
from orders import orders

# sorted не меняет исходный список, возвращает новый
sorted_orders = sorted(orders, key=lambda o: o[3], reverse=True)

print("Три крупнейших заказа:")
for order in sorted_orders[:3]:
    print(order[0], order[1], order[2], order[3], "Т")